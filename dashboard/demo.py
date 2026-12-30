"""Write a made-up demo quarter so the dashboard has something to show before a real run.

    python -m dashboard.demo            # writes var-demo/desk.jsonl (replaces it)

Everything here is invented and every record is marked demo. It is not a Sim Hours
book and not the brief's example quarter.
"""

from __future__ import annotations

import random
from pathlib import Path

from desk.records import DeskRecord, exposure
from desk.tracing import Tracer

RUN = "demo-quarter"
FUNDS = 56_000
GROUP_CAP = 11_000          # demo figure; the real cap comes from the desk's handbook
MAX_MOVE = 0.25             # demo rule: one move changes a limit by at most 25%

BORROWERS = [
    # id, name, business, group, limit, drawn, health (+ grows, - declines)
    ("B01", "Kality Cement Traders", "Steel and cement wholesale", "G-Kality", 6400, 5100, 0.01),
    ("B02", "Kality Rebar Supply", "Steel and cement wholesale", "G-Kality", 4300, 3900, -0.01),
    ("B03", "Yirgalem Green Coffee", "Coffee export", "G-Sidama", 5200, 3000, 0.03),
    ("B04", "Sidama Highland Exports", "Coffee export", "G-Sidama", 4200, 2700, 0.02),
    ("B05", "Piassa Edible Oil", "Edible oil import", None, 5600, 5450, -0.06),
    ("B06", "Bole Stationery House", "School supplies", None, 3800, 1400, 0.00),
    ("B07", "Merkato General Goods", "General wholesale", None, 7200, 6600, -0.025),
    ("B08", "Akaki Metal Works", "Metal works", None, 4600, 3700, 0.015),
    ("B09", "Lebu Building Materials", "Building materials", None, 5800, 4600, 0.02),
    ("B10", "Gerji Civil Supplies", "Civil works supplies", None, 4400, 3300, 0.0),
]
BASE_RATE = {"Coffee export": 6, "Edible oil import": 10, "General wholesale": 9}


def build(out_dir: Path = Path("var-demo"), tracer: Tracer | None = None) -> Path:
    """Write the demo quarter. With Langfuse keys in the environment it is also traced."""
    tracer = tracer or Tracer(RUN, tags=["practice", "demo"])
    with tracer.run(input={"funds": FUNDS, "group_cap": GROUP_CAP}):
        return _quarter(out_dir, tracer)


def _quarter(out_dir: Path, tracer: Tracer) -> Path:
    rng = random.Random(7)
    out_dir.mkdir(parents=True, exist_ok=True)
    rec = DeskRecord(out_dir)
    if rec.path.exists():
        rec.path.unlink()
    rec.write("run_start", run_id=RUN, label="Demo quarter (made-up data)", funds=FUNDS,
              group_cap=GROUP_CAP, demo=True, **tracer.link())

    state = {b[0]: {"name": b[1], "business": b[2], "group": b[3], "limit": float(b[4]),
                    "drawn": float(b[5]), "health": b[6], "sales": 100.0} for b in BORROWERS}
    secured: set[str] = set()

    for week in range(1, 14):
        with tracer.tick(week):
            # The book moves: drawn follows trade; weak borrowers draw up to their limit.
            for bid, s in state.items():
                s["sales"] *= 1 + s["health"] + rng.uniform(-0.02, 0.02)
                if s["health"] < -0.02:
                    s["drawn"] = min(s["limit"], s["drawn"] * 1.03 + 40)
                else:
                    s["drawn"] = max(0.0, min(s["limit"], s["drawn"] * (1 + rng.uniform(-0.04, 0.05))))
                s["drawn"] = round(s["drawn"])
            with tracer.tool("read_desk", input={"week": week}) as t:
                t.update(output={"borrowers": len(state), "funds": FUNDS})
            rec.write("week_open", run_id=RUN, week=week, funds=FUNDS, borrowers=[
                {"id": bid, "name": s["name"], "business": s["business"], "group": s["group"],
                 "limit": s["limit"], "drawn": s["drawn"]} for bid, s in state.items()])

            # Two officer visits: the borrowers whose records disagree most.
            ranked = sorted(state, key=lambda b: (state[b]["drawn"] / state[b]["limit"]) - state[b]["sales"] / 100,
                            reverse=True)
            for bid in ranked[:2]:
                s = state[bid]
                finding = ("Shelves thin, owner says a large payer is late; stock below what the file claims"
                           if s["health"] < -0.02 else "Stock and activity match the statement")
                rec.write("visit", run_id=RUN, week=week, borrower=bid, finding=finding)

            for bid, s in state.items():
                old = s["limit"]
                util = s["drawn"] / old
                asked = old
                reason = None
                evidence = [f"statement wk{week}: sales index {s['sales']:.0f}", f"utilization {util:.0%}"]
                if s["health"] <= -0.05 and week == 3:
                    asked = max(s["drawn"] * 0.98, old * 0.85)
                    reason = "Sales receipts falling for 3 weeks while the line stays full; officer saw thin stock"
                    evidence.append("visit: stock below file")
                elif s["health"] < -0.02 and week >= 4 and old - max(s["drawn"], old * 0.95) >= old * 0.02:
                    asked = max(s["drawn"], old * 0.95)
                    reason = "Line no longer swings down; trim the unused part gently and watch"
                elif bid == "B03" and week == 6:
                    asked = old * 1.45
                    reason = "Harvest shipments booked; receipts growing and the line swings with trade"
                    evidence.append("closed files: exporters in season repay on shipment")
                elif bid == "B04" and week == 8:
                    asked = old * 1.10
                    reason = "Second exporter asks for more for the same harvest"
                elif s["health"] >= 0.02 and util > 0.8 and week % 2 == 0 and bid not in ("B03", "B04"):
                    asked = old * 1.10
                    reason = "Receipts growing and the line swings with trade; room for the next purchases"
                if reason is None:
                    continue
                with tracer.tool("read_statement", input={"borrower": bid, "week": week}) as t:
                    t.update(output={"evidence": evidence})

                checks, status, final = [], "applied", round(asked)
                # Move size: checked outside the model.
                if abs(final - old) > old * MAX_MOVE:
                    final = round(old * (1 + MAX_MOVE if final > old else 1 - MAX_MOVE))
                    checks.append({"name": "move_size", "ok": False,
                                   "detail": f"asked {round(asked)} is more than {MAX_MOVE:.0%} from {old:.0f}; cut to {final}"})
                    status = "corrected"
                else:
                    checks.append({"name": "move_size", "ok": True, "detail": "within 25%"})
                # Funds and group cap.
                used = sum(exposure(x["limit"], x["drawn"]) for k, x in state.items() if k != bid)
                new_exp = exposure(final, s["drawn"])
                if used + new_exp > FUNDS:
                    checks.append({"name": "funds", "ok": False, "detail": f"would use {used + new_exp:.0f} of {FUNDS}"})
                    status, final = "blocked", old
                else:
                    checks.append({"name": "funds", "ok": True, "detail": f"{used + new_exp:.0f} of {FUNDS}"})
                if s["group"] and status != "blocked":
                    gexp = sum(exposure(x["limit"], x["drawn"]) for k, x in state.items()
                               if x["group"] == s["group"] and k != bid) + new_exp
                    if gexp > GROUP_CAP:
                        checks.append({"name": "group_cap", "ok": False,
                                       "detail": f"group {s['group']} would be {gexp:.0f}, cap {GROUP_CAP}"})
                        status, final = "blocked", old
                    else:
                        checks.append({"name": "group_cap", "ok": True, "detail": f"group {gexp:.0f} of {GROUP_CAP}"})
                for c in checks:  # each code check becomes a guardrail observation
                    with tracer.guardrail(c["name"], input={"borrower": bid, "asked": round(asked), "old": old}) as g:
                        g.passed(c["detail"]) if c["ok"] else g.refused(c["detail"])
                if status != "blocked":
                    with tracer.tool("set_limit", input={"borrower": bid, "limit": final}) as t:
                        t.update(output={"status": status})
                rec.write("decision", run_id=RUN, week=week, borrower=bid, old_limit=old,
                          asked_limit=round(asked), final_limit=final, drawn=s["drawn"], status=status,
                          reason=reason, evidence=evidence, checks=checks,
                          **tracer.link())
                s["limit"] = float(final)

                if s["health"] < -0.02 and bid not in secured:
                    secured.add(bid)
                    rec.write("security", run_id=RUN, week=week, borrower=bid,
                              reason="Exposure large and signs starting; register stock and vehicles while still trading")

            if week in (2, 6, 10):
                for bid, s in state.items():
                    base = BASE_RATE.get(s["business"], 5)
                    pct = base + max(0.0, -s["health"]) * 600 + (week / 13) * max(0.0, -s["health"]) * 400
                    pct = min(90, max(2, round(pct)))
                    rec.write("outlook", run_id=RUN, week=week, borrower=bid, pct=pct)

    for bid, s in state.items():
        rec.write("outcome", run_id=RUN, borrower=bid, stopped=s["health"] <= -0.05 or bid == "B07")
    return rec.path


if __name__ == "__main__":
    print(f"wrote {build()}")
