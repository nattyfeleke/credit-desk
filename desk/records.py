"""The desk's record: one append-only JSON-lines file per state folder.

The agent writes every fact it learns and every move it makes here; the
dashboard and the run reports only read it. Amounts are thousand birr, as on
the Sim Hours desk.

Record types (field "type"):
  run_start  {run_id, label, funds, group_cap, demo?}
  week_open  {run_id, week, funds, borrowers: [{id, name, business, group, limit, drawn}]}
  decision   {run_id, week, borrower, old_limit, asked_limit, final_limit, drawn,
              status: applied|corrected|blocked, reason, evidence: [str], checks: [{name, ok, detail}]}
  visit      {run_id, week, borrower, finding}
  security   {run_id, week, borrower, reason}
  outlook    {run_id, week, borrower, pct}
  outcome    {run_id, borrower, stopped: bool}
  score      {run_id, score, detail?}

Every record also carries "at" (UTC time written). When tracing is on
(desk/tracing.py), run_start and decision records also carry trace_id and
trace_url, written by code from the live trace, so a reviewer can open the
exact run behind each move. Writes are fsync'd so a
crash never leaves half a line, and a reader skips any line it cannot parse.
"""

from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterator

FILE_NAME = "desk.jsonl"
TYPES = {"run_start", "week_open", "decision", "visit", "security", "outlook", "outcome", "score", "note"}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class DeskRecord:
    def __init__(self, state_dir: Path | str):
        self.dir = Path(state_dir)
        self.path = self.dir / FILE_NAME

    def write(self, rtype: str, **fields) -> dict:
        if rtype not in TYPES:
            raise ValueError(f"unknown record type {rtype!r}")
        if "run_id" not in fields:
            raise ValueError("every record needs a run_id")
        rec = {"type": rtype, "at": fields.pop("at", None) or _now(), **fields}
        self.dir.mkdir(parents=True, exist_ok=True)
        line = json.dumps(rec, ensure_ascii=False) + "\n"
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(line)
            f.flush()
            os.fsync(f.fileno())
        return rec

    def read(self) -> Iterator[dict]:
        if not self.path.exists():
            return
        with open(self.path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    continue  # a torn last line from a crash; skip it
                if isinstance(rec, dict) and rec.get("type") in TYPES:
                    yield rec


def exposure(limit: float, drawn: float) -> float:
    """Funds an open limit uses: the limit, or the drawn amount where that is higher."""
    return max(limit, drawn)


def is_harsh(old_limit: float, new_limit: float, drawn: float) -> bool:
    """The handbook's harsh step: below what is drawn and more than 3% under the old limit."""
    return new_limit < drawn and new_limit < old_limit * 0.97
