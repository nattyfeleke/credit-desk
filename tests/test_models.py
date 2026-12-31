"""Per-step model routing, against a fake OpenRouter (no key, no network, no cost)."""

import json

import httpx

from desk.models import STEP_MODELS, ModelClient, Provider


def fake_client(monkeypatch, refuse: set[str] = frozenset(), env: dict | None = None):
    for k in list(STEP_MODELS):
        monkeypatch.delenv(f"DESK_MODEL_{k.upper()}", raising=False)
    for k, v in (env or {}).items():
        monkeypatch.setenv(k, v)
    seen: list[str] = []

    def answer(req: httpx.Request) -> httpx.Response:
        model = json.loads(req.content)["model"]
        seen.append(model)
        if model in refuse:
            return httpx.Response(404, json={"error": "no such model"})
        return httpx.Response(200, json={"choices": [{"message": {"content": json.dumps({"model": model})}}],
                                         "usage": {"prompt_tokens": 10, "completion_tokens": 5, "cost": 0.001}})

    m = ModelClient(providers=[Provider("openrouter", "https://fake", "k", "base/model")], cost_cap=1.0)
    m.http = httpx.Client(transport=httpx.MockTransport(answer))
    return m, seen


def test_each_step_uses_its_own_model(monkeypatch):
    m, _ = fake_client(monkeypatch)
    for step, model in STEP_MODELS.items():
        assert m.json_chat(step, "s", "u") == {"model": model}
    assert m.json_chat("some_other_step", "s", "u") == {"model": "base/model"}
    assert [c["model"] for c in m.calls][-1] == "openrouter:base/model"


def test_env_overrides_a_step(monkeypatch):
    m, _ = fake_client(monkeypatch, env={"DESK_MODEL_DECIDE_LIMITS": "cheap/one"})
    assert m.json_chat("decide_limits", "s", "u") == {"model": "cheap/one"}


def test_refused_step_model_falls_back_and_is_not_retried(monkeypatch):
    m, seen = fake_client(monkeypatch, refuse={STEP_MODELS["decide_limits"]})
    assert m.json_chat("decide_limits", "s", "u") == {"model": "base/model"}
    assert m.json_chat("decide_limits", "s", "u") == {"model": "base/model"}
    assert seen.count(STEP_MODELS["decide_limits"]) == 1  # refused once, then skipped for the hour
    assert m.json_chat("plan_visits", "s", "u") == {"model": STEP_MODELS["plan_visits"]}  # others unaffected
