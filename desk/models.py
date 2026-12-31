"""One OpenAI-compatible JSON chat client over free providers, tried in order.

Reused from the Week 3 operator agent (kestrel/models.py, same author), cut down for the desk:
  1. OpenRouter with the cohort key (OPENROUTER_API_KEY; model OPENROUTER_MODEL, default openai/gpt-4.1-mini)
  2. Google AI Studio, free tier (GEMINI_API_KEY)
With no key set, `available` is False and the desk decides with plain code (desk/policy.py).

Each step can use its own OpenRouter model (STEP_MODELS below, or DESK_MODEL_<STEP> in .env):
cheap models read and summarise, a stronger one sets the limits. A step model that the provider
refuses (unknown id, no access) falls back to OPENROUTER_MODEL on the same provider.

Every call is a Langfuse generation (model, tokens, cost) when a Tracer is given, and a run
cap on spend (DESK_COST_CAP_USD, default 0.50) stops model use for the rest of the run.
"""

from __future__ import annotations

import json
import os
import time
from dataclasses import dataclass
from typing import Any

import httpx

FREE = {"gemini"}
DEFAULT_MODEL = "openai/gpt-4.1-mini"

# Which OpenRouter model answers each step (the crew's roles: desk/crew.py). Override one with DESK_MODEL_<STEP>, e.g.
# DESK_MODEL_DECIDE_LIMITS=openai/gpt-4.1-mini. A step not listed uses OPENROUTER_MODEL.
STEP_MODELS = {
    "digest_pages": "openai/gpt-4.1-mini",   # once a run: the rules and caps must be read right
    "digest_files": "openai/gpt-4.1-nano",   # once a run: summarise borrower files
    "plan_visits": "openai/gpt-4.1-nano",    # weekly: pick 2 borrowers from code risk bands (workout's visits)
    "workout": "openai/gpt-4.1-mini",        # weekly, red borrowers only: cuts, security, outlook
    "review_limits": "openai/gpt-4.1-mini",  # weekly, changes and red only: the independent reviewer
    "decide_limits": "openai/gpt-4.1-mini",  # weekly: the credit judgement. gpt-4.1 cost 3.5x and held a failing borrower (docs/MODELS.md)
}


def step_models_from_env() -> dict[str, str]:
    return {step: os.environ.get(f"DESK_MODEL_{step.upper()}", model) for step, model in STEP_MODELS.items()}


@dataclass
class Provider:
    name: str
    base_url: str
    api_key: str
    model: str
    cooldown_until: float = 0.0


def providers_from_env() -> list[Provider]:
    out: list[Provider] = []
    if os.environ.get("OPENROUTER_API_KEY"):
        out.append(Provider("openrouter", "https://openrouter.ai/api/v1", os.environ["OPENROUTER_API_KEY"],
                            os.environ.get("OPENROUTER_MODEL", DEFAULT_MODEL)))
    if os.environ.get("GEMINI_API_KEY"):
        out.append(Provider("gemini", "https://generativelanguage.googleapis.com/v1beta/openai",
                            os.environ["GEMINI_API_KEY"], os.environ.get("GEMINI_MODEL", "gemini-2.5-flash-lite")))
    return out


class ModelClient:
    def __init__(self, providers: list[Provider] | None = None, timeout_s: float = 60.0,
                 cost_cap: float | None = None, tracer=None):
        self.providers = providers if providers is not None else providers_from_env()
        self.http = httpx.Client(timeout=timeout_s)
        self.cost_cap = cost_cap if cost_cap is not None else float(os.environ.get("DESK_COST_CAP_USD", "0.50"))
        self.spent = 0.0
        self.calls: list[dict] = []
        self.tracer = tracer
        self.step_models = step_models_from_env()
        self.model_cooldown: dict[tuple[str, str], float] = {}  # (provider, model) refused or rate-limited

    def models_for(self, step: str, p: Provider) -> list[str]:
        """The models to try on provider p for this step, best first. Only OpenRouter routes by step."""
        want = self.step_models.get(step) if p.name == "openrouter" else None
        return [m for m in dict.fromkeys([want, p.model]) if m]

    @property
    def available(self) -> bool:
        return bool(self.providers) and os.environ.get("DESK_NO_MODEL") != "1" and self.spent < self.cost_cap

    @property
    def names(self) -> list[str]:
        out = [f"{p.name}:{p.model}" for p in self.providers]
        if any(p.name == "openrouter" for p in self.providers):
            out.append("steps: " + ", ".join(f"{k}={v}" for k, v in self.step_models.items()))
        return out

    def json_chat(self, name: str, system: str, user: str, max_tokens: int = 1500) -> dict:
        """Ask for one JSON object. Raises if no provider answers; callers fall back to code."""
        if not self.available:
            raise RuntimeError("no model available (no key, DESK_NO_MODEL=1, or the run's cost cap is spent)")
        errors = []
        tries = [(p, m) for p in self.providers for m in self.models_for(name, p)]
        for p, model in tries:
            if time.monotonic() < max(p.cooldown_until, self.model_cooldown.get((p.name, model), 0.0)):
                continue
            body: dict[str, Any] = {"model": model, "temperature": 0, "max_tokens": max_tokens,
                                    "response_format": {"type": "json_object"},
                                    "messages": [{"role": "system", "content": system},
                                                 {"role": "user", "content": user}]}
            if p.name == "openrouter":
                body["usage"] = {"include": True}  # OpenRouter reports the call's cost in usage.cost
            gen_cm = self.tracer.generation(name, model=f"{p.name}:{model}",
                                            input={"system": system[:4000], "user": user[:12000]}) \
                if self.tracer else None
            gen = gen_cm.__enter__() if gen_cm else None
            try:
                t0 = time.monotonic()
                r = self.http.post(f"{p.base_url}/chat/completions",
                                   headers={"Authorization": f"Bearer {p.api_key}"}, json=body)
                if r.status_code == 401:  # the key itself is refused: the whole provider is out
                    p.cooldown_until = time.monotonic() + 3600
                    raise RuntimeError(f"HTTP {r.status_code}")
                if r.status_code in (400, 402, 403, 404):  # this model id is refused: try the next model
                    self.model_cooldown[(p.name, model)] = time.monotonic() + 3600
                    raise RuntimeError(f"HTTP {r.status_code} for {model}")
                if r.status_code in (429, 500, 502, 503, 504):
                    self.model_cooldown[(p.name, model)] = time.monotonic() + (20 if r.status_code == 429 else 5)
                    raise RuntimeError(f"HTTP {r.status_code}")
                r.raise_for_status()
                data = r.json()
                usage = data.get("usage") or {}
                cost = 0.0 if p.name in FREE else float(usage.get("cost") or 0.0)
                self.spent += cost
                text = data["choices"][0]["message"]["content"] or ""
                out = _parse_json(text)
                rec = {"name": name, "model": f"{p.name}:{model}", "tokens_in": int(usage.get("prompt_tokens", 0)),
                       "tokens_out": int(usage.get("completion_tokens", 0)), "cost_usd": cost,
                       "seconds": round(time.monotonic() - t0, 2)}
                self.calls.append(rec)
                if gen:
                    gen.update(output=out, usage_details={"input": rec["tokens_in"], "output": rec["tokens_out"]},
                               cost_details={"total": cost})
                return out
            except Exception as exc:  # network error, bad JSON: try the next model or provider
                errors.append(f"{p.name}:{model}: {type(exc).__name__}: {str(exc)[:80]}")
                if gen:
                    gen.update(level="ERROR", status_message=errors[-1][:190])
            finally:
                if gen_cm:
                    gen_cm.__exit__(None, None, None)
        raise RuntimeError("no model answered: " + "; ".join(errors))


def _parse_json(text: str) -> dict[str, Any]:
    text = text.strip()
    start, end = text.find("{"), text.rfind("}")
    return json.loads(text[start:end + 1])
