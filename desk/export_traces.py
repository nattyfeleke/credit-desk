"""Read a run's trace back from Langfuse and write it into the repository.

    set -a; . ./.env; set +a
    python -m desk.export_traces RUN_ID [--state var] [--out runs]

Writes runs/<RUN_ID>/trace.jsonl (every observation, with input and output),
runs/<RUN_ID>/scores.jsonl, and runs/<RUN_ID>/decisions.jsonl: the desk's own
decision records joined to the trace by trace_id, so each move carries its
evidence, reason, check result and a link back to the full trace.

Reads lag ingestion by 15-30 seconds, so this retries until the trace appears.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path
from typing import Any

from desk.records import DeskRecord


def _dump(obj: Any) -> dict:
    if hasattr(obj, "model_dump"):
        return obj.model_dump(mode="json")
    if hasattr(obj, "dict"):
        return obj.dict()
    return dict(obj)


def _pages(call, **kw) -> list[dict]:
    """Follow meta.cursor until the last page."""
    out, cursor = [], None
    while True:
        page = call(**kw, **({"cursor": cursor} if cursor else {}))
        out += [_dump(x) for x in page.data]
        meta = getattr(page, "meta", None)
        cursor = getattr(meta, "cursor", None) or getattr(meta, "next_cursor", None)
        if not cursor or not page.data:
            return out


def fetch(client, trace_id: str, tries: int = 8, wait: float = 5.0) -> tuple[list[dict], list[dict]]:
    for _ in range(tries):
        obs = _pages(client.api.observations.get_many, trace_id=trace_id, fields="basic,io")
        if obs:
            scores = _pages(client.api.scores.get_many, trace_id=trace_id, fields="subject")
            return obs, scores
        time.sleep(wait)  # flush() means delivered, not yet readable
    raise SystemExit(f"trace {trace_id} not readable after {tries * wait:.0f}s; check region and run id")


def export(run_id: str, state_dir: Path, out_dir: Path) -> Path:
    from langfuse import Langfuse
    client = Langfuse()
    trace_id = client.create_trace_id(seed=run_id)  # same seed as the run used
    obs, scores = fetch(client, trace_id)
    dest = out_dir / run_id
    dest.mkdir(parents=True, exist_ok=True)
    url = client.get_trace_url(trace_id=trace_id)

    def write(name: str, rows: list[dict]) -> None:
        with open(dest / name, "w", encoding="utf-8") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False, default=str) + "\n")

    obs.sort(key=lambda o: str(o.get("start_time") or o.get("startTime") or ""))
    write("trace.jsonl", obs)
    write("scores.jsonl", scores)
    decisions = [dict(r, trace_id=r.get("trace_id") or trace_id, trace_url=r.get("trace_url") or url)
                 for r in DeskRecord(state_dir).read()
                 if r["type"] == "decision" and r.get("run_id") == run_id]
    write("decisions.jsonl", decisions)
    refused = sum(1 for s in scores if s.get("name") == "check_refused" and s.get("value") in (1, True))
    print(f"{run_id}: {len(obs)} observations, {len(decisions)} decisions, "
          f"{refused} refused checks -> {dest}\n{url}")
    return dest


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("run_id")
    p.add_argument("--state", default="var", type=Path)
    p.add_argument("--out", default="runs", type=Path)
    a = p.parse_args()
    export(a.run_id, a.state, a.out)
