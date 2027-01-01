import json

import httpx

import desk.mcp_client as mc
from desk.mcp_client import MCPClient


def _client(handler):
    return MCPClient("https://world.test/mcp", "t", timeout=5, client=httpx.Client(transport=httpx.MockTransport(handler)))


def _answer(req, result):
    msg = json.loads(req.content)
    return {"jsonrpc": "2.0", "id": msg["id"], "result": result}


def test_json_and_event_stream_answers():
    def handler(req):
        msg = json.loads(req.content)
        if "id" not in msg:
            return httpx.Response(202)
        if msg["method"] == "initialize":
            return httpx.Response(200, json=_answer(req, {}), headers={"mcp-session-id": "s1"})
        body = ": ping\n\ndata: " + json.dumps(_answer(req, {"structuredContent": {"week": 3}})) + "\n\n"
        return httpx.Response(200, content=body.encode(), headers={"content-type": "text/event-stream"})
    c = _client(handler)
    assert c.call("credit_read_desk", {}) == {"week": 3}
    assert c.session_id == "s1"


def test_a_refused_token_is_retried_on_a_fresh_session(monkeypatch):
    monkeypatch.setattr(mc, "REFUSED_BACKOFF_S", (0, 0, None))
    seen = {"n": 0}

    def handler(req):
        msg = json.loads(req.content)
        if "id" not in msg:
            return httpx.Response(202)
        seen["n"] += 1
        if seen["n"] <= 2:                     # the first session is refused
            return httpx.Response(401)
        if msg["method"] == "initialize":
            return httpx.Response(200, json=_answer(req, {}))
        return httpx.Response(200, json=_answer(req, {"structuredContent": {"ok_after_retry": True}}))
    c = _client(handler)
    c._reset = lambda: setattr(c, "_ready", False)   # keep the mock transport
    assert c.call("credit_read_desk", {}) == {"ok_after_retry": True}
