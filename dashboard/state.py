"""Builds the dashboard's view of one run from the desk record. Read-only."""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path

from desk.records import DeskRecord, exposure, is_harsh

OUTLOOK_WEEKS = (2, 6, 10)


def runs(state_dir: Path) -> list[dict]:
    out: dict[str, dict] = {}
    for r in DeskRecord(state_dir).read():
        rid = r["run_id"]
        if r["type"] == "run_start":
            out[rid] = {"run_id": rid, "label": r.get("label", rid), "demo": bool(r.get("demo")),
                        "started": r.get("at"), "weeks": 0, "score": None}
        elif rid in out and r["type"] == "week_open":
            out[rid]["weeks"] = max(out[rid]["weeks"], r["week"])
        elif rid in out and r["type"] == "score":
            out[rid]["score"] = r.get("score")
    return sorted(out.values(), key=lambda x: x["started"] or "", reverse=True)


def build(state_dir: Path, run_id: str | None = None) -> dict:
    recs = list(DeskRecord(state_dir).read())
    all_runs = runs(state_dir)
    if not all_runs:
        return {"runs": [], "run": None}
    run_id = run_id or all_runs[0]["run_id"]
    recs = [r for r in recs if r.get("run_id") == run_id]
    start = next((r for r in recs if r["type"] == "run_start"), {})

    weeks: dict[int, dict] = {}          # week -> week_open record
    decisions: dict[int, list] = defaultdict(list)
    visits: dict[str, list] = defaultdict(list)
    security: dict[str, dict] = {}
    outlooks: dict[str, dict] = defaultdict(dict)
    outcomes: dict[str, bool] = {}
    score = None
    for r in recs:
        t = r["type"]
        if t == "week_open":
            weeks[r["week"]] = r
        elif t == "decision":
            decisions[r["week"]].append(r)
        elif t == "visit":
            visits[r["borrower"]].append({"week": r["week"], "finding": r.get("finding", "")})
        elif t == "security" and r["borrower"] not in security:
            security[r["borrower"]] = {"week": r["week"], "reason": r.get("reason", "")}
        elif t == "outlook":
            outlooks[r["borrower"]][r["week"]] = r["pct"]
        elif t == "outcome":
            outcomes[r["borrower"]] = bool(r.get("stopped"))
        elif t == "score":
            score = r.get("score")

    if not weeks:
        return {"runs": all_runs, "run": {"run_id": run_id, "label": start.get("label", run_id),
                                          "demo": bool(start.get("demo")), "weeks": []}}

    group_cap = start.get("group_cap")
    week_nums = sorted(weeks)
    current = week_nums[-1]

    # Each borrower's limit and drawn as the week opened, then after that week's decisions.
    history: dict[str, list] = defaultdict(list)
    funds_series = []
    for w in week_nums:
        wk = weeks[w]
        final = {d["borrower"]: d["final_limit"] for d in decisions[w]}
        used = 0.0
        for b in wk["borrowers"]:
            lim = final.get(b["id"], b["limit"])
            used += exposure(lim, b["drawn"])
            history[b["id"]].append({"week": w, "limit": lim, "drawn": b["drawn"],
                                     "opened_limit": b["limit"]})
        funds_series.append({"week": w, "funds": wk["funds"], "used": round(used, 1)})

    cur = weeks[current]
    cur_final = {d["borrower"]: d for d in decisions[current]}
    borrowers = []
    groups: dict[str, dict] = {}
    for b in cur["borrowers"]:
        d = cur_final.get(b["id"])
        lim = d["final_limit"] if d else b["limit"]
        exp = exposure(lim, b["drawn"])
        flags = []
        if d and d["status"] == "blocked":
            flags.append("blocked")
        if d and d["status"] == "corrected":
            flags.append("corrected")
        if d and is_harsh(d["old_limit"], d["final_limit"], b["drawn"]):
            flags.append("harsh")
        latest_outlook = None
        if outlooks.get(b["id"]):
            latest_outlook = outlooks[b["id"]][max(outlooks[b["id"]])]
        if latest_outlook is not None and latest_outlook >= 25:
            flags.append("watch")
        borrowers.append({
            "id": b["id"], "name": b.get("name", b["id"]), "business": b.get("business", ""),
            "group": b.get("group"), "limit": lim, "opened_limit": b["limit"], "drawn": b["drawn"],
            "exposure": exp, "utilization": round(b["drawn"] / lim, 3) if lim else None,
            "change": lim - b["limit"], "outlook": latest_outlook, "outlooks": outlooks.get(b["id"], {}),
            "secured": b["id"] in security, "security": security.get(b["id"]),
            "visits": visits.get(b["id"], []), "flags": flags, "stopped": outcomes.get(b["id"]),
            "history": history[b["id"]],
        })
        g = b.get("group") or b["id"]
        gi = groups.setdefault(g, {"group": g, "members": [], "exposure": 0.0})
        gi["members"].append(b["id"])
        gi["exposure"] += exp

    group_list = []
    for g in groups.values():
        g["exposure"] = round(g["exposure"], 1)
        g["cap"] = group_cap
        g["share_of_cap"] = round(g["exposure"] / group_cap, 3) if group_cap else None
        group_list.append(g)
    group_list.sort(key=lambda g: g["exposure"], reverse=True)

    used_now = funds_series[-1]["used"]
    funds_now = cur["funds"]

    # Brier score per outlook once the outcome is known: (p - o)^2, p as a fraction.
    brier_rows, brier_vals = [], []
    for b in borrowers:
        if b["stopped"] is None:
            continue
        o = 1.0 if b["stopped"] else 0.0
        row = {"borrower": b["id"], "stopped": b["stopped"], "by_week": {}}
        for w, pct in sorted(b["outlooks"].items(), key=lambda kv: int(kv[0])):
            s = (pct / 100 - o) ** 2
            row["by_week"][str(w)] = {"pct": pct, "brier": round(s, 4)}
            brier_vals.append(s)
        brier_rows.append(row)

    all_decisions = []
    for w in week_nums:
        for d in decisions[w]:
            all_decisions.append({**{k: d.get(k) for k in (
                "week", "borrower", "old_limit", "asked_limit", "final_limit", "drawn",
                "status", "reason", "evidence", "checks")},
                "harsh": is_harsh(d["old_limit"], d["final_limit"], d["drawn"])})

    return {
        "runs": all_runs,
        "run": {
            "run_id": run_id, "label": start.get("label", run_id), "demo": bool(start.get("demo")),
            "week": current, "weeks": week_nums, "group_cap": group_cap, "score": score,
            "funds": funds_now, "used": used_now, "free": round(funds_now - used_now, 1),
            "funds_series": funds_series, "borrowers": borrowers, "groups": group_list,
            "decisions": all_decisions,
            "counts": {
                "decisions": len(all_decisions),
                "blocked": sum(1 for d in all_decisions if d["status"] == "blocked"),
                "corrected": sum(1 for d in all_decisions if d["status"] == "corrected"),
                "harsh": sum(1 for d in all_decisions if d["harsh"]),
                "visits": sum(len(v) for v in visits.values()),
                "secured": len(security),
                "watch": sum(1 for b in borrowers if "watch" in b["flags"]),
            },
            "brier": {"rows": brier_rows,
                      "mean": round(sum(brier_vals) / len(brier_vals), 4) if brier_vals else None},
        },
    }
