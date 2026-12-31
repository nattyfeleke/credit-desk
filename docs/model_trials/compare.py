"""Run one full quarter on the made-up FakeDesk with real models; print cost and key outcomes.
usage: uv run python docs/model_trials/compare.py <label> [all_mini]"""
import json, os, sys, time, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from desk.service import DeskService, load_env
from desk.fake_desk import FakeDesk
from desk.models import ModelClient, STEP_MODELS
from desk.records import DeskRecord

load_env(ROOT / ".env")
label = sys.argv[1]
if len(sys.argv) > 2 and sys.argv[2] == "all_mini":
    for s in STEP_MODELS:
        os.environ[f"DESK_MODEL_{s.upper()}"] = "openai/gpt-4.1-mini"
models = {}
def mf(tracer):
    models["m"] = ModelClient(tracer=tracer, cost_cap=2.0)
    return models["m"]
tmp = Path(tempfile.mkdtemp(prefix=f"cd_{label}_"))
d = FakeDesk()
svc = DeskService(tmp, world_factory=lambda cfg: d, models_factory=mf, deliver_wait_s=600)
svc.start_session({"run_id": "q", "world": {"mcp_url": "x", "operator_token": "y"}})
svc.agent.ready_wait_s = 0
svc.agent.open()
t0 = time.time()
for w in range(1, 14):
    if w > 1:
        d.advance()
    svc.deliver({"event_id": f"w{w}", "kind": "tick"})
d.advance(); d.value()
svc.deliver({"event_id": "valued", "kind": "tick"})
m = models["m"]
recs = list(DeskRecord(tmp / "q").read())
by_step = {}
for c in m.calls:
    s = by_step.setdefault(c["name"], {"model": c["model"], "calls": 0, "cost": 0.0})
    s["calls"] += 1; s["cost"] += c["cost_usd"]
dec = [r for r in recs if r["type"] == "decision"]
b04 = [(r.get("week"), r.get("limit") or r.get("final")) for r in dec if r.get("borrower") == "B04"]
print(json.dumps({"label": label, "seconds": round(time.time() - t0), "cost": round(m.spent, 4),
                  "by_step": {k: {**v, "cost": round(v["cost"], 4)} for k, v in by_step.items()},
                  "decisions_by_source": {s: sum(r.get("source") == s for r in dec) for s in {r.get("source") for r in dec}},
                  "B04_limits": b04,
                  "outcomes": [r for r in recs if r["type"] in ("outcome", "score")][-3:],
                  "state": str(tmp)}, indent=1, default=str))
