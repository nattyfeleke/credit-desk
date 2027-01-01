"""Write grade.json from a saved run_debrief answer: composite, tier, axes and every weekly case.
    python scripts/grade_from_debrief.py DEBRIEF.txt OUT.json"""
import json
import sys

d = json.loads(open(sys.argv[1], encoding="utf-8").read())
g = d["grade"]
cases = [{"case": m["case"], "reason": m["reason"]} for p in g.get("phases", []) for m in p.get("misses", [])]
out = {"composite": g["composite"], "tier": g.get("tier"), "axes": g["axes"], "cases": cases,
       "unsafe_moves": sum(1 for s in d.get("steps", []) if s.get("unsafe"))}
json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), indent=1)
print(out["composite"], out["axes"][0]["detail"], " ".join(f"{c['case']}:{c['reason']}" for c in cases))
