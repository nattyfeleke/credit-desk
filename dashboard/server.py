"""The desk dashboard. Standard library only, read-only.

    python -m dashboard.server                       # reads ./var
    python -m dashboard.server --state var-demo      # the demo book (python -m dashboard.demo first)

The agent's own server can mount the same pages: call `respond(path, query, state_dir)`
for any GET under its /dashboard prefix and send back the (status, body, content type).
"""

from __future__ import annotations

import argparse
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from . import state as state_mod

STATIC = Path(__file__).resolve().parent / "static"


def respond(path: str, query: dict, state_dir: Path) -> tuple[int, bytes, str]:
    """Route one GET. `path` is relative to the dashboard's mount point."""
    path = "/" + path.strip("/")
    if path in ("/", "/index.html"):
        return 200, (STATIC / "index.html").read_bytes(), "text/html; charset=utf-8"
    if path == "/api/runs":
        return 200, json.dumps(state_mod.runs(state_dir)).encode(), "application/json"
    if path == "/api/state":
        run = (query.get("run") or [None])[0]
        return 200, json.dumps(state_mod.build(state_dir, run)).encode(), "application/json"
    return 404, b'{"error":"not found"}', "application/json"


def make_handler(state_dir: Path):
    class Handler(BaseHTTPRequestHandler):
        server_version = "credit-desk-dashboard/1"

        def log_message(self, fmt, *args):
            pass

        def do_GET(self):
            u = urlparse(self.path)
            p = u.path
            if p == "/healthz":
                code, body, ctype = 200, b'{"ok":true}', "application/json"
            else:
                if p.startswith("/dashboard"):
                    p = p[len("/dashboard"):]
                code, body, ctype = respond(p, parse_qs(u.query), state_dir)
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

    return Handler


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--state", default=os.environ.get("DESK_STATE", "var"))
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8800)
    a = ap.parse_args()
    srv = ThreadingHTTPServer((a.host, a.port), make_handler(Path(a.state)))
    print(f"desk dashboard on http://{a.host}:{a.port}/  (state: {a.state})")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
