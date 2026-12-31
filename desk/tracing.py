"""Langfuse tracing for the desk: one trace per run, one span per weekly tick,
one observation per step (desk tool, model call, code check).

    tracer = Tracer(run_id="practice-07", tags=["practice"], model="gemini-2.5-flash")
    with tracer.run():
        with tracer.tick(week=5):
            with tracer.tool("read_statement", input={"borrower": "B05"}):
                ...
            with tracer.generation("decide_limit", input=facts) as gen:
                gen.update(output=proposal, usage_details={"input": 812, "output": 64})
            with tracer.guardrail("group_cap", input=move) as chk:
                chk.refused(detail="group would be 11,400, cap 11,000")
            rec.write("decision", ..., **tracer.link())   # trace_id + trace_url

Tracing is OFF (every call is a cheap no-op) unless langfuse is installed and
LANGFUSE_PUBLIC_KEY / LANGFUSE_SECRET_KEY are set in the environment. The SDK
reads environment variables, not .env, so load it first:
    set -a; . ./.env; set +a
Set LANGFUSE_BASE_URL to the project's region (EU https://cloud.langfuse.com,
US https://us.cloud.langfuse.com). A wrong region fails auth_check() loudly here.

Rules this module keeps (Week 4 Langfuse tutorial):
  * session_id = run id, version = git commit, tags practice|graded, set once.
  * Trace id seeded from the run id, so a record can be linked before export.
  * Graded runs are never sampled: a missing trace is a claim you can't back.
  * A refused check is a BOOLEAN score "check_refused" you can filter on.
  * Key-like strings are masked before anything leaves the process.
  * flush() at exit and on SIGTERM/SIGINT, so a killed run keeps its last traces.
"""

from __future__ import annotations

import atexit
import os
import re
import signal
import subprocess
from contextlib import contextmanager
from typing import Any, Iterator

MAX_ATTR = 200  # longer attribute values are dropped by Langfuse, not cut

_SECRET = re.compile(
    r"(sk-[A-Za-z0-9_\-]{8,}|pk-lf-[A-Za-z0-9\-]+|sk-lf-[A-Za-z0-9\-]+|AIza[0-9A-Za-z_\-]{20,}"
    r"|Bearer\s+[A-Za-z0-9._\-]+|(?i:api[_-]?key|secret|token|password)\s*[=:]\s*\S+)"
)


def redact(data: Any, **_: Any) -> Any:
    """Mask key-like strings anywhere in input, output or metadata. Never raises."""
    try:
        if isinstance(data, str):
            return _SECRET.sub("[REDACTED]", data)
        if isinstance(data, dict):
            return {k: redact(v) for k, v in data.items()}
        if isinstance(data, (list, tuple)):
            return type(data)(redact(v) for v in data)
        return data
    except Exception:
        return "[REDACTED]"


def git_commit() -> str:
    """The commit that is playing: git when there is a checkout, else the BUILD file scripts/deploy.sh writes."""
    build = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "BUILD")
    if os.path.exists(build):
        return open(build, encoding="utf-8").read().strip().split()[0] or "unknown"
    try:
        out = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True,
                             text=True, timeout=5, cwd=os.path.dirname(os.path.abspath(__file__)))
        return out.stdout.strip() or "unknown"
    except Exception:
        return "unknown"


def _short(v: Any) -> str:
    s = str(v)
    return s if len(s) <= MAX_ATTR - 2 else s[: MAX_ATTR - 5] + "..."


class _Step:
    """Handle for one open observation; a no-op when tracing is off."""

    def __init__(self, obs: Any = None, client: Any = None):
        self._obs, self._client = obs, client

    def update(self, **fields: Any) -> None:
        if self._obs is not None:
            self._obs.update(**fields)

    def refused(self, detail: str = "") -> None:
        """Mark this check as having stopped (or cut) a move."""
        self.update(output={"ok": False, "detail": detail}, level="WARNING", status_message=_short(detail))
        if self._obs is not None:
            self._obs.score(name="check_refused", value=1, data_type="BOOLEAN", comment=_short(detail))

    def passed(self, detail: str = "") -> None:
        self.update(output={"ok": True, "detail": detail})
        if self._obs is not None:
            self._obs.score(name="check_refused", value=0, data_type="BOOLEAN")


class Tracer:
    def __init__(self, run_id: str, tags: list[str] | None = None, model: str | None = None,
                 prompt_version: str | None = None, enabled: bool | None = None, client: Any = None):
        self.run_id = run_id
        self.tags = tags or ["practice"]
        self.graded = "graded" in self.tags
        self.metadata = {k: _short(v) for k, v in
                         {"model": model, "prompt_version": prompt_version}.items() if v}
        self.client = None
        self.trace_id: str | None = None
        self._url: str | None = None
        want = enabled if enabled is not None else bool(
            os.environ.get("LANGFUSE_PUBLIC_KEY") and os.environ.get("LANGFUSE_SECRET_KEY"))
        if client is not None:      # tests inject a client with an in-memory exporter
            self.client = client
            self.trace_id = client.create_trace_id(seed=run_id)
        elif want:
            self._start()

    @property
    def on(self) -> bool:
        return self.client is not None

    def _start(self) -> None:
        try:
            from langfuse import Langfuse
        except ImportError:
            return  # not installed: stay off
        kwargs: dict[str, Any] = {"mask": redact,
                                  "environment": "graded" if self.graded else "practice"}
        if self.graded:
            kwargs["sample_rate"] = 1.0  # never sample a graded run
        self.client = Langfuse(**kwargs)
        if not self.client.auth_check():  # wrong keys or wrong region: fail now, not silently
            raise RuntimeError("Langfuse auth_check failed: check the keys and LANGFUSE_BASE_URL region")
        self.trace_id = self.client.create_trace_id(seed=self.run_id)
        atexit.register(self.flush)
        for sig in (signal.SIGTERM, signal.SIGINT):
            try:
                prev = signal.getsignal(sig)

                def handler(signum, frame, _prev=prev):
                    self.flush()
                    if callable(_prev):
                        _prev(signum, frame)
                    else:
                        raise SystemExit(128 + signum)

                signal.signal(sig, handler)
            except (ValueError, OSError):
                pass  # not the main thread

    def flush(self) -> None:
        if self.client is not None:
            self.client.flush()

    # ---- the tree ---------------------------------------------------------

    @contextmanager
    def run(self, input: Any = None) -> Iterator[_Step]:
        """The root of the trace: one per run. Attributes are set once, here."""
        if not self.on:
            yield _Step()
            return
        from langfuse import propagate_attributes
        with propagate_attributes(session_id=self.run_id, version=git_commit(), tags=self.tags,
                                  metadata=self.metadata, trace_name=f"run {self.run_id}"):
            with self.client.start_as_current_observation(
                    as_type="agent", name="desk-run", input=input,
                    trace_context={"trace_id": self.trace_id}) as obs:
                yield _Step(obs, self.client)
        self.flush()

    @contextmanager
    def _obs(self, as_type: str, name: str, **kw: Any) -> Iterator[_Step]:
        if not self.on:
            yield _Step()
            return
        with self.client.start_as_current_observation(as_type=as_type, name=name, **kw) as obs:
            yield _Step(obs, self.client)

    def tick(self, week: int, **kw: Any):
        """One span per incoming event (a weekly tick)."""
        return self._obs("span", f"tick week {week}", metadata={"week": str(week)}, **kw)

    def node(self, name: str, **kw: Any):
        """One span per LangGraph node (an agent of the crew, or a code step)."""
        return self._obs("agent" if name in ("analyst", "workout", "reviewer", "plan_visits") else "span",
                         f"node {name}", **kw)

    def tool(self, name: str, input: Any = None, capture_input: bool = True):
        """A desk tool call. Pass capture_input=False for whole statements."""
        return self._obs("tool", name, input=input if capture_input else {"omitted": True})

    def generation(self, name: str, model: str | None = None, input: Any = None, **kw: Any):
        """A model call. With our own client, update() with usage_details and cost_details."""
        return self._obs("generation", name, model=model or self.metadata.get("model"), input=input, **kw)

    def guardrail(self, name: str, input: Any = None):
        """A code check that can block a move. Call .passed() or .refused() on it."""
        return self._obs("guardrail", f"check {name}", input=input)

    # ---- links for the record --------------------------------------------

    def url(self) -> str | None:
        if self.on and self._url is None:
            try:  # one network call the first time; raises on wrong keys
                self._url = self.client.get_trace_url(trace_id=self.trace_id)
            except Exception:
                return None
        return self._url

    def link(self) -> dict:
        """Fields to put in every desk record: a record with no trace id can't be checked."""
        if not self.on:
            return {}
        return {"trace_id": self.trace_id, "trace_url": self.url()}
