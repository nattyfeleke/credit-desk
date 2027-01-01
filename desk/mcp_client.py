"""A small MCP client over Streamable HTTP (JSON-RPC 2.0). Reused from the Week 3 operator agent (same author).

- the Sim Hours relay server (/api/mcp/relay), where our agent asks for work, and
- the world's MCP server (world.mcp_url from start_session), where our agent acts.

Both answer plain JSON or a short SSE stream; both are called with a Bearer token.
Tokens are passed in, never logged.
"""

from __future__ import annotations

import itertools
import json
import threading
import time
from typing import Any

import httpx


class MCPError(Exception):
    def __init__(self, code: str, message: str = ""):
        super().__init__(f"{code}: {message}"[:300])
        self.code, self.message = code, message


REFUSED_BACKOFF_S = (0, 5, 15, 30, 60, 90, 120, None)  # ~5.5 min of fresh sessions after a refused token; None = give up


class MCPClient:
    def __init__(self, url: str, token: str, timeout: float = 40.0, client: httpx.Client | None = None):
        self.url, self._token = url, token
        self._timeout = timeout
        self.http = client or httpx.Client(timeout=timeout)
        self.session_id: str | None = None
        self._ids = itertools.count(1)
        self._ready = False
        self.backoff = REFUSED_BACKOFF_S
        self._lock = threading.RLock()  # one request at a time: the world binds a token to one MCP session

    def _headers(self) -> dict:
        h = {"Authorization": f"Bearer {self._token}", "Content-Type": "application/json",
             "Accept": "application/json, text/event-stream", "MCP-Protocol-Version": "2025-06-18"}
        if self.session_id:
            h["Mcp-Session-Id"] = self.session_id
        return h

    def _post(self, msg: dict, timeout: float | None = None) -> dict | None:
        """One request with a hard deadline. An event stream is read line by line and left as soon as our
        answer is in it: the read timeout only counts the gap between chunks, so a stream kept open with
        pings never timed out (practice run 01a2ce99: the open thread hung for minutes)."""
        tmo = timeout if timeout is not None else self._timeout
        deadline = time.monotonic() + tmo
        with self.http.stream("POST", self.url, headers=self._headers(), content=json.dumps(msg),
                              timeout=httpx.Timeout(tmo)) as r:
            if r.status_code == 401:
                raise MCPError("unauthenticated", "the server refused the token")
            if r.status_code >= 400:
                r.read()
                raise MCPError(f"http_{r.status_code}", r.text[:200])
            sid = r.headers.get("mcp-session-id")
            if sid:
                self.session_id = sid
            if "id" not in msg:
                return None
            if r.headers.get("content-type", "").startswith("text/event-stream"):
                for line in r.iter_lines():
                    if line.startswith("data:"):
                        try:
                            data = json.loads(line[5:].strip())
                        except ValueError:
                            data = {}
                        if isinstance(data, dict) and data.get("id") == msg["id"]:
                            return data
                    if time.monotonic() > deadline:
                        raise MCPError("network", f"no answer in the event stream after {tmo:.0f} s")
                raise MCPError("bad_response", "no answer in the event stream")
            r.read()
            if not r.content:
                return None
            return r.json()

    def _rpc(self, method: str, params: dict, timeout: float | None = None) -> Any:
        msg = {"jsonrpc": "2.0", "id": next(self._ids), "method": method, "params": params}
        data = self._post(msg, timeout)
        if data is None:
            raise MCPError("bad_response", "empty answer")
        if "error" in data:
            raise MCPError(str(data["error"].get("code")), data["error"].get("message", ""))
        return data.get("result")

    def initialize(self) -> None:
        if self._ready:
            return
        self._rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                 "clientInfo": {"name": "credit-desk", "version": "0.1.0"}})
        try:
            self._post({"jsonrpc": "2.0", "method": "notifications/initialized"})
        except MCPError:
            pass  # stateless servers may not take notifications
        self._ready = True

    def list_tools(self) -> list[dict]:
        with self._lock:
            self.initialize()
            return (self._rpc("tools/list", {}) or {}).get("tools", [])

    def _reset(self) -> None:
        """A fresh MCP session on a fresh HTTP client: a refused token stayed refused on the old connection
        (practice runs 01a2ce4b, 01a2ce74) and worked at once from a new client."""
        self.session_id, self._ready = None, False
        try:
            self.http.close()
        except Exception:
            pass
        self.http = httpx.Client(timeout=self._timeout)

    def call(self, name: str, arguments: dict, timeout: float | None = None) -> Any:
        """Call a tool and return its data. Sim Hours tools answer {ok, data, error}; others plain content.
        A refused token is retried on a fresh MCP session, backing off up to about 5.5 minutes: the world binds a token to
        one session, and a new session was taken a few minutes later (practice runs 01a2ce74, 01a2ce99)."""
        try:
            with self._lock:
                for wait in self.backoff:
                    try:
                        self.initialize()
                        res = self._rpc("tools/call", {"name": name, "arguments": arguments}, timeout) or {}
                        break
                    except MCPError as exc:
                        if exc.code != "unauthenticated" or wait is None:
                            raise
                        self._reset()
                        time.sleep(wait)
        except httpx.HTTPError as exc:  # a timeout or a dropped connection is an answer too: "no answer"
            raise MCPError("network", f"{type(exc).__name__}: {exc}"[:200]) from exc
        body = res.get("structuredContent")
        if body is None:
            texts = [c.get("text", "") for c in res.get("content", []) if c.get("type") == "text"]
            try:
                body = json.loads(texts[0]) if texts else {}
            except ValueError:
                body = {"text": texts[0]}
        if isinstance(body, dict) and "ok" in body and ("data" in body or "error" in body):
            if not body["ok"]:
                err = body.get("error") or {}
                raise MCPError(str(err.get("code", "error")), str(err.get("message", "")))
            return body.get("data")
        if res.get("isError"):
            raise MCPError("tool_error", json.dumps(body)[:200])
        return body
