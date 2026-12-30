import json

from dashboard import demo, server, state
from desk.records import DeskRecord, exposure, is_harsh


def test_exposure_and_harsh_follow_the_handbook():
    # The brief's Kebena Tiles example: limit 6,000, drawn 5,200.
    assert exposure(6000, 5200) == 6000
    assert exposure(5400, 5200) == 5400
    assert exposure(5100, 5200) == 5200
    assert not is_harsh(6000, 5400, 5200)   # above drawn
    assert is_harsh(6000, 5100, 5200)       # below drawn and >3% under the old limit
    assert not is_harsh(5200, 5150, 5160)   # below drawn but within 3%


def test_torn_line_is_skipped(tmp_path):
    rec = DeskRecord(tmp_path)
    rec.write("run_start", run_id="r1", label="x", funds=100, group_cap=50)
    with open(rec.path, "a", encoding="utf-8") as f:
        f.write('{"type": "week_open", "run_id": "r1", "we')   # crash mid-write
    assert [r["type"] for r in rec.read()] == ["run_start"]


def test_demo_view_shows_checks_groups_and_brier(tmp_path):
    demo.build(tmp_path)
    run = state.build(tmp_path)["run"]
    assert run["demo"] is True and run["week"] == 13
    assert run["used"] <= run["funds"]
    assert run["used"] == sum(b["exposure"] for b in run["borrowers"])
    assert run["counts"]["blocked"] == 1 and run["counts"]["corrected"] == 1
    blocked = next(d for d in run["decisions"] if d["status"] == "blocked")
    assert blocked["final_limit"] == blocked["old_limit"]
    assert any(c["name"] == "group_cap" and not c["ok"] for c in blocked["checks"])
    assert all(g["exposure"] <= g["cap"] for g in run["groups"])
    assert run["brier"]["mean"] is not None and 0 <= run["brier"]["mean"] <= 1


def test_server_routes(tmp_path):
    demo.build(tmp_path)
    code, body, ctype = server.respond("/api/state", {}, tmp_path)
    assert code == 200 and json.loads(body)["run"]["run_id"] == demo.RUN
    code, body, _ = server.respond("/", {}, tmp_path)
    assert code == 200 and b"Credit desk" in body
    assert server.respond("/nope", {}, tmp_path)[0] == 404


def test_empty_state_does_not_crash(tmp_path):
    assert state.build(tmp_path) == {"runs": [], "run": None}
