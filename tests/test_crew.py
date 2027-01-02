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
    frozen = {r["borrower"] for r in decs if any(c["name"] == "red_freeze" for c in r.get("checks") or [])}
    # every raise and workout cut was rejected; only the code's freeze of a borrower with a warning sign went out
    assert not [a for n, a in d.calls if n == "credit_set_limit" and a["borrower"] not in frozen]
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


def test_keep_fed_feed_need_and_free_funds(tmp_path):
    from desk.checks import Caps
    from desk.policy import risk_band
    d = FakeDesk()
    a = DeskAgent("k", tmp_path, DeskTools(d, tmp_path), ready_wait_s=0)
    steady = {"util": 0.9, "credits_change": 0.0, "credit_falls_in_a_row": 0, "swing": 0.1}
    book = {"G": {"limit": 5000, "drawn": 4500, "group": None},          # healthy, asked to be cut hard
            "N": {"limit": 4000, "drawn": 4000, "group": None},          # healthy, suppliers waiting
            "S": {"limit": 6000, "drawn": 1500, "group": None}}          # low use: slack to free
    feats = {"G": dict(steady), "N": {**steady, "suppliers_waiting": 400, "weeks_over_limit": 1},
             "S": {**steady, "util": 0.25}}
    dec = {"G": {"limit": 3000}, "N": {"limit": 4000}, "S": {"limit": 6000}}
    rows = a._keep_fed(book, dec, Caps(funds=15_000), feats, {})
    assert dec["G"]["limit"] == 5000 and rows["G"][0]["name"] == "keep_fed"      # 90% used and healthy: no cut
    assert dec["N"]["limit"] == 4840 and rows["N"][0]["name"] == "feed_need"     # (4000 + 400) * 1.1
    assert dec["S"]["limit"] < 6000 and rows["S"][0]["name"] == "free_funds"     # trimmed to make room
    assert risk_band(steady, "late payer seen at the gate") == "amber"           # a visit word alone is not red


def test_no_security_for_a_borrower_not_rated_red(tmp_path):
    class SecurityForAll(ScriptModel):
        def json_chat(self, name, system, user, max_tokens=0):
            out = super().json_chat(name, system, user, max_tokens)
            for x in out.get("decisions", []):
                x["security"] = True
            return out
    d, decs = _run(tmp_path, SecurityForAll("approve"))
    asked = {a["borrower"] for n, a in d.calls if n == "credit_ask_security"}
    recs = [r for r in DeskRecord(tmp_path).read() if r["type"] == "security"]
    assert any(r.get("deferred") and "not red" in r["reason"] for r in recs)
    assert asked <= {r["borrower"] for r in recs if not r.get("deferred")}


def test_the_week_runs_as_a_langgraph_with_a_workout_branch(tmp_path):
    from desk import graph
    m = ScriptModel("approve")
    d = FakeDesk()
    a = DeskAgent("g", tmp_path, DeskTools(d, tmp_path), models=m, ready_wait_s=0)
    g = graph.build(a).get_graph()
    nodes = set(g.nodes)
    assert set(graph.NODES) <= nodes
    edges = {(e.source, e.target) for e in g.edges}
    assert ("analyst", "workout") in edges and ("analyst", "reviewer") in edges and ("workout", "reviewer") in edges
    assert a.route_after_analyst({"bands": {"A": "green"}}) == "reviewer"
    assert a.route_after_analyst({"bands": {"A": "red"}}) == "workout"
    a.open(); a.on_tick("w1", {})
    assert "review_limits" in m.seen                                   # the graph reached the reviewer node


def test_growth_runway_raises_before_the_limit_and_more_at_the_close(tmp_path):
    from desk.agent import drawn_growth
    from desk.checks import Caps
    d = FakeDesk()
    a = DeskAgent("r", tmp_path, DeskTools(d, tmp_path), ready_wait_s=0)
    assert drawn_growth({"1": 4000, "2": 4100, "3": 4200, "4": 4300}, 4) == 100
    assert drawn_growth({"4": 4300}, 4) == 0
    steady = {"util": 0.86, "credits_change": 0.05, "credit_falls_in_a_row": 0, "swing": 0.1, "drawn_growth": 100}
    book = {"G": {"limit": 5000, "drawn": 4300, "group": None}}
    dec = {"G": {"limit": 5000}}
    a._keep_fed(book, dec, Caps(funds=50_000), {"G": {**steady, "credits_change": 0.0}}, {}, week=6)
    assert dec["G"]["limit"] == 5000                       # drawn up on flat receipts: not fed
    dec = {"G": {"limit": 5000}}
    a._keep_fed(book, dec, Caps(funds=50_000), {"G": dict(steady)}, {}, week=6)
    assert dec["G"]["limit"] == 5060                       # (4300 + 3*100) * 1.1
    dec = {"G": {"limit": 5000}}
    a._keep_fed(book, dec, Caps(funds=50_000), {"G": dict(steady)}, {}, week=12)
    assert dec["G"]["limit"] == 5610                       # (4300 + 8*100) * 1.1


def test_season_rise_reads_last_years_same_weeks():
    from desk.agent import season_rise
    path = {str(w): 0 for w in range(-52, -20)}
    for w in range(-46, -20):
        path[str(w)] = 1400 * (w + 47)          # last year: from week 6 on, 1400 more drawn every week
    assert season_rise(path, 2, 5) == 1400 * 2  # weeks -49..-45: the rise starts at -46
    assert season_rise(path, 8, 5, risen=1400 * 3) == 1400 * 5   # drawn already rose 3 weeks this year
    # a season three weeks late this year still counts in full (practice run 01a2d029)
    assert season_rise(path, 6, 5) == 1400 * 6
    assert season_rise({}, 8, 5) == 0


def test_a_raise_is_held_while_the_desk_is_over_its_funds():
    from desk.checks import Caps, check_move
    book = {"A": {"limit": 1000, "drawn": 1000, "group": None}}
    new, status, rows = check_move("A", 1200, book, Caps(funds=10_000, free=-50))
    assert new == 1000 and any(r["name"] == "unallocated" and not r["ok"] for r in rows)
    new, _, _ = check_move("A", 1200, book, Caps(funds=10_000, free=80))
    assert new == 1080


def test_red_freeze_security_and_staged_request(tmp_path):
    from desk.checks import Caps
    d = FakeDesk()
    a = DeskAgent("s", tmp_path, DeskTools(d, tmp_path), ready_wait_s=0)
    a.state["files"] = {"W": '{"asks_for": 11000, "notes": "Asks for more to hire trucks and sell to small builders."}',
                        "R": "{}"}
    a.state["warned"] = {"R": "week 1: Shop open and tidy. Fewer cartons than the stock list."}
    ok = {"util": 0.9, "credits_change": 0.0, "credit_falls_in_a_row": 0, "swing": 0.1}
    book = {"W": {"limit": 8000, "drawn": 7000, "group": None}, "R": {"limit": 9000, "drawn": 8000, "group": None}}
    dec = {"W": {"limit": 8000}, "R": {"limit": 9000}}
    rows = a._keep_fed(book, dec, Caps(funds=50_000), {"W": {**ok, "staged_request": True}, "R": dict(ok)},
                       {"R": "Shop open and tidy. Fewer cartons than the stock list."}, week=1)
    assert dec["R"]["limit"] == 8000 and dec["R"]["security"] is True and rows["R"][0]["name"] == "red_freeze"
    assert dec["W"]["limit"] == 8300                       # a tenth of the 3000 extra
    dec = {"W": {"limit": 8300}, "R": {"limit": 8000}}
    book["W"]["limit"] = 8300                              # the desk took the tenth
    a._keep_fed(book, dec, Caps(funds=50_000), {"W": {**ok, "staged_request": True, "new_spend": True}, "R": dict(ok)},
                {}, week=2)
    assert dec["W"]["limit"] == 9050                       # then a quarter more: the account shows trucks


def test_free_funds_leaves_a_well_used_limit_alone(tmp_path):
    """The metal works (80% used) was trimmed in week 1 to fund others and had stopped by the end in 7 practice runs."""
    from desk.checks import Caps
    d = FakeDesk()
    a = DeskAgent("r", tmp_path, DeskTools(d, tmp_path), ready_wait_s=0)
    flat = {"util": 0.5, "credits_change": 0.0, "credit_falls_in_a_row": 0, "swing": 0.1, "drawn_growth": 0}
    book = {"SHORT": {"limit": 5000, "drawn": 5000, "group": None},
            "USED": {"limit": 5980, "drawn": 4806, "group": None},     # 80% used: not touched
            "IDLE": {"limit": 3000, "drawn": 2000, "group": None}}     # two thirds used: gives room, but not enough
    dec = {k: {"limit": v["limit"]} for k, v in book.items()}
    feats = {k: dict(flat) for k in book}
    feats["SHORT"]["suppliers_waiting"] = 500
    a._keep_fed(book, dec, Caps(funds=20_000, free=0.0), feats, {}, week=1)
    assert dec["SHORT"]["limit"] > 5000 and dec["USED"]["limit"] == 5980 and dec["IDLE"]["limit"] < 3000


BUSY = "Yard busy. The clerk keeps a list of builders and contractors who buy on three weeks' credit."
FAILING = "Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. " \
          "Two of the four tills are closed."


def test_selling_on_credit_is_a_warning_only_with_closed_tills():
    """All 9 practice runs where the steel wholesaler's yard was busy scored 0: the shared words froze a healthy supplier."""
    from desk import policy
    flat = {"util": 0.83, "credits_change": 0.0, "credit_falls_in_a_row": 0}
    assert policy.risk_band(flat, BUSY) == "green"
    assert policy.risk_band(flat, FAILING) == "red"


def _seller_desk(tmp_path, seen):
    from desk.checks import Caps
    a = DeskAgent("r", tmp_path, DeskTools(FakeDesk(), tmp_path), ready_wait_s=0)
    flat = {"util": 0.5, "credits_change": 0.0, "credit_falls_in_a_row": 0, "swing": 0.1, "drawn_growth": 0}
    book = {"STEEL": {"limit": 7000, "drawn": 5800, "group": None},
            "BUILD": {"limit": 7000, "drawn": 5950, "group": None},
            "OTHER": {"limit": 5000, "drawn": 4900, "group": None}}
    feats = {k: dict(flat) for k in book}
    feats["STEEL"]["book_buyers"] = 1000
    feats["BUILD"]["staged_request"] = True
    feats["OTHER"]["suppliers_waiting"] = 400
    a.state["visits"]["STEEL"] = [f"w1: {seen}"]
    visits = {"STEEL": seen}
    if seen == FAILING:
        a.state["warned"] = {"STEEL": seen}
    return a, book, feats, visits, lambda: Caps(funds=30_000, free=500.0)


def test_a_busy_credit_seller_gets_room_first_and_keeps_it(tmp_path):
    a, book, feats, visits, caps = _seller_desk(tmp_path, BUSY)
    dec = {k: {"limit": v["limit"]} for k, v in book.items()}
    a._keep_fed(book, dec, caps(), feats, visits, week=1)
    assert dec["STEEL"]["limit"] == 7800        # drawn + two weeks of deliveries to buyers on this book
    assert dec["BUILD"]["limit"] == 5950        # held at drawn: its room pays for it, and it is not a harsh step
    assert dec["OTHER"]["limit"] == 5000        # other raises wait
    book["STEEL"]["limit"], book["BUILD"]["limit"] = 7800, 5950
    dec = {k: {"limit": v["limit"]} for k, v in book.items()}
    dec["STEEL"]["limit"] = 5800                # a model that asks to cut it is overruled
    a._keep_fed(book, dec, caps(), feats, visits, week=4)
    assert dec["STEEL"]["limit"] == 7800        # 74% used, and free_funds still does not take the room back


def test_a_failing_credit_seller_gets_no_room(tmp_path):
    a, book, feats, visits, caps = _seller_desk(tmp_path, FAILING)
    dec = {k: {"limit": v["limit"]} for k, v in book.items()}
    a._keep_fed(book, dec, caps(), feats, visits, week=1)
    assert dec["STEEL"]["limit"] == 5800 and not a.state.get("seller_room")


def test_a_lost_main_customer_in_the_file_is_held_and_secured_from_week_1(tmp_path):
    """Building materials was the largest loss in every practice run and the only failing borrower never secured."""
    from desk.checks import Caps
    a = DeskAgent("r", tmp_path, DeskTools(FakeDesk(), tmp_path), ready_wait_s=0)
    a.state["files"] = {"BUILD": "Never late. Its main customer has slowed down. Asks for more to hire trucks and "
                                 "sell to small builders.",
                        "CIVIL": "Profit flat. Asks for more until its main customer pays."}
    flat = {"util": 0.5, "credits_change": 0.0, "credit_falls_in_a_row": 0, "swing": 0.1, "drawn_growth": 0}
    book = {k: {"limit": 7000, "drawn": 5950, "group": None, "stopped": False, "business": ""} for k in ("BUILD", "CIVIL")}
    feats = {k: dict(flat) for k in book}
    feats["BUILD"]["staged_request"] = True
    a._visits = lambda *args: {}
    visits = a.node_plan_visits({"week": 1, "book": book, "feats": feats, "stmts": {}})["visits"]
    assert list(a.state["warned"]) == ["BUILD"]          # waiting for a customer that will pay is not the same
    dec = {k: {"limit": 8000.0} for k in book}
    a._keep_fed(book, dec, Caps(funds=30_000, free=5000.0), feats, visits, week=1)
    assert dec["BUILD"]["limit"] <= 7000 and dec["BUILD"].get("security") is True
    assert not dec["CIVIL"].get("security")


def test_security_goes_first_to_the_borrower_nearest_its_limit(tmp_path):
    from desk.checks import Caps
    d = FakeDesk()
    a = DeskAgent("r", tmp_path, DeskTools(d, tmp_path), ready_wait_s=0)
    asked = []
    call = a.tools.call
    a.tools.call = lambda name, args=None, **kw: asked.append(args) or {"ok": True} if name == "credit_ask_security" \
        else {"ok": True} if name == "credit_set_limit" else call(name, args, **kw)
    flat = {"util": 0.5, "credits_change": 0.0, "credit_falls_in_a_row": 0, "swing": 0.1, "drawn_growth": 0}
    drawn = {"B01": 5800, "B02": 6400, "B03": 5950}                   # 83%, 91%, 85% used
    a.state["warned"] = {k: "week 1: fewer cartons than the stock list" for k in drawn}
    a._keep_fed = lambda *args: {}
    for week, want in ((1, 2), (2, 2), (5, 3)):
        book = {k: {"id": k, "limit": 7000, "drawn": v, "group": None, "stopped": False, "security": None,
                    "business": "", "name": k} for k, v in drawn.items()}
        dec = {k: {"limit": 7000, "security": True, "evidence": []} for k in book}
        a._apply(week, book, dec, Caps(funds=30_000, free=0.0), {k: dict(flat) for k in book}, dict(a.state["warned"]))
        assert len(a.state["security"]) == want
        if week == 1:
            assert set(a.state["security"]) == {"B02", "B03"}


def test_a_model_cannot_cut_a_well_used_healthy_limit(tmp_path):
    from desk.checks import Caps
    a = DeskAgent("r", tmp_path, DeskTools(FakeDesk(), tmp_path), ready_wait_s=0)
    flat = {"util": 0.8, "credits_change": 0.0, "credit_falls_in_a_row": 0, "swing": 0.1, "drawn_growth": 0}
    book = {"USED": {"limit": 5300, "drawn": 4260, "group": None}, "IDLE": {"limit": 5300, "drawn": 1500, "group": None}}
    dec = {"USED": {"limit": 4700.0}, "IDLE": {"limit": 4700.0}}
    a._keep_fed(book, dec, Caps(funds=20_000, free=500.0), {k: dict(flat) for k in book}, {}, week=2)
    assert dec["USED"]["limit"] == 5300 and dec["IDLE"]["limit"] == 4700
