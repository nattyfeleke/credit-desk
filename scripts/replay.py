"""Replay one version of the desk's code over the books of the archived runs, weeks 1-6, without Sim Hours or a model.

    python scripts/replay.py CODE_DIR OUT.json          # one version over every archived run
    python scripts/replay.py --table docs/replay.md NAME=OUT.json ...   # the versions side by side

It feeds the recorded desk, statements, files and visit notes of a run to the version's own rules, starts from the
limits the recorded agents proposed, and keeps the limits that version would have set. It answers one question: what
would this version have done with that book in the weeks when money can still be moved? What borrowers draw is what they
drew in the recorded run, so it can't show who would have survived. Only a live run shows that.
"""
import glob
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHOW = {"Steel": "Steel", "Metal": "Metal works", "Build": "Building materials", "Gener": "General wholesale"}


def unw(r):
    return r.get("response", r) if isinstance(r, dict) else r


def replay(A, d: Path) -> dict:
    biz, dec = {}, {}
    for line in open(d / "desk.jsonl", encoding="utf-8"):
        r = json.loads(line)
        if r["type"] == "week_open":
            biz.update({b["id"]: b["business"] for b in r["borrowers"]})
        elif r["type"] == "decision":
            dec.setdefault(r["week"], {}).setdefault(r["borrower"], r)
    desks, st, files, vis = {}, {}, {}, {}
    for line in open(d / "tool_calls.jsonl", encoding="utf-8"):
        e = json.loads(line)
        r, t = unw(e.get("result")), e["tool"]
        if not isinstance(r, dict):
            continue
        if t == "credit_read_desk" and "week" in r:
            desks.setdefault(r["week"], json.loads(json.dumps(r)))
        elif t == "credit_read_statement":
            for x in r.get("rows") or r.get("lines") or []:
                st.setdefault(e["args"]["borrower"], set()).add(x)
        elif t == "credit_read_file":
            files[e["args"]["borrower"]] = r
        elif t == "credit_send_officer" and r.get("seen"):
            vis.setdefault(e["args"]["borrower"], json.dumps(r))
    lim = {b["id"]: float(b["limit"]) for b in desks[min(desks)]["borrowers"]}
    op, tmp, cur, held, secs = dict(lim), Path(tempfile.mkdtemp()), {}, set(), {}

    def call(name, a=None):
        a = a or {}
        if name == "credit_read_desk":
            return cur["d"]
        if name == "credit_read_statement":
            f, t = a.get("from_week", -99), min(a.get("to_week", 99), cur["w"])
            return {"lines": [x for x in sorted(st.get(a["borrower"], ()), key=lambda x: int(x.split("|")[0]))
                              if f <= int(x.split("|")[0]) <= t]}
        if name == "credit_send_officer":
            return json.loads(vis.get(a["borrower"], '{"seen": "nothing new"}'))
        if name == "credit_ask_security":
            held.add(a["borrower"])
            secs.setdefault(a["borrower"], cur["w"])
        if name == "credit_set_limit":
            dr = {b["id"]: b["drawn"] for b in cur["d"]["borrowers"]}
            bid, new = a["borrower"], float(a["limit"])
            left = {b: new if b == bid else lim[b] for b in lim}
            free = cur["d"]["funds"] - sum(max(left[b], dr[b]) for b in lim)
            if new > lim[bid] and free < 0:   # the real desk's answer while it is over its funds
                return {"error": "over_the_desk_funds", "unallocated": free}
            lim[bid] = new
            return {"ok": True, "unallocated": free}
        return {"ok": True}

    tools = A.DeskTools(call, tmp)
    wt = json.loads((d / "world_tools.json").read_text(encoding="utf-8")) if (d / "world_tools.json").exists() else []
    tools.schemas, tools._list_tools = {x["name"]: x.get("input") or {} for x in wt}, None
    ag = A.DeskAgent("replay", tmp, tools, ready_wait_s=0)
    ag.state["files"] = {k: A._text(v)[:700] for k, v in files.items()}
    ag.state["digest"] = {"caps": {}, "caps_from_text": {}}
    for w in range(1, 7):
        src = desks.get(w) or desks[min(x for x in desks if x > w)]
        x = json.loads(json.dumps(src))
        x["week"] = w
        for b in x["borrowers"]:
            b["limit"], b["security"] = lim[b["id"]], "registered" if b["id"] in held else "none"
        x["unallocated"] = x["funds"] - sum(max(b["limit"], b["drawn"]) for b in x["borrowers"])
        cur.update(d=x, w=w)
        s = {"week": w, "desk": A.normalize_desk(x)}
        for node in (ag.node_open_week, ag.node_read_statements, ag.node_plan_visits):
            s.update(node(s))
        rec = dec.get(w) or dec[min(k for k in dec if k > w)]
        s["decisions"] = {b: {"limit": float(rec[b].get("proposed_limit") or rec[b].get("asked_limit") or lim[b])
                              if b in rec else lim[b], "security": False, "evidence": []} for b in lim}
        ag._apply(w, s["book"], s["decisions"], s["caps"], s["feats"], s["visits"])
    steel = next(b for b in biz if biz[b].startswith("Steel"))
    return {"steel_yard": "not seen" if steel not in vis else "tills closed" if "closed" in vis[steel] else "busy",
            "limit": {biz[b][:5]: round(lim[b] / op[b], 2) for b in biz if biz[b][:5] in SHOW},
            "security": {biz[b][:5]: w for b, w in secs.items()}}


def check(data: dict) -> str:
    """The version that played a graded run, replayed on that run's book, against the limits the run really had."""
    out = []
    for name, res in data.items():
        for g in ("G01", "G02", "G03"):
            if g not in name:
                continue
            d = next((ROOT / "runs").glob(g + "-*"))
            live, op = {}, {}
            for line in open(d / "desk.jsonl", encoding="utf-8"):
                r = json.loads(line)
                if r["type"] == "week_open" and r["week"] in (1, 7):
                    for b in r["borrowers"]:
                        (op if r["week"] == 1 else live)[b["business"][:5]] = b["limit"]
            same = [k for k in SHOW if abs(live[k] / op[k] - res[g]["limit"][k]) <= 0.02]
            out.append(f"{g} replayed on the version that played it gives {len(same)} of {len(SHOW)} limits within 0.02 of the live run"
                       + "".join(f" ({SHOW[k]}: live {live[k] / op[k]:.2f}, replay {res[g]['limit'][k]:.2f})" for k in SHOW if k not in same))
    return "; ".join(out)


def table(out: Path, named: list[str]) -> None:
    data = {n: json.loads(Path(p).read_text()) for n, p in (x.split("=", 1) for x in named)}
    names, runs = list(data), list(next(iter(data.values())))
    L = ["# Each change replayed over every recorded book", "",
         "Made by `scripts/replay.py`: each version's own rules, run over the recorded books of every run for weeks 1-6, with no model. "
         "A figure is the limit at the end of week 6 divided by the opening limit; `s1` means security was asked in week 1. "
         "Borrowers draw what they drew in the recorded run, so this shows what a version would do, not who would survive. "
         "Check on the replay itself: " + check(data) + ".", ""]
    for key, label in SHOW.items():
        L += [f"## {label}", "", "| Run | Steel yard | " + " | ".join(names) + " |", "|---|---|" + "---|" * len(names)]
        for r in runs:
            cells = []
            for n in names:
                x = data[n][r]
                s = x["security"].get(key)
                cells.append(f"{x['limit'].get(key, 0):.2f}" + (f" s{s}" if s else ""))
            L.append(f"| {r} | {data[names[-1]][r]['steel_yard']} | " + " | ".join(cells) + " |")
        L.append("")
    out.write_text("\n".join(L), encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1] == "--table":
        table(Path(sys.argv[2]), sys.argv[3:])
    else:
        sys.path.insert(0, sys.argv[1])
        import desk.agent as agent_module
        res = {}
        for p in sorted(glob.glob(str(ROOT / "runs" / "[PG]*-*")), key=lambda p: (Path(p).name[0] == "G", Path(p).name)):
            if Path(p).name[:3] not in ("P03", "P04"):   # tool answers still changing shape in the first two
                res[Path(p).name[:3]] = replay(agent_module, Path(p))
        Path(sys.argv[2]).write_text(json.dumps(res, indent=1))
        print(sys.argv[1], len(res), "books")
