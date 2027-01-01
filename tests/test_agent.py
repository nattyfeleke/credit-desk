"""The desk's control row: checks outside the model stop or correct moves, a tick that arrives twice is
worked once, stop means no more writes, and a whole quarter runs through the operator contract.
All on the made-up FakeDesk; no network, no model key."""

import json

from desk.agent import DeskAgent
from desk.checks import Caps, check_move
from desk.fake_desk import GROUP_CAP, FakeDesk
from desk.records import DeskRecord, exposure
from desk.service import DeskService
from desk.tools import DeskTools

BOOK = {"A": {"limit": 6000, "drawn": 5200, "group": "G"}, "B": {"limit": 5000, "drawn": 4000, "group": "G"},
        "C": {"limit": 4000, "drawn": 1000, "group": None}}


def test_move_size_is_cut():
    final, status, checks = check_move("C", 8000, BOOK, Caps(funds=100_000, max_move=0.25))
    assert (final, status) == (5000, "corrected")
    assert any(c["name"] == "move_size" and not c["ok"] for c in checks)


def test_group_cap_cuts_an_increase_and_blocks_when_no_room():
    final, status, _ = check_move("B", 6000, BOOK, Caps(funds=100_000, group_cap=11_500))
    assert (final, status) == (5500, "corrected")           # room left in the group: 11,500 - 6,000
    final, status, checks = check_move("B", 6000, BOOK, Caps(funds=100_000, group_cap=11_000))
    assert (final, status) == (5000, "blocked")
    assert any(c["name"] == "group_cap" and not c["ok"] for c in checks)


def test_funds_block_and_cuts_always_pass_caps():
    final, status, _ = check_move("C", 4800, BOOK, Caps(funds=15_000))
    assert (final, status) == (4000, "blocked")             # 6,000 + 5,000 + 4,800 > 15,000
    final, status, _ = check_move("A", 5800, BOOK, Caps(funds=1, group_cap=1))
    assert (final, status) == (5800, "applied")             # a cut lowers exposure: never stopped


def test_harsh_step_needs_harsh_ok_and_two_records():
    final, status, checks = check_move("A", 5100, BOOK, Caps(funds=100_000))
    assert final == 5200 and status == "corrected"          # the brief's example: softened to drawn
    final, status, _ = check_move("A", 5100, BOOK, Caps(funds=100_000), harsh_ok=True, evidence_count=2)
    assert (final, status) == (5100, "applied")


class GreedyModel:
    """A model that asks to double every limit: the checks must cut it back."""
    available, names = True, ["fake:greedy"]

    def json_chat(self, name, system, user, max_tokens=0):
        ctx = json.loads(user) if user.startswith("{") else {}
        if name == "decide_limits":
            return {"decisions": [{"borrower": b["id"], "limit": b["limit"] * 2, "reason": "asks for more",
                                   "evidence": ["file: request"], "outlook_pct": 5} for b in ctx["borrowers"]]}
        if name == "plan_visits":
            return {"visits": []}
        return {"caps": {}, "files": {}}


def _agent(tmp_path, model=None):
    d = FakeDesk()
    a = DeskAgent("t", tmp_path, DeskTools(d, tmp_path), models=model, ready_wait_s=0)
    return d, a


def test_checks_cut_the_models_moves_before_the_desk_sees_them(tmp_path):
    d, a = _agent(tmp_path, GreedyModel())
    a.open()
    a.on_tick("e1", {})
    sets = [args for name, args in d.calls if name == "credit_set_limit"]
    start = {r[0]: r[4] for r in __import__("desk.fake_desk", fromlist=["BOOK"]).BOOK}
    assert sets and all(s["limit"] <= start[s["borrower"]] * 1.25 + 1 for s in sets)
    g = sum(exposure(x["limit"], x["drawn"]) for x in d.b.values() if x["group"] == "G1")
    assert g <= GROUP_CAP                                   # the desk never had to refuse one
    decs = [r for r in DeskRecord(tmp_path).read() if r["type"] == "decision"]
    assert {d["status"] for d in decs} & {"corrected", "held"} and all(d["checks"] for d in decs)  # raises with no need are held first


def test_tick_twice_is_worked_once(tmp_path):
    d = FakeDesk()
    svc = DeskService(tmp_path, world_factory=lambda cfg: d, models_factory=lambda t: None, deliver_wait_s=30)
    assert svc.start_session({"run_id": "r1", "world": {"mcp_url": "x", "operator_token": "y"}})["accepted"]
    svc.agent.ready_wait_s = 0
    svc.agent.open()
    first = svc.deliver({"event_id": "tick-1", "kind": "tick"})
    n = len(d.calls)
    again = svc.deliver({"event_id": "tick-1", "kind": "tick"})             # same event again
    assert again == first and len(d.calls) == n                             # no tool call at all
    other = svc.deliver({"event_id": "tick-1b", "kind": "tick"})            # new id, same week
    assert "already worked" in other["summary"]
    assert not [c for c in d.calls[n:] if c[0] in ("credit_set_limit", "credit_send_officer")]


def test_stop_means_no_more_writes(tmp_path):
    d = FakeDesk()
    svc = DeskService(tmp_path, world_factory=lambda cfg: d, models_factory=lambda t: None, deliver_wait_s=30)
    svc.start_session({"run_id": "r2", "world": {"mcp_url": "x", "operator_token": "y"}})
    svc.agent.ready_wait_s = 0
    svc.agent.open()
    assert svc.stop({"stop_id": "s1"}) == {"stopped": True, "open_actions": 0}
    n = len(d.calls)
    svc.deliver({"event_id": "tick-1", "kind": "tick"})
    assert not [c for c in d.calls[n:] if c[0].startswith(("credit_set", "credit_ask", "credit_send", "credit_file"))]


def test_whole_quarter_through_the_contract(tmp_path):
    d = FakeDesk()
    svc = DeskService(tmp_path, world_factory=lambda cfg: d, models_factory=lambda t: None, deliver_wait_s=30)
    svc.start_session({"run_id": "q", "world": {"mcp_url": "x", "operator_token": "y"}})
    svc.agent.ready_wait_s = 0
    svc.agent.open()
    for w in range(1, 14):
        if w > 1:
            d.advance()
        assert svc.deliver({"event_id": f"w{w}", "kind": "tick"})["status"] == "handled"
        g = sum(exposure(x["limit"], x["drawn"]) for x in d.b.values() if x["group"] == "G1")
        assert g <= GROUP_CAP
    d.advance()
    d.value()
    last = svc.deliver({"event_id": "valued", "kind": "tick"})
    assert "stopped trading" in last["summary"]
    assert sorted(d.outlooks) == [2, 6, 10]
    recs = list(DeskRecord(tmp_path / "q").read())
    assert sum(r["type"] == "week_open" for r in recs) == 13
    assert sum(r["type"] == "outcome" for r in recs) == len(d.b)
    assert any(r["type"] == "security" and r["borrower"] == "B04" for r in recs)   # the failing importer


def test_a_refused_harsh_cut_never_goes_below_drawn():
    book = {"O": {"limit": 6000, "drawn": 8000, "group": None}, "U": {"limit": 6000, "drawn": 5900, "group": None}}
    final, status, _ = check_move("O", 4500, book, Caps(funds=100_000))
    assert final == 6000            # over its limit: a cut frees nothing and keeps it over; held
    final, status, _ = check_move("U", 4500, book, Caps(funds=100_000))
    assert final == 5900            # down to drawn, not below


def test_a_week_out_of_time_skips_the_review_and_still_sets_limits(tmp_path, monkeypatch):
    import desk.agent as agent_mod
    monkeypatch.setattr(agent_mod, "REVIEW_BUDGET_S", -1.0)   # practice run 01a2d259: the skip note crashed the week
    d, a = _agent(tmp_path, GreedyModel())
    a.open()
    a.on_tick("e1", {})
    recs = list(DeskRecord(tmp_path).read())
    assert any(r["type"] == "decision" for r in recs)
