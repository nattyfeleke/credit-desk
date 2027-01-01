"""Archive one Sim Hours run into runs/<label>/ for the repo and the run explorer.

    uv run python -m desk.archive RUN_ID --n 5 --title "v3 LangGraph + keep-fed" \
        --changes "what changed before this run" [--grade grade.json] [--commit 581a245]

Copies the run's folder from the VPS without session.json (it holds the run token), adds meta.json
(number, link, the commit that played, the changes before it, the grade) and the grade's case list.
"""

from __future__ import annotations

import argparse
import io
import json
import subprocess
import tarfile
from pathlib import Path

HOST = "deploy@169.58.31.215"
ROOT = Path(__file__).resolve().parents[1]
KEEP = ("desk.jsonl", "tool_calls.jsonl", "events.jsonl", "state.json", "version.json", "brief.json",
        "pages.json", "files.json", "errors.log", "world_tools.json", "start_shape.json")
LINK = "https://simhours.10academy.org/play/runs/{run_id}"


def fetch(run_id: str, dest: Path) -> list[str]:
    files = " ".join(KEEP)
    cmd = ["ssh", HOST, f"cd ~/credit-desk/var/runs/{run_id} && tar czf - --ignore-failed-read {files} 2>/dev/null"]
    data = subprocess.run(cmd, capture_output=True, check=False).stdout
    got = []
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tar:
        for m in tar.getmembers():
            if m.isfile() and Path(m.name).name in KEEP:
                (dest / Path(m.name).name).write_bytes(tar.extractfile(m).read())
                got.append(Path(m.name).name)
    return got


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run_id")
    ap.add_argument("--n", type=int, required=True, help="practice run number")
    ap.add_argument("--title", required=True)
    ap.add_argument("--changes", action="append", default=[], help="what changed before this run (repeat per change)")
    ap.add_argument("--learned", action="append", default=[], help="what this run taught us (repeat per lesson)")
    ap.add_argument("--grade", help="grade.json taken from the run's debrief")
    ap.add_argument("--commit", help="the commit that played (default: from version.json)")
    ap.add_argument("--kind", default="practice")
    a = ap.parse_args()
    dest = ROOT / "runs" / f"{a.kind[0].upper()}{a.n:02d}-{a.run_id[:8]}"
    dest.mkdir(parents=True, exist_ok=True)
    got = fetch(a.run_id, dest)
    version = json.loads((dest / "version.json").read_text()) if (dest / "version.json").exists() else {}
    grade = json.loads(Path(a.grade).read_text()) if a.grade else None
    if grade:
        (dest / "grade.json").write_text(json.dumps(grade, indent=1), encoding="utf-8")
    meta = {"n": a.n, "kind": a.kind, "run_id": a.run_id, "title": a.title, "link": LINK.format(run_id=a.run_id),
            "commit": a.commit or version.get("commit"), "models": version.get("models"),
            "changes": [c.strip() for x in a.changes for c in x.split("\n") if c.strip()],
            "learned": [c.strip() for x in a.learned for c in x.split("\n") if c.strip()],
            "score": (grade or {}).get("composite"), "files": got}
    (dest / "meta.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
    print(f"archived {a.run_id} -> {dest.relative_to(ROOT)} ({len(got)} files, score {meta['score']})")


if __name__ == "__main__":
    main()
