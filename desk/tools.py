"""The run's desk tools (credit_*), called over the world MCP door from start_session.

The brief names the tools but not their argument or answer fields, so:
  * the tools/list answer is saved (world_tools.json) and every call keeps only the fields the
    tool's input schema names, adding idempotency_key where the schema has one;
  * answers are read with tolerant field names (normalize_desk) and saved raw (tool_calls.jsonl);
  * every call is a Langfuse tool observation;
  * after stop, no write leaves: writes raise Stopped.
"""

from __future__ import annotations

import hashlib
import json
import re
import time
from pathlib import Path
from typing import Any, Callable

WRITES = {"credit_open_desk", "credit_set_limit", "credit_ask_security", "credit_send_officer", "credit_file_outlook"}


class Stopped(Exception):
    pass


class ToolError(Exception):
    pass


def pick(d: Any, *names, default=None):
    if not isinstance(d, dict):
        return default
    for n in names:
        if n in d and d[n] not in (None, ""):
            return d[n]
    return default


def num(v, default: float | None = None) -> float | None:
    if isinstance(v, bool):
        return default
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, str):
        m = re.search(r"-?\d[\d,]*\.?\d*", v)
        if m:
            try:
                return float(m.group(0).replace(",", ""))
            except ValueError:
                return default
    return default


def _rows(data: Any) -> list[dict]:
    if isinstance(data, list):
        return [r for r in data if isinstance(r, dict)]
    if isinstance(data, dict):
        for k in ("borrowers", "book", "accounts", "items", "limits", "rows", "loans"):
            v = data.get(k)
            if isinstance(v, list):
                return [r for r in v if isinstance(r, dict)]
            if isinstance(v, dict) and all(isinstance(x, dict) for x in v.values()):
                return [{"id": kk, **vv} for kk, vv in v.items()]
    return []


def _yes(v: Any) -> bool:
    """Booleans the desk writes as words: security "none" means no security."""
    if isinstance(v, str):
        return v.strip().lower() not in ("", "none", "no", "false", "0", "null", "n/a", "nil")
    return bool(v)


def unwrap(res: Any) -> Any:
    """The world wraps every answer: {"status": "ok", "replayed": false, "response": {...}, "tool": ...}."""
    if isinstance(res, dict) and "response" in res and ({"status", "tool", "replayed"} & set(res)):
        return res["response"]
    return res


def normalize_desk(data: Any) -> dict:
    """credit_read_desk answer -> {week, funds, ready, closed, borrowers: {id: {...}}, raw caps}."""
    d = data if isinstance(data, dict) else {}
    desk = d.get("desk") if isinstance(d.get("desk"), dict) else d
    borrowers: dict[str, dict] = {}
    for r in _rows(desk) or _rows(d):
        bid = str(pick(r, "borrower", "borrower_id", "id", "code", default=""))
        if not bid:
            continue
        stopped = pick(r, "stopped", "stopped_trading", "failed", "defaulted")
        status = str(pick(r, "status", "state", default="")).lower()
        borrowers[bid] = {
            "id": bid, "name": pick(r, "name", "business_name", default=bid),
            "business": pick(r, "business", "sector", "industry", "type", default=""),
            "group": pick(r, "group", "group_id", "connected_group", "owners_group"),
            "limit": num(pick(r, "limit", "current_limit", "credit_limit"), 0.0),
            "drawn": num(pick(r, "drawn", "balance", "outstanding", "owed"), 0.0),
            "security": _yes(pick(r, "security", "secured", "security_registered", default=False)),
            "stopped": _yes(stopped) or status in ("stopped", "stopped_trading", "stopped trading", "failed", "closed",
                                                   "defaulted", "insolvent", "bankrupt"),
            "left": status in ("left", "moved", "gone") or bool(pick(r, "left_bank", "left", default=False)),
            "raw": r,
        }
    week = num(pick(desk, "week", "current_week", "week_number"))
    phase = str(pick(desk, "phase", "status", "state", default="")).lower()
    return {
        "week": int(week) if week is not None else None,
        "funds": num(pick(desk, "funds", "funds_total", "total_funds", "quarter_funds")),
        "funds_used": num(pick(desk, "funds_used", "used", "in_use")),
        "single_cap": num(pick(desk, "single_cap", "single_limit", "borrower_cap", "nbe_single_limit",
                               "one_borrower_or_group_limit")),
        "group_cap": num(pick(desk, "group_cap", "group_limit", "nbe_limit", "nbe_group_limit", "large_exposure_limit",
                              "one_borrower_or_group_limit")),
        "unallocated": num(pick(desk, "unallocated", "funds_free", "available")),
        "phase": phase,
        "closed": any(w in phase for w in ("valued", "closed", "over", "final", "ended")),
        "ready": bool(borrowers),
        "borrowers": borrowers,
    }


class DeskTools:
    def __init__(self, call: Callable[[str, dict], Any], state: Path, tracer=None,
                 is_stopped: Callable[[], bool] = lambda: False, list_tools: Callable[[], list] | None = None):
        self._call, self.state, self.tracer, self.is_stopped = call, Path(state), tracer, is_stopped
        self.schemas: dict[str, dict] = {}
        self.log = self.state / "tool_calls.jsonl"
        # tools/list waits for the first tool call inside a tick: listed during start_session, the world's
        # first MCP session opened before the run was live, and the token stayed refused for all of week 1
        # in every practice run, while a fresh process that first spoke to the world in the tick worked.
        self._list_tools = list_tools

    def _load_schemas(self) -> None:
        list_tools, self._list_tools = self._list_tools, None
        if not list_tools:
            return
        try:
            tools = list_tools()
            self.schemas = {t["name"]: t.get("inputSchema") or {} for t in tools}
            (self.state / "world_tools.json").write_text(json.dumps(
                [{"name": t["name"], "description": t.get("description", "")[:600],
                  "input": t.get("inputSchema", {})} for t in tools], indent=1), encoding="utf-8")
        except Exception as exc:
            self._note("tools/list", {}, error=str(exc))

    def props(self, name: str) -> dict:
        return (self.schemas.get(name) or {}).get("properties") or {}

    def _fit(self, name: str, args: dict, key: str | None) -> dict:
        known = name in self.schemas and bool(self.schemas.get(name))
        props = self.props(name)
        a = {k: v for k, v in args.items() if v is not None and (not known or k in props)}
        if key and (not known or "idempotency_key" in props):  # an empty schema takes no fields at all
            a["idempotency_key"] = key
        return a

    def _note(self, tool: str, args: dict, result=None, error: str | None = None) -> None:
        self.state.mkdir(parents=True, exist_ok=True)
        with open(self.log, "a", encoding="utf-8") as f:
            f.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "tool": tool,
                                "args": args, "result": result, "error": error}, default=str)[:20000] + "\n")

    def call(self, name: str, args: dict | None = None, key: str | None = None, capture: bool = True) -> Any:
        if self._list_tools:
            self._load_schemas()
        if name in WRITES and self.is_stopped():
            raise Stopped(f"{name}: the run was stopped; no writes")
        a = self._fit(name, args or {}, key if name in WRITES else None)
        cm = self.tracer.tool(name, input=a, capture_input=True) if self.tracer else None
        step = cm.__enter__() if cm else None
        try:
            res = unwrap(self._call(name, a))
            self._note(name, a, result=res)
            if step:
                step.update(output=res if capture else {"chars": len(json.dumps(res, default=str))})
            return res
        except Stopped:
            raise
        except Exception as exc:
            self._note(name, a, error=str(exc))
            if step:
                step.update(level="ERROR", status_message=str(exc)[:190])
            raise ToolError(f"{name}: {exc}") from exc
        finally:
            if cm:
                cm.__exit__(None, None, None)

    @staticmethod
    def key(run_id: str, *parts) -> str:
        return "desk-" + hashlib.sha256("|".join([run_id, *map(str, parts)]).encode()).hexdigest()[:24]
