"""The crew: the reviewer can stop the analyst and never sees the analyst's argument, the workout team
takes over red borrowers, the portfolio order puts cuts first, and visits are not wasted.
All on the made-up FakeDesk with scripted models; no network, no key."""

import json

from desk import crew
from desk.agent import DeskAgent
from desk.fake_desk import FakeDesk
from desk.records import DeskRecord
from desk.tools import DeskTools

SECRET_ARGUMENT = "the owner is my cousin, trust me"


class ScriptModel:
    """Analyst asks +20% for everyone with a persuasive reason; the reviewer answers as scripted."""
    available, names = True, ["fake:script"]

    def __init__(self, verdict="reject", workout_limit=None):
        self.verdict, self.workout_limit, self.seen = verdict, workout_limit, {}

    def json_chat(self, name, system, user, max_tokens=0):
        self.seen.setdefault(name, []).append(user)
        ctx = json.loads(user) if user.startswith("{") else {}
        if name == "decide_limits":
            return {"decisions": [{"borrower": b["id"], "limit": round(b["limit"] * 1.2), "reason": SECRET_ARGUMENT,
                                   "evidence": ["file: request", "statement: fine"], "outlook_pct": 5}
                                  for b in ctx["borrowers"]]}
        if name == "workout":
            return {"decisions": [{"borrower": b["id"], "limit": self.workout_limit or b["drawn"],
                                   "reason": "workout trims to drawn", "evidence": ["statement: falling", "visit"],
                                   "outlook_pct": 40, "security": True} for b in ctx["borrowers"]]}
        if name == "review_limits":
            return {"reviews": [{"borrower": i["id"], "verdict": self.verdict, "limit": i["limit"],
                                 "why": "receipts flat at 0%, no growth to support a raise"} for i in ctx["items"]]}
        if name == "plan_visits":
            return {"visits": []}
        return {"caps": {}, "files": {}}


def _run(tmp_path, model, weeks=1):
    d = FakeDesk()
    a = DeskAgent("t", tmp_path, DeskTools(d, tmp_path), models=model, ready_wait_s=0)
    a.open()
    for w in range(1, weeks + 1):
        if w > 1:
            d.advance()
        a.on_tick(f"w{w}", {})
    return d, [r for r in DeskRecord(tmp_path).read() if r["type"] == "decision"]


def test_reviewer_rejects_and_no_raise_reaches_the_desk(tmp_path):
    d, decs = _run(tmp_path, ScriptModel("reject"))
    assert not [a for n, a in d.calls if n == "credit_set_limit"]   # every raise and every workout cut rejected
    assert decs and all(r["review"]["verdict"] == "reject" for r in decs)
    raised = [r for r in decs if r["proposed_by"] == "model"]
    assert raised and all(r["proposed_limit"] > r["old_limit"] and r["final_limit"] == round(r["old_limit"])
                          for r in raised)


def test_reviewer_never_sees_the_analysts_argument(tmp_path):
    m = ScriptModel("approve")
    _run(tmp_path, m)
    assert m.seen["review_limits"] and all(SECRET_ARGUMENT not in u for u in m.seen["review_limits"])
    assert '"proposal"' in m.seen["review_limits"][0]


def test_single_agent_mode_skips_the_crew(tmp_path, monkeypatch):
    monkeypatch.setenv("DESK_CREW", "0")
    m = ScriptModel("reject")
    d, decs = _run(tmp_path, m)
    assert "review_limits" not in m.seen and "workout" not in m.seen
    assert [a for n, a in d.calls if n == "credit_set_limit"]          # the analyst's raises went to the checks


def test_workout_takes_over_red_borrowers(tmp_path):
    m = ScriptModel("approve")
    d, decs = _run(tmp_path, m, weeks=6)
    worked = [r for r in decs if r["proposed_by"] == "workout"]
    assert "B04" in {r["borrower"] for r in worked}                     # the failing importer is red
    assert all(r["final_limit"] <= r["old_limit"] for r in worked)     # never a raise on red


def test_portfolio_order_cuts_first_then_safest_raises():
    book = {"A": {"limit": 100}, "B": {"limit": 100}, "C": {"limit": 100}, "D": {"limit": 100}}
    dec = {"A": {"limit": 120, "outlook_pct": 30}, "B": {"limit": 80}, "C": {"limit": 110, "outlook_pct": 5},
           "D": {"limit": 95}}
    assert crew.portfolio_order(book, dec) == ["B", "D", "C", "A"]


def test_visit_guard_moves_a_repeat_visit_to_the_least_known_borrower():
    visited = {"R": ["w4: thin stock", "w5: still thin"], "X": ["w5: fine"]}
    out = crew.visit_guard([("R", "again"), ("X", "check")], visited, 6, {"R": "red", "X": "green", "Y": "amber"},
                           ["R", "Y", "X"])
    assert [b for b, _ in out] == ["X", "Y"]


def test_a_cut_below_drawn_keeps_harsh_ok_only_with_two_signatures():
    prop = {"limit": 4000, "harsh_ok": True, "source": "workout"}
    out = crew.apply_review(5600, prop, {"verdict": "amend", "limit": 3000, "harsh_ok": False, "why": "deeper"}, 5600)
    assert (out["limit"], out["harsh_ok"]) == (3000, True)            # both asked below drawn
    hold = {"limit": 5600, "harsh_ok": False, "source": "workout"}
    out = crew.apply_review(5600, hold, {"verdict": "amend", "limit": 3000, "harsh_ok": False, "why": "x"}, 5600)
    assert out["harsh_ok"] is False                                   # one signature only: the checks soften it
