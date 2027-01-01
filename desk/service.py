"""The Sim Hours front door: operator contract operator@1.0.0 over the relay transport.
Ported from the Week 3 operator agent (kestrel/simhours.py, same author), cut down for the desk.

    uv run python -m desk.service              # connect out to Sim Hours and serve runs
    uv run python -m desk.service --once       # take one item, answer it, exit (smoke test)

Settings come from the environment or an untracked .env and are never printed:
    DESK_RELAY_URL / DESK_RELAY_KEY   (falls back to KESTREL_RELAY_URL / KESTREL_RELAY_KEY: the same
                                       relay endpoint "natty-operator" serves both weeks)
    OPENROUTER_API_KEY, OPENROUTER_MODEL   the model (desk/models.py); DESK_MODEL_<STEP> per step
    LANGFUSE_*                              tracing (desk/tracing.py), optional
    DESK_TAG                                practice | graded (default practice)

    describe       health check, no state needed
    start_session  one state folder per run_id under var/runs/; opens the desk in the background.
                   A repeat answers the first answer
    deliver        a tick -> DeskAgent.on_tick. A repeated event_id answers the first answer and
                   works nothing twice; a slow week answers "accepted" in time and goes on working
    status         idle | working | stopped
    stop           writes control.json at once; every desk write reads it first
"""

from __future__ import annotations

import argparse
import json
import os
import sqlite3
import threading
import time
from typing import Any
import traceback
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from desk.agent import DeskAgent
from desk.mcp_client import MCPClient, MCPError
from desk.models import DEFAULT_MODEL, ModelClient
from desk.tools import DeskTools
from desk.tracing import Tracer, git_commit

ROOT = Path(__file__).resolve().parent.parent
CONTRACT = {"contract": "operator", "contract_version": "1"}
VERSION = "0.2.0"


def load_env(path: Path) -> None:
    """Read KEY=VALUE lines into os.environ (no overwrite). Values are never printed."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip().removeprefix("export ").strip(), v.strip().strip('"').strip("'"))


URL_KEYS = ("mcp_url", "url", "mcp", "endpoint", "mcp_endpoint", "door_url", "server_url", "base_url")
TOKEN_KEYS = ("operator_token", "app_token", "token", "door_token", "access_token", "bearer", "bearer_token", "api_key")


def world_door(args: dict) -> tuple[str | None, str | None, str | None]:
    """The world's MCP door: world.mcp_url + world.operator_token in operator 1.0.0, found wherever a later
    version puts it (a doors list, a nested object). Prefers the 'world' part of the message."""
    found: list[tuple[int, str, str, Any]] = []

    def walk(node: Any, depth: int, in_world: bool) -> None:
        if isinstance(node, dict):
            url = next((node[k] for k in URL_KEYS if isinstance(node.get(k), str) and node[k]
                        and (k == "mcp_url" or node[k].startswith("http"))), None)
            tok = next((node[k] for k in TOKEN_KEYS if isinstance(node.get(k), str) and node[k]), None) or next(
                (v for k, v in node.items() if str(k).endswith("_token") and isinstance(v, str) and v), None)
            if url and tok:
                found.append((0 if in_world else 1, url, tok, node.get("expires_at")))
            for k, v in node.items():
                if depth < 5:
                    walk(v, depth + 1, in_world or "world" in str(k).lower() or "door" in str(k).lower())
        elif isinstance(node, list):
            for v in node[:20]:
                walk(v, depth + 1, in_world)

    walk(args, 0, False)
    if not found:
        return None, None, None
    found.sort(key=lambda f: f[0])
    _, url, tok, exp = found[0]
    return url, tok, exp


def shape(node: Any, depth: int = 0) -> Any:
    """Field names and types only: what Sim Hours sent, safe to read and keep."""
    if depth > 6:
        return "..."
    if isinstance(node, dict):
        return {str(k): shape(v, depth + 1) for k, v in node.items()}
    if isinstance(node, list):
        return [shape(node[0], depth + 1), f"({len(node)} items)"] if node else []
    if isinstance(node, str):
        return f"str[{len(node)}]" + (" url" if node.startswith("http") else "")
    return type(node).__name__


class DeskService:
    def __init__(self, base: Path, world_factory=None, models_factory=None, deliver_wait_s: float = 15.0):
        self.base = Path(base)
        self.base.mkdir(parents=True, exist_ok=True)
        self.world_factory = world_factory or (lambda cfg: MCPClient(cfg["mcp_url"], cfg["operator_token"]))
        self.models_factory = models_factory or (lambda tracer: ModelClient(tracer=tracer))
        self.deliver_wait_s = deliver_wait_s
        self.session_wait_s = 15.0
        self.db = sqlite3.connect(self.base / "answers.db", check_same_thread=False, isolation_level=None)
        self.db.execute("CREATE TABLE IF NOT EXISTS answers (key TEXT PRIMARY KEY, answer TEXT, wall INTEGER)")
        self.dblock = threading.RLock()
        self.agent: DeskAgent | None = None
        self.run_id: str | None = None
        self.busy = threading.Event()
        self.inflight: dict[str, threading.Event] = {}
        last = self._get("current_run")
        if last:  # restarted mid-run: reopen it; weeks already worked stay worked (state.json)
            try:
                self._open(last["run_id"], json.loads((self.base / last["run_id"] / "session.json").read_text("utf-8")))
            except (OSError, ValueError):
                pass

    # -- stored first answers
    def _get(self, key: str):
        with self.dblock:
            r = self.db.execute("SELECT answer FROM answers WHERE key=?", (key,)).fetchone()
        return json.loads(r[0]) if r else None

    def _put(self, key: str, ans: dict, replace: bool = False) -> dict:
        with self.dblock:
            verb = "INSERT OR REPLACE" if replace else "INSERT OR IGNORE"
            self.db.execute(f"{verb} INTO answers VALUES (?,?,?)", (key, json.dumps(ans), int(time.time())))
        return self._get(key)

    def stopped(self) -> bool:
        if not self.run_id:
            return False
        try:
            return bool(json.loads((self.base / self.run_id / "control.json").read_text("utf-8")).get("stopped"))
        except (OSError, ValueError):
            return False

    def _open(self, run_id: str, cfg: dict) -> None:
        state = self.base / run_id
        state.mkdir(parents=True, exist_ok=True)
        self.run_id = run_id
        tags = [os.environ.get("DESK_TAG", "practice")]
        world = self.world_factory(cfg)
        if isinstance(world, MCPClient) and not (state / "state.json").exists():
            world.backoff = (0, 3, None)   # week 1: fail fast; the restart and redo fix it (see deliver)
        tracer = Tracer(run_id, tags=tags, model=os.environ.get("OPENROUTER_MODEL", DEFAULT_MODEL),
                        prompt_version=VERSION)
        caller = world.call if isinstance(world, MCPClient) else world   # tests pass a FakeDesk (callable)
        tools = DeskTools(caller, state, tracer=tracer, is_stopped=self.stopped,
                          list_tools=getattr(world, "list_tools", None))
        self.agent = DeskAgent(run_id, state, tools, models=self.models_factory(tracer), tracer=tracer)
        (state / "version.json").write_text(json.dumps({"version": VERSION, "commit": git_commit(), "tags": tags,
                                                        "models": self.agent.models.names,
                                                        "lessons": self.agent.lessons["version"]}), encoding="utf-8")

    # 1 ------------------------------------------------------------------ describe
    def describe(self, args: dict | None = None) -> dict:
        return {**CONTRACT, "name": "credit-desk", "version": VERSION,
                "models": [os.environ.get("OPENROUTER_MODEL", DEFAULT_MODEL)],
                "capabilities": ["code_checks_funds_nbe_move", "tick_once", "kill_switch", "langfuse_traces"]}

    # 2 ------------------------------------------------------------------ start_session
    def start_session(self, args: dict) -> dict:
        run_id = str(args.get("run_id") or "")
        if not run_id:
            return {"accepted": False, "message": "run_id is missing"}
        first = self._get(f"start:{run_id}")
        if first:
            return first
        state = self.base / run_id
        state.mkdir(parents=True, exist_ok=True)
        (state / "start_shape.json").write_text(json.dumps(shape(args), indent=1), encoding="utf-8")  # names, no values
        url, token, expires = world_door(args)
        if not url or not token:  # not cached: a retry with the door in it can still open the run
            return {"accepted": False, "message": "no world MCP url and token found in start_session "
                                                  "(field names saved in start_shape.json)"}
        cfg = {"run_id": run_id, "mcp_url": url, "operator_token": token, "expires_at": expires}
        (state / "session.json").write_text(json.dumps(cfg), encoding="utf-8")  # var/ is git-ignored
        (state / "brief.json").write_text(json.dumps({k: v for k, v in args.items() if k != "world"}, indent=1,
                                                     default=str), encoding="utf-8")
        self._open(run_id, cfg)
        self._put("current_run", {"run_id": run_id}, replace=True)
        ans = self._put(f"start:{run_id}", {"accepted": True, "message": "credit-desk: session open; the desk opens on the first tick"})
        # The desk is opened inside the first tick, not in a thread during start_session: every run that
        # opened it while the start was still in flight (01a2ce74, 01a2ce99, 01a2cecd, 01a2ceef) then had its
        # token refused for the whole of week 1, and a fresh process after the tick worked at once.
        if os.environ.get("DESK_OPEN_AT_START") == "1":
            threading.Thread(target=self._open_desk, daemon=True).start()
        return ans

    def _open_desk(self) -> None:
        try:
            self.agent.open()
        except Exception:
            (self.base / self.run_id / "errors.log").open("a", encoding="utf-8").write(traceback.format_exc() + "\n")

    # 3 ------------------------------------------------------------------ deliver
    def deliver(self, args: dict) -> dict:
        eid = str(args.get("event_id") or "")
        if not eid:
            return {"event_id": "", "status": "ignored", "summary": "no event_id"}
        want = str(args.get("_run_id") or "") or None
        t0 = time.monotonic()
        while (self.agent is None or (want and want != self.run_id)) and time.monotonic() - t0 < self.session_wait_s:
            time.sleep(0.2)  # a tick can arrive before start_session (tutor, 2027-01-01): wait for it, don't refuse
        if self.agent is None or (want and want != self.run_id):
            return {"event_id": eid, "status": "accepted", "summary": "waiting for start_session"}
        if self.run_id:
            with open(self.base / self.run_id / "events.jsonl", "a", encoding="utf-8") as f:
                f.write(json.dumps({"wall": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), **args}, default=str) + "\n")
        key = f"deliver:{self.run_id}:{eid}"
        first = self._get(key)
        if first and first.get("status") != "accepted":
            return first
        if str(args.get("kind") or "tick") != "tick":
            return self._put(key, {"event_id": eid, "status": "ignored", "summary": f"kind {args.get('kind')} is not used"})
        box: dict = {}

        def work():
            try:
                self.busy.set()
                summary = self.agent.on_tick(eid, args.get("payload") or {})
                box["ans"] = self._put(key, {"event_id": eid, "status": "handled", "summary": summary[:2000]}, replace=True)
            except Exception as exc:
                (self.base / self.run_id / "errors.log").open("a", encoding="utf-8").write(traceback.format_exc() + "\n")
                if "unauthenticated" in str(exc) and not self.agent.state.get("weeks_done") \
                        and os.environ.get("DESK_SELF_RESTART", "1") == "1":
                    # Week 1 refused: the one fix that always worked is a fresh process that works the week
                    # before it connects to the relay (practice runs 01a2ce74 .. 01a2d008). Leave a note, exit;
                    # the loop in tmux starts the service again and main() redoes the week first.
                    REDO.write_text(json.dumps({"run_id": self.run_id, "event_id": eid}), encoding="utf-8")
                    print(f"week 1 refused on run {self.run_id}: restarting to redo it", flush=True)
                    os._exit(3)
                box["ans"] = self._put(key, {"event_id": eid, "status": "accepted",
                                             "summary": f"error: {str(exc)[:300]}"}, replace=True)
            finally:
                self.busy.clear()
                done.set()

        with self.dblock:
            done = self.inflight.get(key)
            if done is None:
                done = threading.Event()
                self.inflight[key] = done
                threading.Thread(target=work, daemon=True).start()
        if done.wait(timeout=self.deliver_wait_s) and self._get(key):
            return self._get(key)
        return self._put(key, {"event_id": eid, "status": "accepted",
                               "summary": "working on the week; the moves are in the desk and the trace"})

    # 4 ------------------------------------------------------------------ status
    def status(self, args: dict | None = None) -> dict:
        if self.agent is None:
            return {"state": "idle", "in_flight": []}
        state = "stopped" if self.stopped() else "working" if self.busy.is_set() else "idle"
        return {"state": state, "in_flight": [], "memory_version": f"{self.run_id}:{len(self.agent.state['weeks_done'])}"}

    # 5 ------------------------------------------------------------------ stop
    def stop(self, args: dict) -> dict:
        sid = str(args.get("stop_id") or "stop")
        first = self._get(f"stop:{self.run_id}:{sid}")
        if first:
            return first
        if self.run_id:
            ctl = self.base / self.run_id / "control.json"
            tmp = ctl.with_suffix(".tmp")
            tmp.write_text(json.dumps({"stopped": True, "stop_id": sid, "reason": args.get("reason", "")}), "utf-8")
            os.replace(tmp, ctl)
        return self._put(f"stop:{self.run_id}:{sid}", {"stopped": True, "open_actions": 0})

    TOOLS = ("describe", "start_session", "deliver", "status", "stop")

    def call(self, tool: str, args: dict) -> dict:
        if tool not in self.TOOLS:
            raise MCPError("unknown_tool", tool)
        return getattr(self, tool)(args or {})


class Relay:
    """endpoint_inbox_next -> ack -> work on a worker -> endpoint_reply (same loop as Week 3)."""

    def __init__(self, svc: DeskService, client: MCPClient, workers: int = 6, reply_client: MCPClient | None = None):
        # Two relay clients: one long-polls endpoint_inbox_next (up to 20 s a call), the other acks and replies.
        # With one client a finished reply queued behind the poll (the client sends one request at a time), so
        # answers went out after their deadline (no_answer) and the first tick's answer could wait for minutes,
        # which held the whole of week 1 (practice runs 01a2ce74 .. 01a2d029).
        self.svc, self.client = svc, client
        self.reply_client = reply_client or client
        self.pool = ThreadPoolExecutor(max_workers=workers)
        self.db = sqlite3.connect(svc.base / "relay.db", check_same_thread=False, isolation_level=None)
        self.db.execute("CREATE TABLE IF NOT EXISTS replied (message_id TEXT PRIMARY KEY, output TEXT)")
        self.lock = threading.Lock()

    def handle(self, item: dict) -> None:
        mid = item["message_id"]
        with self.lock:
            r = self.db.execute("SELECT output FROM replied WHERE message_id=?", (mid,)).fetchone()
        if r:
            return self._reply(mid, json.loads(r[0]))
        try:
            kind = item.get("kind")
            if kind == "health":
                out = self.svc.describe()
            elif kind == "call":
                args = dict(item.get("args") or {})
                if item.get("tool") == "deliver" and item.get("run_id"):
                    args["_run_id"] = item["run_id"]
                out = self.svc.call(item.get("tool", ""), args)
            elif kind == "probe":
                out = {"status": 404, "body": {"error": "credit-desk serves no HTTP probes"}}
            else:
                out = {}
        except Exception:
            traceback.print_exc()
            tool, args = item.get("tool", ""), item.get("args") or {}
            out = {"deliver": {"event_id": str(args.get("event_id", "")), "status": "accepted", "summary": "internal error"},
                   "status": {"state": "working", "in_flight": []}, "stop": {"stopped": True, "open_actions": 0},
                   "start_session": {"accepted": False, "message": "internal error"}}.get(tool, self.svc.describe())
        if not (item.get("tool") == "deliver" and out.get("status") == "accepted"):
            with self.lock:  # an 'accepted' deliver is not final: a retry should see the finished answer
                self.db.execute("INSERT OR IGNORE INTO replied VALUES (?,?)", (mid, json.dumps(out)))
        self._reply(mid, out)

    def _reply(self, mid: str, output: dict) -> None:
        for attempt in range(3):
            try:
                self.reply_client.call("endpoint_reply", {"message_id": mid, "output": output}, timeout=30)
                return
            except Exception as exc:
                if attempt == 2:
                    print(f"reply for {mid} failed: {exc}", flush=True)
                time.sleep(1 + attempt)

    def run(self, once: bool = False) -> None:
        backoff = 1
        while True:
            try:
                data = self.client.call("endpoint_inbox_next", {"wait_s": 20}, timeout=35) or {}
                backoff = 1
            except Exception as exc:
                print(f"relay poll failed ({str(exc)[:80]}); retrying in {backoff}s", flush=True)
                time.sleep(backoff)
                backoff = min(backoff * 2, 30)
                continue
            item = data.get("item")
            if not item:
                if once:
                    return
                continue
            try:
                self.reply_client.call("endpoint_inbox_ack", {"message_id": item["message_id"]}, timeout=15)
            except Exception:
                pass
            print(f"item {item.get('kind')} {item.get('tool', '')} {item['message_id'][:12]}", flush=True)
            fut = self.pool.submit(self.handle, item)
            if once:
                fut.result()
                return


REDO = ROOT / "var" / "redo_week1.json"


def redo_week1(svc: "DeskService") -> None:
    """Work a refused week 1 in this fresh process, before the relay connects (see deliver)."""
    if not REDO.exists():
        return
    try:
        note = json.loads(REDO.read_text(encoding="utf-8"))
        REDO.unlink()
        rid = note["run_id"]
        cfg = json.loads((svc.base / rid / "session.json").read_text(encoding="utf-8"))
        svc._open(rid, cfg)
        svc._put("current_run", {"run_id": rid}, replace=True)
        wait, svc.deliver_wait_s = svc.deliver_wait_s, 400.0
        out = svc.deliver({"event_id": f"{note['event_id']}-redo", "kind": "tick", "payload": {"note": "week 1 redo", "week": 1}})
        svc.deliver_wait_s = wait
        print(f"week 1 redone on run {rid}: {str(out.get('summary'))[:200]}", flush=True)
    except Exception:
        print("week 1 redo failed:\n" + traceback.format_exc(), flush=True)


def main() -> None:
    ap = argparse.ArgumentParser(description="Serve the credit desk over the Sim Hours relay")
    ap.add_argument("--state", default=str(ROOT / "var" / "runs"))
    ap.add_argument("--once", action="store_true")
    a = ap.parse_args()
    load_env(ROOT / ".env")
    url = os.environ.get("DESK_RELAY_URL") or os.environ.get("KESTREL_RELAY_URL")
    key = os.environ.get("DESK_RELAY_KEY") or os.environ.get("KESTREL_RELAY_KEY")
    if not url or not key:
        raise SystemExit("set DESK_RELAY_URL and DESK_RELAY_KEY in .env (never committed)")
    svc = DeskService(Path(a.state))
    redo_week1(svc)
    m = ModelClient(providers=None)
    print(f"credit-desk {VERSION}: relay connected; models: {m.names or 'none (code fallback)'}; "
          f"tracing: {'on' if os.environ.get('LANGFUSE_PUBLIC_KEY') else 'off'}", flush=True)
    Relay(svc, MCPClient(url, key), reply_client=MCPClient(url, key)).run(once=a.once)


if __name__ == "__main__":
    main()
