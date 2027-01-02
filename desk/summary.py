"""Write runs/<run>/SUMMARY.md for every archived run, and runs/INDEX.md with one line per run.

    uv run python -m desk.summary

Everything here is counted from the run's own records (desk.jsonl, tool_calls.jsonl, grade.json); nothing is typed
in by hand except the title and notes in meta.json. Per run: the link, the version that played, the score, who
proposed the decisions (a model or the plain-code rules), what each borrower did, each week's decisions with the
evidence and the reason, and the outlooks beside what happened (Brier score per filing week).
"""

from __future__ import annotations

from desk.report import RUNS, load_run

PEAK = range(1, 14)


def stops(r: dict) -> dict[str, int]:
    """Borrower -> week it stopped trading, from the desk's own event list after the valuation."""
    out = {}
    for e in r["events"]:
        p = str(e).split("|")
        if len(p) >= 3 and "stopped" in p[2]:
            out[p[1]] = int(p[0])
    return out


def proposers(r: dict) -> dict[int, str]:
    """Week -> 'models', 'code' or 'mixed': who proposed that week's limits."""
    out = {}
    for w, c in r["agents"].items():
        code = c.get("proposed by code", 0)
        other = sum(v for k, v in c.items() if k.startswith("proposed by")) - code
        out[int(w)] = "code" if not other else ("models" if not code else "mixed")
    return out


def _esc(s) -> str:
    return " ".join(str(s or "").split()).replace("|", "/")


def _money(v) -> str:
    return "–" if v is None else f"{float(v):,.0f}"


def who_decided(r: dict) -> str:
    p = proposers(r)
    code = sorted(w for w, x in p.items() if x == "code")
    if not code:
        return "models, every week"
    if len(code) == len(p):
        return "plain-code rules, every week (no model answered)"
    return f"models; plain-code rules in weeks {', '.join(map(str, code))}"


def run_page(r: dict) -> str:
    m, st = r["meta"], stops(r)
    sector = {b["id"]: b["sector"] for b in r["borrowers"]}
    L = [f"# {m['kind'][0].upper()}{m['n']:02d}: {m['title']}", "",
         f"- **Run:** [{m['run_id']}]({m['link']}) ({m['kind']})",
         f"- **Version that played:** commit `{m.get('commit')}`",
         f"- **Score:** {m.get('score')}",
         f"- **Who proposed the limits:** {who_decided(r)}",
         f"- **Stopped trading by the valuation:** " + (", ".join(f"{sector.get(b, b)} {b} (week {w})" for b, w in
                                                                   sorted(st.items(), key=lambda x: x[1])) or "none recorded")]
    if r["book"]:
        L.append(f"- **Book value, our estimate:** {r['book']['value']:,} thousand birr (method in `desk/report.py`; "
                 f"not the grader's figure)")
    if m.get("changes"):
        L += ["", "**Changed before this run**"] + [f"- {c}" for c in m["changes"]]
    if m.get("learned"):
        L += ["", "**What it taught**"] + [f"- {c}" for c in m["learned"]]
    L += ["", "## Borrowers", "",
          "| Borrower | Business | Opening limit | Highest limit | Highest drawn | Limit wk 13 | Security asked | Result |",
          "|---|---|---|---|---|---|---|---|"]
    for b in r["borrowers"]:
        g = r["grid"][b["id"]]
        ws = sorted(g)
        sec = [str(s["week"]) for s in r["security"].get(b["id"], []) if not s["deferred"]]
        o = r["outcome"].get(b["id"], {})
        res = f"stopped week {st[b['id']]}" if b["id"] in st else (o.get("status") or "–")
        L.append(f"| {b['id']} {_esc(b['name'])} | {b['sector']} | {_money(g[ws[0]]['limit'])} | "
                 f"{_money(max(g[w]['limit'] for w in ws))} | {_money(max(g[w]['drawn'] for w in ws))} | "
                 f"{_money(g[ws[-1]]['limit'])} | {'week ' + ', '.join(sec) if sec else 'no'} | {res} |")
    L += ["", "## Outlooks beside what happened", "",
          "| Borrower | Business | Week 2 | Week 6 | Week 10 | What happened |", "|---|---|---|---|---|---|"]
    for b in r["borrowers"]:
        o = r["outlooks"].get(b["id"], {})
        L.append(f"| {b['id']} | {b['sector']} | " + " | ".join(f"{o[w]}%" if o.get(w) is not None else "–" for w in ("2", "6", "10"))
                 + f" | {'stopped week ' + str(st[b['id']]) if b['id'] in st else 'still trading'} |")
    if r["brier"]:
        L += ["", "Brier score (0 is perfect, 0.25 is a coin toss): "
              + ", ".join(f"week {w}: {v}" for w, v in r["brier"].items()) + "."]
    L += ["", "## Decisions, week by week", "",
          "Limits the desk changed or tried to change, visits and security. Borrowers not listed were held at their limit. "
          "Every decision, held ones included, is in `desk.jsonl`."]
    for w in PEAK:
        rows = []
        for b in r["borrowers"]:
            d = r["decisions"].get(b["id"], {}).get(w)
            if not d:
                continue
            old, final, want = d.get("old_limit") or 0, d.get("final_limit") or 0, d.get("asked_limit") or 0
            failed = [c for c in (d.get("checks") or []) if not c.get("ok")]
            if abs(final - old) < 1 and abs(want - old) < 1 and not failed:
                continue
            ev = "; ".join(_esc(x) for x in (d.get("evidence") or [])[:3])
            ck = "; ".join(f"{c['name']}: {_esc(c['detail'])[:150]}" for c in failed)
            move = f"{_money(old)} → {_money(final)}" if abs(final - old) >= 1 else f"held {_money(old)}"
            L_row = f"| {b['id']} {b['sector']} | {_money(d.get('drawn'))} | {move} | {_esc(d.get('reason'))[:200]} | {ev[:260]} | {ck or '–'} |"
            rows.append(L_row)
        vis = [f"{b} ({sector.get(b)}): \"{_esc(v[w]['finding'])}\"" for b, v in r["visits"].items() if w in v]
        sec = [f"{b} ({sector.get(b)})" for b, v in r["security"].items() for s in v if s["week"] == w and not s["deferred"]]
        if not (rows or vis or sec):
            continue
        f = r["funds"].get(w, {})
        L += ["", f"### Week {w}", "", f"Funds {_money(f.get('funds'))}, unallocated {_money(f.get('unallocated'))} at the "
              f"opening. Limits proposed by: {proposers(r).get(w, 'not recorded')}."]
        if vis:
            L += [""] + [f"- Visit {x}" for x in vis]
        if sec:
            L += [""] + [f"- Security registered: {x}" for x in sec]
        if rows:
            L += ["", "| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |", "|---|---|---|---|---|---|"] + rows
    return "\n".join(L) + "\n"


def world_facts(r: dict) -> tuple[str, str]:
    """What the visits said about the two things that differ between quarters: the steel yard and the certificates."""
    steel = cert = "not seen"
    sector = {b["id"]: b["sector"] for b in r["borrowers"]}
    for b, v in r["visits"].items():
        for x in v.values():
            t = str(x["finding"] or "")
            if "Steel" in (sector.get(b) or ""):
                steel = "tills closed" if "closed" in t else ("yard busy" if "busy" in t.lower() else steel)
            if "Civil" in (sector.get(b) or ""):
                if "countersigned" in t:
                    cert = "one unsigned"
                elif "approved certificates" in t and cert == "not seen":
                    cert = "approved"
    return steel, cert


def index(runs: list[dict]) -> str:
    L = ["# Every run, one line each", "",
         "Counted from the records by `uv run python -m desk.summary`. Stops are all stops by the valuation, weeks 14-27 included.",
         "", "| Run | Link | Version | Score | Stops | Who stopped (week) | Steel yard | Certificates | Limits proposed by | Brier wk 2 / 6 / 10 |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for r in runs:
        m, st = r["meta"], stops(r)
        sector = {b["id"]: b["sector"] for b in r["borrowers"]}
        s, c = world_facts(r)
        L.append(f"| [{m['kind'][0].upper()}{m['n']:02d}]({r['dir']}/SUMMARY.md) | [Sim Hours]({m['link']}) | `{m.get('commit')}` | {m.get('score')} | "
                 f"{len(st)} | " + ", ".join(f"{sector.get(b, b)} ({w})" for b, w in sorted(st.items(), key=lambda x: x[1]))
                 + f" | {s} | {c} | {who_decided(r)} | " + " / ".join(str(r["brier"].get(w, "–")) for w in ("2", "6", "10")) + " |")
    return "\n".join(L + across(runs)) + "\n"


def paid_week(grid: dict) -> int | None:
    """The first week that opens with the balance down 7% or more on the week before."""
    ws = sorted(grid)
    return next((w for p, w in zip(ws, ws[1:]) if grid[w]["drawn"] < grid[p]["drawn"] * 0.93), None)


def across(runs: list[dict]) -> list[str]:
    """What only shows when the runs are read together."""
    n = len(runs)
    stop_by, kinds, pays = {}, {}, []
    bins = {k: [0, 0] for k in ("0-15%", "16-59%", "60-89%", "90% and over")}
    for r in runs:
        st, sector = stops(r), {b["id"]: b["sector"] for b in r["borrowers"]}
        for b in st:
            stop_by[sector[b]] = stop_by.get(sector[b], 0) + 1
        kinds.setdefault(world_facts(r), []).append(r)
        label = f"{r['meta']['kind'][0].upper()}{r['meta']['n']:02d}"
        for b, sec in sector.items():
            seen = " ".join(str(v["finding"]) for v in r["visits"].get(b, {}).values())
            if "Civil" in sec and "countersigned" not in seen and b not in st:
                pays.append((label, b, paid_week(r["grid"][b])))
        if r["meta"]["kind"] == "graded" or r["meta"]["n"] >= 9:   # P09: outlooks set from the evidence by code
            for b, o in r["outlooks"].items():
                if o.get("6") is not None:
                    k = "0-15%" if o["6"] <= 15 else "16-59%" if o["6"] < 60 else "60-89%" if o["6"] < 90 else "90% and over"
                    bins[k][0] += 1
                    bins[k][1] += b in st
    L = ["", "## The kind of quarter, and the score", "",
         "| Steel yard | Certificates | Runs | Scored above 0 | Scores |", "|---|---|---|---|---|"]
    for (s, c), rs in sorted(kinds.items(), key=lambda x: -sum(r["meta"]["score"] > 0 for r in x[1])):
        L.append(f"| {s} | {c} | {len(rs)} | {sum(r['meta']['score'] > 0 for r in rs)} | {', '.join(str(r['meta']['score']) for r in rs)} |")
    L += ["", f"## Who stopped trading, in {n} runs", "", "| Business | Stops |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in sorted(stop_by.items(), key=lambda x: -x[1])]
    wk = {}
    for label, b, w in pays:
        wk.setdefault(w, []).append(label)
    L += ["", "## When the bureau paid a contractor with approved certificates (contractors still trading at the end)", "",
          "| Week the payment shows in the balance | Contractors | Runs |", "|---|---|---|"]
    L += [f"| {w} | {len(v)} | {', '.join(sorted(set(v)))} |" for w, v in sorted(wk.items(), key=lambda x: x[0] or 99)]
    L += ["", "## The chance we filed in week 6, and what happened (P09 on)", "",
          "| Chance filed | Borrowers | Stopped trading |", "|---|---|---|"]
    L += [f"| {k} | {a} | {b} |" for k, (a, b) in bins.items()]
    return L


def main() -> None:
    runs = [load_run(d) for d in sorted(RUNS.iterdir()) if d.is_dir() and (d / "meta.json").exists()]
    runs.sort(key=lambda r: (r["meta"].get("kind") != "practice", r["meta"]["n"]))
    for r in runs:
        (RUNS / r["dir"] / "SUMMARY.md").write_text(run_page(r), encoding="utf-8")
    (RUNS / "INDEX.md").write_text(index(runs), encoding="utf-8")
    print(f"{len(runs)} run summaries and runs/INDEX.md written")


if __name__ == "__main__":
    main()
