"""start_session finds the world's MCP door in every shape seen so far, never keeps secrets in the
shape file, and does not remember a refusal (so a retry with the door can open the run)."""

import json

from desk.fake_desk import FakeDesk
from desk.service import DeskService, shape, world_door

U, T = "https://world.example/mcp", "tok-123456789"


def test_world_door_shapes():
    assert world_door({"world": {"mcp_url": U, "operator_token": T}})[:2] == (U, T)          # operator 1.0.0
    assert world_door({"world": {"doors": [{"url": U, "token": T}]}})[:2] == (U, T)          # a doors list
    assert world_door({"doors": {"credit": {"mcp_url": U, "door_token": T}}})[:2] == (U, T)  # nested by name
    assert world_door({"mcp": {"url": U, "access_token": T}})[:2] == (U, T)
    seen = {"world": {"mcp_url": U, "app_token": T, "expires_at": "2027-01-01T00:00:00Z",       # credit desk practice
                      "inbound_url": "https://in.example/x", "inbound_secret": "s", "webhook_secret": "w"}}
    assert world_door(seen) == (U, T, "2027-01-01T00:00:00Z")
    assert world_door({"world": {"mcp_url": U, "door_x_token": T}})[:2] == (U, T)              # any *_token
    assert world_door({"world": {"mcp_url": U}}) == (None, None, None)                       # no token


def test_shape_keeps_names_not_values():
    out = json.dumps(shape({"world": {"mcp_url": U, "operator_token": T, "ttl": 60}}))
    assert T not in out and U not in out and "operator_token" in out and "str[13]" in out


def test_refusal_is_not_remembered(tmp_path):
    svc = DeskService(tmp_path, world_factory=lambda cfg: FakeDesk(), models_factory=lambda t: None)
    assert svc.start_session({"run_id": "r", "world": {}})["accepted"] is False
    assert (tmp_path / "r" / "start_shape.json").exists()
    assert svc.start_session({"run_id": "r", "world": {"doors": [{"url": U, "token": T}]}})["accepted"] is True


def test_real_desk_answer_shape():
    from desk.tools import normalize_desk, unwrap
    raw = {"status": "ok", "replayed": False, "tool": "credit_read_desk", "response": {
        "borrowers": [{"id": "B01", "name": "A", "sector": "Edible oil", "limit": 5359, "drawn": 4689,
                       "weeks_over_limit": 0, "suppliers_waiting": 0, "security": "none", "group": "",
                       "status": "trading"},
                      {"id": "B02", "name": "G", "sector": "Metal works", "limit": 5359, "drawn": 4306,
                       "security": "registered", "group": "Desta family", "status": "stopped trading"}],
        "events": [], "funds": 59269, "one_borrower_or_group_limit": 15790, "open": True,
        "unallocated": -1210, "week": 2}}
    d = normalize_desk(unwrap(raw))
    assert d["week"] == 2 and d["ready"] and d["funds"] == 59269 and d["group_cap"] == d["single_cap"] == 15790
    assert d["borrowers"]["B01"]["security"] is False and d["borrowers"]["B01"]["business"] == "Edible oil"
    assert d["borrowers"]["B02"]["security"] is True and d["borrowers"]["B02"]["stopped"] is True
    assert not d["borrowers"]["B01"]["stopped"]


def test_statement_pipe_rows():
    from desk.policy import statement_rows
    rows = statement_rows({"rows": ["-1|in|Merkato buyer|1200", "-1|out|Supplier X|900", "0|in|Merkato buyer|1100"]})
    assert [(r["week"], r["in"], r["out"]) for r in rows] == [(-1, 1200, 900), (0, 1100, 0)]
    assert statement_rows("w|x\n3|in|A|10\n3|out|B|4")[0]["in"] == 10


def test_week1_redo_runs_in_a_fresh_process_before_the_relay(tmp_path, monkeypatch):
    import json as _j
    import desk.service as S
    from desk.fake_desk import FakeDesk
    d = FakeDesk()
    monkeypatch.setattr(S, "REDO", tmp_path / "redo_week1.json")
    svc = S.DeskService(tmp_path, world_factory=lambda cfg: d, models_factory=lambda t: None)
    (tmp_path / "r1").mkdir()
    (tmp_path / "r1" / "session.json").write_text(_j.dumps({"run_id": "r1", "mcp_url": "x", "operator_token": "y"}))
    S.REDO.write_text(_j.dumps({"run_id": "r1", "event_id": "CD-W01"}))
    S.redo_week1(svc)
    assert not S.REDO.exists()
    assert svc.agent.state["weeks_done"] == [1]
