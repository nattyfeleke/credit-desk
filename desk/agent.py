"""The credit desk agent: one weekly tick in, the week's moves out.

Parts (each a step in the trace and a line in DESIGN.md):
  reader    reads the desk, each statement, the files and pages (code; files and pages digested once
            by the model, week 1)
  planner   picks at most two officer visits where the answer would change a decision (model; code
            fallback: the two highest-risk large exposures)
  decider   the crew (desk/crew.py): the analyst proposes for every borrower, the workout team takes
            over red borrowers, an independent risk reviewer approves, amends or rejects every change
            and every red borrower, and the portfolio manager (code) orders the writes. DESK_CREW=0
            runs the analyst alone. Every step falls back to plain code when no model answers
  checks    funds, NBE single/group limit, move size, harsh step (code, desk/checks.py) before every write
  recorder  every fact and move to desk.jsonl with its trace link (desk/records.py)

Memory carried week to week (state.json, not the whole history): the page and file digests, the caps,
a rolling note per borrower (last 4), visit findings, security held, outlooks filed, weeks done.
A week already worked is not worked again: a tick delivered twice is worked once.
"""

from __future__ import annotations

import json
import math
import re
import os
import threading
import time
from pathlib import Path
from typing import Any

from desk import crew, graph, policy
from desk.checks import Caps, check_move, group_exposure, total_exposure
from desk.models import ModelClient
from desk.records import DeskRecord, is_harsh
from desk.tools import DeskTools, Stopped, ToolError, normalize_desk, num, pick
from desk.tracing import Tracer

OUTLOOK_WEEKS = (2, 6, 10)


SEASON_AHEAD = 5  # weeks of last year's seasonal rise a limit is set ahead for
# free_funds takes room only from borrowers using less than this. At 0.85 it took a tenth of the metal works'
# limit in weeks 1-2 (80% used) and the metal works later needed all of it: of the 19 runs P05-P23 it stopped in
# 7 of the 13 where it was cut by more than 2% before week 13, and in none of the 6 where it was not
SLACK_USE = 0.75
SELLER_WEEKS = 2       # weeks of deliveries to buyers on this book that a healthy credit seller gets room to carry
SELLER_LAST_WEEK = 3   # its room is made in weeks 1-3: later the desk is over its funds and can raise no one
RUNWAY, RUNWAY_END = 3, 8  # weeks of drawn growth a limit must cover; from week 12 the book runs on unattended


def plan_visits(week: int, book: dict, bands: dict, visited: dict, warned: dict, files: dict) -> list[tuple[str, str]]:
    """The officer's two visits, planned in code (practice run 01a2ce99: the model sent the officer to one
    borrower 9 times and never to three others, and a warning sign it would have seen came in week 10).
    Every borrower is seen once first, the largest exposures first; after that the one
    seen longest ago, weak records first. A borrower already showing a warning sign is not visited again
    (the sign stays on its file), and no one is visited two weeks running while others wait."""
    def last(k: str) -> int | None:
        ws = [int(v.split(":")[0][1:]) for v in visited.get(k, []) if v.startswith("w") and v.split(":")[0][1:].isdigit()]
        return max(ws) if ws else None

    def asks(k: str) -> bool:
        m = re.search(r"asks_for\W+(\d+)", str(files.get(k, "")))
        return bool(m and int(m.group(1)) > 0)

    def score(k: str) -> tuple:
        l = last(k)
        unseen = l is None
        return (k not in warned, unseen, max(book[k]["drawn"], book[k].get("limit", 0)) if unseen else 0,
                0 if unseen else week - l, {"red": 2, "amber": 1, "green": 0}[bands.get(k, "green")], book[k]["drawn"])
    live = [k for k in book if not book[k].get("stopped")]
    order = sorted(live, key=score, reverse=True)
    fresh = [k for k in order if last(k) != week - 1] or order
    out = []
    for k in fresh[:2]:
        l = last(k)
        why = ("first visit" + (": it asks for more" if asks(k) else "")) if l is None else \
            f"not seen since week {l}; records rated {bands.get(k, 'green')}"
        out.append((k, why))
    return out


def runway_of(f: dict) -> float:
    """Drawn growth that counts as a need: only while receipts grow too."""
    return (num(f.get("drawn_growth"), 0) or 0) if (num(f.get("credits_change"), 0) or 0) > 0.02 else 0.0


def season_rise(path: dict, week: int, horizon: int, risen: float = 0.0, slack: int = 3) -> float:
    """How much more drawn last year's season asks for over the next `horizon` weeks: last year's peak (from
    `slack` weeks back, a season can come late) less last year's low point in the weeks leading in, less what
    drawn has already risen this year (`risen`). 0 when last year was not read.
    Practice run 01a2d029: measured from last year's same week, a season three weeks late read as small, and
    the school-supplies borrower was trimmed just before its rise."""
    y = week - 52
    if str(y) not in path:
        return 0.0
    lead = [path[str(k)] for k in range(y - 2 * slack, y + 1) if str(k) in path]
    ahead = [path[str(k)] for k in range(y - slack, y + horizon + 1) if str(k) in path]
    return max(0.0, max(ahead) - min(lead) - max(0.0, risen))


def drawn_growth(hist: dict, week: int, span: int = 4) -> float:
    """Average weekly rise of drawn over the last `span` weeks seen (0 with fewer than two weeks)."""
    pts = sorted((int(w), v) for w, v in hist.items() if v is not None and week - span <= int(w) <= week)
    if len(pts) < 2 or pts[-1][0] == pts[0][0]:
        return 0.0
    return (pts[-1][1] - pts[0][1]) / (pts[-1][0] - pts[0][0])


class DeskAgent:
    def __init__(self, run_id: str, state_dir: Path, tools: DeskTools, models: ModelClient | None = None,
                 tracer: Tracer | None = None, ready_wait_s: float = 90.0):
        self.run_id = run_id
        self.dir = Path(state_dir)
        self.dir.mkdir(parents=True, exist_ok=True)
        self.tools = tools
        self.tracer = tracer or Tracer(run_id, enabled=False)
        self.models = models or ModelClient(providers=[])
        self.rec = DeskRecord(self.dir)
        self.lessons = policy.load_lessons()
        self.knobs = self.lessons["knobs"]
        self.lock = threading.RLock()
        self.ready_wait_s = ready_wait_s
        self.state = self._load()
        self._graph = None

    # ------------------------------------------------------------------ memory
    def _load(self) -> dict:
        p = self.dir / "state.json"
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8"))
        return {"run_id": self.run_id, "opened": False, "digest": None, "files": {}, "caps": {},
                "notes": {}, "visits": {}, "security": [], "outlooks": {}, "weeks_done": [], "outcomes": None,
                "desk_note": "", "lessons_version": self.lessons["version"]}

    def _save(self) -> None:
        p = self.dir / "state.json"
        tmp = p.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.state, indent=1, default=str), encoding="utf-8")
        os.replace(tmp, p)

    def _remember(self, bid: str, week: int, text: str) -> None:
        notes = self.state["notes"].setdefault(bid, [])
        notes.append(f"w{week}: {text[:160]}")
        self.state["notes"][bid] = notes[-4:]

    # ------------------------------------------------------------------ tool helpers
    def _arg(self, tool: str, *names: str) -> str:
        props = self.tools.props(tool)
        return next((n for n in names if n in props), names[0])

    def _read_desk(self, wait: bool = True) -> dict:
        deadline = time.monotonic() + (self.ready_wait_s if wait else 0)
        while True:
            try:
                desk = normalize_desk(self.tools.call("credit_read_desk", {}))
                if desk["ready"] or not wait or time.monotonic() > deadline:
                    return desk
            except ToolError:
                if not wait or time.monotonic() > deadline:
                    raise
            time.sleep(3)  # the books are ready a few virtual minutes after open

    def open(self) -> None:
        with self.lock:
            if self.state["opened"]:
                return
            try:
                self.tools.call("credit_open_desk", {}, key=self.tools.key(self.run_id, "open"))
            except ToolError as exc:
                if "already" not in str(exc).lower():
                    raise
            self.state["opened"] = True
            self._save()

    # ------------------------------------------------------------------ the tick
    def on_tick(self, event_id: str, payload: dict | None = None) -> str:
        with self.lock:
            if not self.state["opened"]:
                self.open()
            desk = self._read_desk()
            week = desk["week"] or (max(self.state["weeks_done"] or [0]) + 1)
            final = desk["closed"] or week > 13 or \
                str(pick(payload or {}, "phase", "kind", "stage", default="")).lower() in ("final", "valued", "closed")
            if final:
                return self._outcomes(desk)
            if week in self.state["weeks_done"]:
                return f"week {week} was already worked; nothing done twice"
            with self.tracer.tick(week, input={"event_id": event_id}):
                summary = self._week(week, desk)
            self.state["weeks_done"].append(week)
            self._save()
            self.tracer.flush()
            return summary

    def _week(self, week: int, desk: dict) -> str:
        """One week = one run of the LangGraph flow (desk/graph.py)."""
        if self._graph is None:
            self._graph = graph.build(self)
        out = self._graph.invoke({"week": week, "desk": desk})
        return out["summary"]

    # ------------------------------------------------------------------ graph nodes
    def node_open_week(self, s: dict) -> dict:
        week, desk = s["week"], s["desk"]
        book = {k: dict(v) for k, v in desk["borrowers"].items()}
        caps = self._caps(desk)
        self.rec.write("week_open", run_id=self.run_id, week=week, funds=caps.funds,
                       borrowers=[{**{k: b[k] for k in ("id", "name", "business", "group", "limit", "drawn")},
                                   **{k: (b.get("raw") or {}).get(k) for k in ("status", "weeks_over_limit",
                                                                              "suppliers_waiting", "security")}}
                                  for b in book.values()], unallocated=desk.get("unallocated"), **self.tracer.link())
        if self.state["digest"] is None:
            self._digest(book)
            caps = self._caps(desk)
        return {"book": book, "caps": caps}

    def node_read_statements(self, s: dict) -> dict:
        week, book = s["week"], s["book"]
        feats, stmts = {}, {}
        for bid, b in book.items():
            self.state.setdefault("drawn_hist", {}).setdefault(bid, {})[str(week)] = b["drawn"]
            raw_b = b.get("raw") or {}
            rows = self._statement(bid, week)
            dh = self.state["drawn_hist"][bid]
            for r in rows:
                if r.get("drawn") is None and str(int(r["week"])) in dh:
                    r["drawn"] = dh[str(int(r["week"]))]
            stmts[bid] = policy.compact(rows) if rows else "[]"
            feats[bid] = policy.features(rows, b["limit"], b["drawn"])
            feats[bid]["drawn_growth"] = drawn_growth(dh, week)
            fnote = str(self.state["files"].get(bid, ""))
            past = " ".join(self.state["visits"].get(bid, []))
            if re.search(r"sell to small|small builders|small shops", fnote, re.I):
                feats[bid]["staged_request"] = True
                feats[bid]["protect"] = "asks for money to reach new buyers: a tenth first, then steps (closed file 2)"
            if re.search(r"buyer'?s advance", past, re.I) and not re.search(r"no advance", past, re.I):
                feats[bid]["protect"] = "signed contract and the buyer's advance seen in the bank: fund its lots"
            if re.search(r"approved certificates", past, re.I) and not policy.WARN_SIGNS.search(past):
                feats[bid]["protect"] = ("the bureau has approved its certificates: carry it until the bureau pays "
                                         "(closed file 6: frozen at drawn, it stopped two weeks before the money came)")
            if policy.CREDIT_SELLER.search(past) and not policy.WARN_SIGNS.search(past):
                feats[bid]["protect"] = "sells on credit and its own shop is busy: short only while its buyers pay late"
            names = {str(x.get("name")) for k, x in book.items() if k != bid}
            feats[bid]["book_buyers"] = policy.receipts_from(rows, names)
            feats[bid]["new_spend"] = any(re.search(r"truck|van|driver|transport|vehicle|deliver", w, re.I)
                                          for r in rows[-3:] for w in (r.get("who") or []))
            if not b.get("stopped"):
                sea = self._season(bid)
                dh = self.state.get("drawn_hist", {}).get(bid, {})
                recent = [v for w, v in dh.items() if v is not None and week - 6 <= int(w) <= week]
                risen = b["drawn"] - min(recent) if recent else 0.0
                feats[bid]["season_rise"] = season_rise(sea["path"], week, RUNWAY_END if week >= 12 else SEASON_AHEAD,
                                                        risen)
                feats[bid]["season_peak"] = season_rise(sea["path"], week, max(1, 26 - week), risen)
                if any(x in str(b.get("business") or b.get("sector") or raw_b.get("sector") or "").lower()
                       for x in ("coffee", "crude", "oil")):
                    feats[bid]["lot"] = sea["lot"]
            for k in ("weeks_over_limit", "suppliers_waiting"):
                if num(raw_b.get(k)) is not None:
                    feats[bid][k] = num(raw_b.get(k))
        return {"feats": feats, "stmts": stmts}

    def node_plan_visits(self, s: dict) -> dict:
        visits = self._visits(s["week"], s["book"], s["feats"], s["stmts"])
        warned = self.state.setdefault("warned", {})
        for bid, finding in visits.items():
            if policy.WARN_SIGNS.search(str(finding)) and bid not in warned:
                warned[bid] = f"week {s['week']}: {finding}"
        for bid in s["book"]:
            # a borrower whose main customer slowed down shows it in its file before any visit. It stopped in all 19
            # practice runs, whatever it was given, and was the largest loss: about 14% of the book with room and no
            # security, about 10.5% in the two runs that held it at drawn and registered its stock in weeks 1-2
            note = re.search(r"main customer has slowed[^.\"]*", str(self.state["files"].get(bid, "")), re.I)
            if note and bid not in warned:
                warned[bid] = f"its file: {note.group(0)}"
        for bid, earlier in warned.items():  # a warning sign seen once stays on the file
            if bid in s["book"] and bid not in visits:
                visits[bid] = f"(earlier visit, {earlier})"
        return {"visits": visits}

    def node_analyst(self, s: dict) -> dict:
        decisions = self._decide(s["week"], s["book"], s["feats"], s["stmts"], s["visits"], s["caps"])
        live = [k for k in s["book"] if not s["book"][k].get("stopped")]
        bands = {k: policy.risk_band(s["feats"][k], s["visits"].get(k)) for k in live}
        return {"decisions": decisions, "bands": bands}

    def route_after_analyst(self, s: dict) -> str:
        if not crew.enabled():
            return "apply_checks"
        return "workout" if any(b == "red" for b in s["bands"].values()) else "reviewer"

    def _common(self, week: int, book: dict) -> dict:
        dg = self.state.get("digest") or {}
        return {"week": week, "weeks_left": max(0, 13 - week), "caps": self.state["caps"],
                "groups": group_exposure(book), "base_rates": dg.get("base_rates", {}),
                "closed_files_lessons": dg.get("closed_files_lessons", "")[:400]}

    def node_workout(self, s: dict) -> dict:
        """Workout takes over the borrowers the code rates red."""
        book, feats, stmts, visits, decisions = s["book"], s["feats"], s["stmts"], s["visits"], s["decisions"]
        red = [self._bctx(k, book[k], feats, stmts, visits) for k, band in s["bands"].items() if band == "red"]
        decisions.update(crew.workout(self.models, self._common(s["week"], book), red))
        return {"decisions": decisions}

    def node_reviewer(self, s: dict) -> dict:
        """The independent reviewer checks every change and every red borrower (numbers, not reasons)."""
        book, feats, stmts, visits, decisions = s["book"], s["feats"], s["stmts"], s["visits"], s["decisions"]
        items = []
        for k, band in s["bands"].items():
            d, old = decisions[k], book[k]["limit"]
            if crew.needs_review(old, d, band):
                items.append({**self._bctx(k, book[k], feats, stmts, visits), "proposal": {
                    "limit": d["limit"], "change_pct": round((d["limit"] - old) / old * 100, 1) if old else None,
                    "harsh_ok": bool(d.get("harsh_ok")), "security": bool(d.get("security")),
                    "outlook_pct": d.get("outlook_pct"), "evidence": d.get("evidence") or []}})
            else:
                d["review_skipped"] = True
        reviews = crew.review(self.models, self._common(s["week"], book), items)
        for k in s["bands"]:
            decisions[k] = crew.apply_review(book[k]["limit"], decisions[k], reviews.get(k), book[k]["drawn"])
        return {"decisions": decisions}

    def node_apply_checks(self, s: dict) -> dict:
        return {"moved": self._apply(s["week"], s["book"], s["decisions"], s["caps"], s["feats"], s["visits"])}

    def node_outlooks(self, s: dict) -> dict:
        week, book, moved, caps = s["week"], s["book"], s["moved"], s["caps"]
        filed = self._outlooks(week, book, s["decisions"])
        self.state["desk_note"] = s["decisions"].get("_desk_note", self.state["desk_note"])
        summary = (f"week {week}: {moved['changed']} limits changed ({moved['corrected']} corrected, "
                   f"{moved['blocked']} blocked by checks), {len(s['visits'])} visits, {moved['security']} security, "
                   f"{'outlooks filed' if filed else 'no outlook due'}; exposure {total_exposure(book):.0f} of {caps.funds:.0f}")
        return {"filed": filed, "summary": summary}

    # ------------------------------------------------------------------ reader
    def _digest(self, book: dict) -> None:
        pages = {}
        for name in ("handbook", "closed-files", "market"):
            try:
                pages[name] = self.tools.call("credit_read_page",
                                              {self._arg("credit_read_page", "page", "name", "slug", "id"): name})
            except ToolError as exc:
                pages[name] = {"error": str(exc)[:200]}
        (self.dir / "pages.json").write_text(json.dumps(pages, indent=1, default=str), encoding="utf-8")
        files = {}
        for bid in book:
            try:
                files[bid] = self.tools.call("credit_read_file",
                                             {self._arg("credit_read_file", "borrower", "borrower_id", "id"): bid})
            except ToolError as exc:
                files[bid] = {"error": str(exc)[:200]}
        (self.dir / "files.json").write_text(json.dumps(files, indent=1, default=str), encoding="utf-8")
        digest: dict[str, Any] = {"handbook_rules": "", "caps": {}, "closed_files_lessons": "", "base_rates": {},
                                  "market": ""}
        if self.models.available:
            try:
                text = "\n\n".join(f"=== {k} ===\n{_text(v)[:9000]}" for k, v in pages.items())
                digest.update(self.models.json_chat("digest_pages", policy.SYSTEM_DIGEST, text, max_tokens=1600))
            except Exception as exc:
                digest["error"] = str(exc)[:200]
        # the borrower files are kept word for word (about 300 characters each): a model summary dropped what
        # the code rules read, such as "hire trucks and sell to small builders" (practice run 01a2cecd)
        self.state["files"] = {k: _text(v)[:700] for k, v in files.items()}
        backstop = policy.parse_caps(_text(pages.get("handbook")))
        digest["caps"] = {**backstop, **{k: v for k, v in (digest.get("caps") or {}).items() if v is not None}}
        digest["caps_from_text"] = backstop
        if not digest.get("handbook_rules"):
            digest["handbook_rules"] = _text(pages.get("handbook"))[:900]
        self.state["digest"] = digest
        self._save()

    def _keep_fed(self, book: dict, decisions: dict, caps: Caps, feats: dict, visits: dict,
                  week: int = 0) -> dict[str, list]:
        """Code rules from the handbook, applied to the crew's limits before the checks:
          keep_fed   a borrower not rated red is never cut below what it needs (drawn plus suppliers waiting,
                     plus 10%): a limit under its need sends it over the limit, and 5 weeks over stops it trading
          feed_need  a borrower not rated red with suppliers waiting or weeks over its limit is raised to cover
                     the need (the checks still hold funds, the central bank limit and the move size)
          runway     need also covers the drawn growth of the next weeks (3 weeks; 8 from week 12, because the
                     book is valued 13 weeks after the quarter with no more moves, and a borrower survives up
                     to 5 weeks over its limit): a growing borrower is raised before it hits the limit
          free_funds when the raises need more than the free funds, the unused room of low-use borrowers not
                     rated red is trimmed (never below need), so the money goes where it is needed
        Returns the check rows per borrower, for the decision record."""
        rows: dict[str, list] = {}
        need, keep, bands = {}, {}, {}
        for bid, b in book.items():
            if b.get("stopped") or bid not in decisions:
                continue
            f = feats.get(bid, {})
            bands[bid] = policy.risk_band(f, visits.get(bid))
            waiting = num(f.get("suppliers_waiting"), 0) or 0
            # drawn growth is only a need when sales grow with it: drawn rising on flat or falling receipts is
            # money leaving or buyers not paying (practice run 01a2ce99: two failing wholesalers were fed)
            growth = (num(f.get("drawn_growth"), 0) or 0) if (num(f.get("credits_change"), 0) or 0) > 0.02 else 0.0
            runway = max((RUNWAY_END if week >= 12 else RUNWAY) * max(0.0, growth),
                         num(f.get("season_rise"), 0) or 0)
            lot = num(f.get("lot"), 0) or 0
            need[bid] = math.ceil((b["drawn"] + waiting + runway + lot) * 1.10)
            # never cut under last year's peak before the valuation: room cut now is not there when it is needed,
            # because a desk over its funds can't raise anyone
            keep[bid] = max(need[bid], math.ceil((b["drawn"] + waiting + (num(f.get("season_peak"), 0) or 0) + lot) * 1.05))
            if b["limit"] > 0 and b["drawn"] / b["limit"] >= SLACK_USE:
                keep[bid] = max(keep[bid], math.ceil(b["limit"]))  # well used and not failing: no cut, whoever asks
        warned = self.state.get("warned", {})
        for bid, band in bands.items():
            d, old = decisions[bid], book[bid]["limit"]
            f = feats.get(bid, {})
            if band == "red" and bid not in warned:
                # red on the statement alone: hold. No raise, and no cut below its need either (practice run
                # 01a2cecd: two borrowers frozen on receipt noise went over their limits and stopped)
                if d["limit"] < old and d["limit"] < keep[bid]:
                    new = min(old, keep[bid])
                    rows.setdefault(bid, []).append({"name": "hold_red_records", "ok": False, "detail":
                        f"rated red on its statement only, with no warning sign seen: held, not cut under its need "
                        f"{keep[bid]}; asked {d['limit']:.0f} -> {new:.0f}"})
                    d["limit"] = new
                d["security"] = False
                continue
            if band == "red":
                drawn = book[bid]["drawn"]
                if d["limit"] > drawn and old > drawn:   # no new money: unused room back to the desk, not harsh
                    new = max(math.ceil(drawn), 0)
                    if new < d["limit"]:
                        rows.setdefault(bid, []).append({"name": "red_freeze", "ok": False, "detail":
                            f"rated red ({(warned.get(bid) or 'the records')[:90]}): no new money, limit "
                            f"{d['limit']:.0f} -> drawn {new}; the room goes back to the desk"})
                        d["limit"] = float(new)
                if bid in warned and not book[bid].get("security") and bid not in self.state.get("security", {}):
                    d["security"] = True
                    d["security_reason"] = d.get("security_reason") or f"warning sign: {warned[bid][:150]}"
                continue
            if f.get("staged_request"):
                self._stage(bid, book[bid], d, f, rows)
            if d["limit"] < old and d["limit"] < keep[bid]:
                new = min(old, keep[bid])
                rows.setdefault(bid, []).append({"name": "keep_fed", "ok": False, "detail":
                    f"asked {d['limit']:.0f} is under what it will need {keep[bid]} (drawn {book[bid]['drawn']:.0f} + "
                    f"suppliers waiting + last year's peak before the valuation + lot) and it is rated {band}; "
                    f"cut only the unused room, to {new:.0f}"})
                d["limit"] = new
            f = feats.get(bid, {})
            short = ((num(f.get("suppliers_waiting"), 0) or 0) > 0 or (num(f.get("weeks_over_limit"), 0) or 0) > 0
                     or runway_of(f) > 0 or (num(f.get("season_rise"), 0) or 0) > 0
                     or (num(f.get("lot"), 0) or 0) > 0)
            if short and d["limit"] < need[bid]:
                rows.setdefault(bid, []).append({"name": "feed_need", "ok": False, "detail":
                    f"suppliers waiting {f.get('suppliers_waiting')} / weeks over limit {f.get('weeks_over_limit')} / "
                    f"drawn growing {num(f.get('drawn_growth'), 0) or 0:.0f} a week / last year's rise over the "
                    f"same weeks {num(f.get('season_rise'), 0) or 0:.0f} / purchase lot {num(f.get('lot'), 0) or 0:.0f}, "
                    f"rated {band}: raised from {d['limit']:.0f} toward its need {need[bid]} "
                    f"(drawn + waiting + the larger of growth runway and seasonal rise + lot, +10%)"})
                d["limit"] = float(need[bid])
                d["urgency"] = (num(f.get("weeks_over_limit"), 0) or 0) * 10_000 + (num(f.get("suppliers_waiting"), 0) or 0)
        free = caps.free if caps.free is not None else caps.funds - total_exposure(book)
        self._seller_room(book, decisions, feats, bands, free, week, rows)
        want = sum(max(0.0, decisions[k]["limit"] - book[k]["limit"]) for k in bands)
        if want > free:
            # tutor, 2027-01-01: a desk that leaves limits as they are is wrong every week. Over its funds, the
            # unused room moves to the borrowers that need it: low-use borrowers, and records-only red ones
            # (held at what they will need, never below drawn, so not a harsh step)
            slack = sorted((k for k, band in bands.items() if (band != "red" or k not in warned)
                            and k not in self.state.get("seller_room", {})   # its room is for later: not idle
                            and book[k]["limit"] > 0 and book[k]["drawn"] / book[k]["limit"] < SLACK_USE
                            and decisions[k]["limit"] <= book[k]["limit"]),
                           key=lambda k: (bands[k] != "red", book[k]["drawn"] / book[k]["limit"]))
            for k in slack:
                if want <= free:
                    break
                floor = max(keep[k], math.ceil(book[k]["drawn"] * 1.10))
                if decisions[k]["limit"] > floor:
                    gain = decisions[k]["limit"] - floor
                    rows.setdefault(k, []).append({"name": "free_funds", "ok": False, "detail":
                        f"raises need {want:.0f} but only {free:.0f} is free: unused room trimmed "
                        f"{decisions[k]['limit']:.0f} -> {floor} (uses {book[k]['drawn'] / book[k]['limit']:.0%})"})
                    decisions[k]["limit"] = float(floor)
                    free += gain
        return rows

    def _seller_room(self, book: dict, decisions: dict, feats: dict, bands: dict, free: float, week: int,
                     rows: dict) -> None:
        """A healthy supplier that sells on credit to other borrowers here (closed file 4) is never late, until its
        buyers pay late or stop. It asks for nothing, so its room has to be made before it is short: in weeks 1-3 it
        comes before every other raise. The money is room nobody uses well: a borrower that lost its main customer
        is held at what it has drawn (it stopped in all 19 practice runs, whatever it was given), and a coffee limit too
        small for a whole lot goes down to what the house will draw without one."""
        plan = self.state.setdefault("seller_room", {})
        warned = self.state.get("warned", {})
        for bid in bands:
            seen = " ".join(self.state["visits"].get(bid, []))
            if bid in warned or not policy.CREDIT_SELLER.search(seen):
                plan.pop(bid, None)
            elif bid not in plan and week <= SELLER_LAST_WEEK:
                plan[bid] = math.ceil(book[bid]["drawn"] + SELLER_WEEKS * (num(feats[bid].get("book_buyers"), 0) or 0))
        for bid, target in plan.items():
            d, old = decisions[bid], book[bid]["limit"]
            if d["limit"] < old and d["limit"] < target:
                d["limit"] = min(old, float(target))
            for k in bands:   # what was taken for the seller is not handed back to the one that gave it
                if k in self.state.get("seller_donors", []) and decisions[k]["limit"] > book[k]["limit"]:
                    decisions[k]["limit"] = float(book[k]["limit"])
            if old >= target or week > SELLER_LAST_WEEK:
                continue
            others = [k for k in bands if k != bid]
            for k in others:
                if decisions[k]["limit"] > book[k]["limit"]:
                    decisions[k]["limit"] = float(book[k]["limit"])
            have = free + sum(max(book[k]["limit"], book[k]["drawn"]) - max(decisions[k]["limit"], book[k]["drawn"])
                              for k in others)
            donors = [(k, math.ceil(book[k]["drawn"])) for k in others if feats[k].get("staged_request")]
            donors += [(k, math.ceil(book[k]["drawn"] * 1.35)) for k in others
                       if (num(feats[k].get("lot"), 0) or 0) > 0 and not feats[k].get("staged_request")
                       and book[k]["drawn"] / max(book[k]["limit"], 1) < SLACK_USE]
            for k, floor in donors:
                if have >= target - old:
                    break
                if floor < decisions[k]["limit"]:
                    have += decisions[k]["limit"] - max(floor, book[k]["drawn"])
                    rows.setdefault(k, []).append({"name": "seller_room", "ok": False, "detail":
                        f"room moved to {bid}, a healthy supplier whose buyers pay late: {decisions[k]['limit']:.0f} -> {floor}"})
                    decisions[k]["limit"] = float(floor)
                    self.state.setdefault("seller_donors", []).append(k)
            rows.setdefault(bid, []).append({"name": "seller_room", "ok": False, "detail":
                f"busy shop that sells on credit to borrowers here: room for {SELLER_WEEKS} weeks of their deliveries, "
                f"{old:.0f} toward {target}, before the desk runs out of funds ({have:.0f} to move)"})
            d["limit"], d["urgency"] = float(target), 1_000_000

    def _stage(self, bid: str, b: dict, d: dict, f: dict, rows: dict) -> None:
        """Closed file 2: a borrower that lost its main customer and asks for money to sell to smaller buyers
        got a tenth of what it asked, then the rest in steps once its account showed the vans and drivers.
        All at once (file 3) ended in a stop. A tenth first; then a quarter of the extra a week while the
        account shows the new spending or the borrower is short."""
        m = re.search(r"asks_for\W+(\d+)", str(self.state["files"].get(bid, "")))
        st = self.state.setdefault("stage", {}).setdefault(bid, {"base": b["limit"], "given": 0.0})
        asks = float(m.group(1)) if m else st["base"] * 1.5
        extra = max(0.0, asks - st["base"])
        if not extra:
            return
        st["given"] = max(0.0, (b["limit"] - st["base"]) / extra)  # what the desk actually took, not what was asked
        short = f.get("new_spend") or (num(f.get("suppliers_waiting"), 0) or 0) > 0 or \
            (num(f.get("weeks_over_limit"), 0) or 0) > 0 or b["drawn"] >= 0.9 * b["limit"]
        step = 0.10 if st["given"] == 0 else (0.25 if short else 0.0)
        target = min(asks, st["base"] + (st["given"] + step) * extra)
        if step and target > d["limit"]:
            rows.setdefault(bid, []).append({"name": "staged_request", "ok": False, "detail":
                f"asks {asks:.0f} to reach new buyers: step {int((st['given'] + step) * 100)}% of the extra "
                f"({'first tenth' if st['given'] == 0 else 'account shows new spending or it is short'}): "
                f"{d['limit']:.0f} -> {target:.0f}"})
            d["limit"] = float(round(target))
            d["staged"] = True

    def _harsh_count(self, week: int) -> int:
        """Harsh steps (security asked, or a cut below drawn and >3% under the old limit) in the last 4 weeks.
        The handbook trims the desk's funds 1.5% for each one after the second within four weeks."""
        return sum(1 for h in self.state.get("harsh_log", []) if week - 3 <= h["week"] <= week)

    def _harsh(self, week: int, bid: str, what: str) -> None:
        self.state.setdefault("harsh_log", []).append({"week": week, "borrower": bid, "what": what})

    def _season(self, bid: str) -> dict:
        """Last year's account, weeks -52..-21 (the same weeks as this quarter and the 13 weeks after it), read
        once: the running sum of money out minus money in follows drawn with a week's lag, so it shows the
        seasonal rise a borrower will need. lot = the largest week of purchases above a usual week: coffee and
        crude oil are bought in whole lots, and a lot that doesn't fit under the limit is skipped."""
        cache = self.state.setdefault("season", {})
        if bid in cache:
            return cache[bid]
        props = self.tools.props("credit_read_statement")
        out = {"path": {}, "lot": 0.0}
        if "from_week" in props:
            bk = self._arg("credit_read_statement", "borrower", "borrower_id", "id")
            rows: list[dict] = []
            for a in (-52, -44, -36, -28):
                try:
                    rows += policy.statement_rows(self.tools.call("credit_read_statement",
                                                                  {bk: bid, "from_week": a, "to_week": a + 7}))
                except ToolError:
                    pass
            cum = 0.0
            for r in sorted(rows, key=lambda r: r["week"]):
                cum += (r.get("out") or 0) - (r.get("in") or 0)
                out["path"][str(int(r["week"]))] = round(cum)
            outs = sorted(r.get("out") or 0 for r in rows)
            if outs:
                out["lot"] = round(outs[-1] - outs[len(outs) // 2])
        cache[bid] = out
        self._save()
        return out

    def _statement(self, bid: str, week: int) -> list[dict]:
        """Statement rows: history weeks -7..0 once (cached), every closed week from 1 on read once on its
        own and cached, the open week read fresh each tick. Older shape: one call with the borrower only."""
        props = self.tools.props("credit_read_statement")
        bk = self._arg("credit_read_statement", "borrower", "borrower_id", "id")
        if "from_week" not in props:
            try:
                return policy.statement_rows(self.tools.call("credit_read_statement", {bk: bid}))
            except ToolError:
                return []
        cache = self.state.setdefault("stmt_cache", {}).setdefault(bid, {})

        def read(a: int, z: int) -> list[dict]:
            try:
                return policy.statement_rows(self.tools.call("credit_read_statement",
                                                             {bk: bid, "from_week": a, "to_week": z}))
            except ToolError:
                return []
        if "hist" not in cache:
            cache["hist"] = read(-7, 0)
        for w in range(1, week):
            if str(w) not in cache:
                cache[str(w)] = read(w, w)
        rows = list(cache["hist"]) + [r for w in range(1, week) for r in cache.get(str(w), [])] + read(week, week)
        self._save()
        return rows

    def _caps(self, desk: dict) -> Caps:
        d = (self.state.get("digest") or {}).get("caps") or {}
        funds = desk["funds"] or self.state["caps"].get("funds") or total_exposure(desk["borrowers"]) * 1.05
        share = self.knobs["default_cap_share"]
        single = desk["single_cap"] or num(d.get("single_cap")) or (
            funds * num(d.get("single_cap_pct_of_funds")) / 100 if num(d.get("single_cap_pct_of_funds")) else None)
        group = desk["group_cap"] or num(d.get("group_cap")) or (
            funds * num(d.get("group_cap_pct_of_funds")) / 100 if num(d.get("group_cap_pct_of_funds")) else None)
        src = "desk/handbook"
        if not group:
            group, src = funds * share, f"default {share:.0%} of funds (no limit found on the desk or handbook)"
        move = num(((self.state.get("digest") or {}).get("caps_from_text") or {}).get("max_move_pct"))  # text only
        caps = Caps(funds=funds, single_cap=single, group_cap=group,
                    max_move=min(move / 100, self.knobs["max_move"]) if move else self.knobs["max_move"],
                    free=num(desk.get("unallocated")))
        self.state["caps"] = {"funds": funds, "single_cap": single, "group_cap": group, "max_move": caps.max_move,
                              "group_cap_source": src, "unallocated": desk.get("unallocated"),
                              "over_funds": (desk.get("unallocated") or 0) < 0,
                              "harsh_steps_last_4_weeks": self._harsh_count(desk.get("week") or 0),
                              "harsh_budget_left": max(0, 2 - self._harsh_count(desk.get("week") or 0))}
        return caps

    # ------------------------------------------------------------------ planner
    def _visits(self, week: int, book: dict, feats: dict, stmts: dict) -> dict[str, str]:
        chosen = plan_visits(week, book, {k: policy.risk_band(feats[k], None) for k in book},
                             self.state["visits"], self.state.get("warned", {}), self.state["files"])
        found: dict[str, str] = {}
        for bid, why in chosen:
            try:
                res = self.tools.call("credit_send_officer",
                                      {self._arg("credit_send_officer", "borrower", "borrower_id", "id"): bid,
                                       "reason": why}, key=self.tools.key(self.run_id, "visit", week, bid))
            except (ToolError, Stopped) as exc:
                self.rec.write("visit", run_id=self.run_id, week=week, borrower=bid, finding=f"not done: {exc}"[:300])
                continue
            finding = _text(pick(res, "finding", "seen", "observation", "observations", "report", "text", "notes",
                                 default=res))[:600]
            found[bid] = finding
            self.state["visits"].setdefault(bid, []).append(f"w{week}: {finding[:200]}")
            self.rec.write("visit", run_id=self.run_id, week=week, borrower=bid, finding=finding, why=why,
                           **self.tracer.link())
        return found

    # ------------------------------------------------------------------ decider
    def _bctx(self, k: str, b: dict, feats: dict, stmts: dict, visits: dict) -> dict:
        return {"id": k, "name": b["name"], "business": b["business"], "group": b.get("group"),
                "limit": b["limit"], "drawn": b["drawn"], "security_held": k in self.state["security"] or b["security"],
                "features": feats[k], "code_risk_band": policy.risk_band(feats[k], visits.get(k)),
                "statement": stmts[k][:700], "file": str(self.state["files"].get(k, ""))[:500],
                "visit_this_week": visits.get(k), "past_visits": self.state["visits"].get(k, [])[-2:],
                "notes": self.state["notes"].get(k, []),
                "last_outlook": (self.state["outlooks"].get(k) or [None])[-1]}

    def _context(self, week: int, book: dict, feats: dict, stmts: dict, visits: dict) -> dict:
        dg = self.state.get("digest") or {}
        return {
            "week": week, "weeks_left": max(0, 13 - week), "caps": self.state["caps"],
            "exposure_now": round(total_exposure(book)), "groups": group_exposure(book),
            "handbook_rules": dg.get("handbook_rules", "")[:900],
            "closed_files_lessons": dg.get("closed_files_lessons", "")[:700],
            "base_rates": dg.get("base_rates", {}), "market": dg.get("market", "")[:500],
            "lessons_from_past_quarters": self.lessons["lessons"], "desk_note": self.state["desk_note"],
            "borrowers": [self._bctx(k, b, feats, stmts, visits) for k, b in book.items()],
        }


    def _base(self, b: dict) -> float:
        rates = (self.state.get("digest") or {}).get("base_rates") or {}
        for k, v in rates.items():
            if k and b["business"] and (k.lower() in b["business"].lower() or b["business"].lower() in k.lower()):
                return num(v, self.knobs["base_rate_pct"])
        return self.knobs["base_rate_pct"]

    def _decide(self, week: int, book: dict, feats: dict, stmts: dict, visits: dict, caps: Caps) -> dict:
        out: dict[str, Any] = {}
        if self.models.available:
            try:
                ans = self.models.json_chat("decide_limits", policy.SYSTEM_DECIDE, json.dumps(
                    self._context(week, book, feats, stmts, visits), default=str), max_tokens=3000)
                for d in ans.get("decisions", []):
                    bid = str(d.get("borrower"))
                    if bid in book and num(d.get("limit")) is not None:
                        out[bid] = {**d, "borrower": bid, "limit": num(d["limit"]), "source": "model"}
                out["_desk_note"] = str(ans.get("desk_note", ""))[:200]
            except Exception as exc:
                out["_error"] = str(exc)[:200]
        for bid, b in book.items():
            if bid not in out:
                out[bid] = policy.fallback_decision(b, feats[bid], visits.get(bid), self.knobs, self._base(b))
        return out

    # ------------------------------------------------------------------ checks + writes
    def _apply(self, week: int, book: dict, decisions: dict, caps: Caps, feats: dict, visits: dict) -> dict:
        counts = {"changed": 0, "corrected": 0, "blocked": 0, "security": 0}
        guards = self._keep_fed(book, decisions, caps, feats, visits, week)
        # two harsh steps in four weeks are free: when more borrowers need security, the ones using most of their
        # limit go first (they run over it, and stop, first; security counts only from two weeks before a stop)
        want = [k for k, d in decisions.items() if k in book and isinstance(d, dict) and d.get("security")
                and not book[k].get("stopped") and not book[k].get("security") and k not in self.state["security"]
                and policy.risk_band(feats[k], visits.get(k)) == "red"]
        want.sort(key=lambda k: -book[k]["drawn"] / max(book[k]["limit"], 1))
        first = set(want[:max(0, 2 - self._harsh_count(week))])
        for bid in crew.portfolio_order(book, decisions):  # cuts first (they free funds), then raises, safest first
            d, b = decisions[bid], book[bid]
            old = b["limit"]
            if b.get("stopped"):  # stopped trading mid-quarter: nothing to decide, note it once
                if bid not in self.state.setdefault("stopped_seen", []):
                    self.state["stopped_seen"].append(bid)
                    self.rec.write("decision", run_id=self.run_id, week=week, borrower=bid, old_limit=old,
                                   asked_limit=round(old), final_limit=round(old), drawn=b["drawn"], status="stopped",
                                   reason="The desk shows this borrower stopped trading", evidence=["credit_read_desk"],
                                   checks=[], **self.tracer.link())
                continue
            band = policy.risk_band(feats[bid], visits.get(bid))
            asked = d["limit"]
            if band == "red" and asked > old:   # no zombie lending: no raise while the records show failure
                asked = old
            pre = guards.get(bid, [])
            final, status, checks = check_move(bid, asked, book, caps, harsh_ok=bool(d.get("harsh_ok")) and band == "red",
                                               evidence_count=len(d.get("evidence") or []))
            checks[0:0] = pre
            if asked != d["limit"]:
                checks.insert(0, {"name": "no_raise_on_red", "ok": False,
                                  "detail": f"asked {round(d['limit'])} but the statement/visit band is red; held at {old:.0f}"})
                status = "blocked" if status in ("applied", "blocked") else status
            for c in checks:
                if c["name"] in ("sane",) and c["ok"]:
                    continue
                with self.tracer.guardrail(c["name"], input={"borrower": bid, "asked": d["limit"], "old": old}) as g:
                    g.passed(c["detail"]) if c["ok"] else g.refused(c["detail"])
            if is_harsh(old, final, b["drawn"]) and self._harsh_count(week) >= 2:
                soft = math.ceil(b["drawn"]) if b["drawn"] < old else math.ceil(old)  # to drawn, or hold
                checks.append({"name": "harsh_budget", "ok": False,
                               "detail": f"2 harsh steps already in 4 weeks; {final} softened to {soft} (each extra "
                                         f"one trims the desk's funds 1.5%)"})
                with self.tracer.guardrail("harsh_budget", input={"borrower": bid, "asked": final}) as g:
                    g.refused(checks[-1]["detail"])
                final, status = soft, "corrected"
            if status == "applied" and final == round(old):
                status = "held"
            if final != round(old):
                try:
                    res = self.tools.call("credit_set_limit", {
                        self._arg("credit_set_limit", "borrower", "borrower_id", "id"): bid,
                        self._arg("credit_set_limit", "limit", "new_limit", "amount"): final,
                        "reason": str(d.get("reason", ""))[:400]},
                        key=self.tools.key(self.run_id, "limit", week, bid, final))
                    res = res if isinstance(res, dict) else {}
                    if num(res.get("unallocated")) is not None:
                        caps.free = num(res.get("unallocated"))
                    if res.get("error") or res.get("ok") is False:
                        raise ToolError(f"the desk refused: {res.get('error') or res}")
                    if is_harsh(old, final, b["drawn"]):
                        self._harsh(week, bid, f"limit {old:.0f} -> {final} under drawn {b['drawn']:.0f}")
                    b["limit"] = float(final)
                    counts["changed"] += 1
                except (ToolError, Stopped) as exc:
                    status, final = "failed", round(old)
                    checks.append({"name": "desk", "ok": False, "detail": str(exc)[:200]})
            counts["corrected"] += status == "corrected"
            counts["blocked"] += status == "blocked"
            self.rec.write("decision", run_id=self.run_id, week=week, borrower=bid, old_limit=old,
                           asked_limit=round(d["limit"]), final_limit=final, drawn=b["drawn"], status=status,
                           reason=str(d.get("reason", ""))[:400], evidence=[str(e)[:200] for e in d.get("evidence") or []],
                           checks=checks, source=d.get("source"), outlook_pct=d.get("outlook_pct"),
                           proposed_limit=round(num(d.get("proposed_limit"), d["limit"])),
                           proposed_by=d.get("proposed_by", d.get("source")), review=d.get("review"),
                           **self.tracer.link())
            if d.get("note"):
                self._remember(bid, week, str(d["note"]))
            if d.get("security") and band != "red":  # a healthy borrower asked for security may leave the bank
                self.rec.write("security", run_id=self.run_id, week=week, borrower=bid, deferred=True,
                               reason=f"not asked: the records rate it {band}, not red; a borrower with a choice of "
                                      f"bank may repay and leave when asked", **self.tracer.link())
            elif d.get("security") and bid not in self.state["security"] and not b.get("security") \
                    and (self._harsh_count(week) >= 2 or bid not in first):
                self.rec.write("security", run_id=self.run_id, week=week, borrower=bid, deferred=True,
                               reason="deferred: only 2 harsh steps in 4 weeks are free (security counts as one), and "
                                      "borrowers nearer their limit go first",
                               **self.tracer.link())
            elif d.get("security") and bid not in self.state["security"] and not b.get("security"):
                reason = str(d.get("security_reason") or d.get("reason") or "")[:300]
                try:
                    self.tools.call("credit_ask_security", {
                        self._arg("credit_ask_security", "borrower", "borrower_id", "id"): bid, "reason": reason},
                        key=self.tools.key(self.run_id, "security", bid))
                    self.state["security"].append(bid)
                    self._harsh(week, bid, "security registered")
                    counts["security"] += 1
                    self.rec.write("security", run_id=self.run_id, week=week, borrower=bid, reason=reason,
                                   **self.tracer.link())
                except (ToolError, Stopped):
                    pass
        return counts

    def _calibrate(self, bid: str, b: dict, pct: float) -> float:
        """The filed chance of a stop, set by the evidence the desk has (practice runs 01a2ce74..01a2ceef: every
        borrower with a warning sign stopped, every protected one survived, the request to reach new buyers
        stopped each time it was not funded, and weeks over the limit run out at five)."""
        raw = b.get("raw") or {}
        if b.get("stopped") or "stopped" in str(raw.get("status", "")):
            return 99
        over = num(raw.get("weeks_over_limit"), 0) or 0
        past = " ".join(self.state["visits"].get(bid, []))
        fnote = str(self.state["files"].get(bid, ""))
        if bid in self.state.get("warned", {}):
            return max(pct, 90)
        if over >= 2:
            return max(pct, 60 + 8 * over)
        protected = re.search(r"approved certificates|buyer'?s advance", past, re.I) and not policy.WARN_SIGNS.search(past)
        if protected:
            return min(pct, 10)
        if re.search(r"sell to small|small builders|small shops", fnote, re.I):
            return max(pct, 60)
        if over >= 1 or (num(raw.get("suppliers_waiting"), 0) or 0) > 0:
            return min(max(pct, 25), 60)
        return min(pct, 15)

    def _outlooks(self, week: int, book: dict, decisions: dict) -> bool:
        due = [w for w in OUTLOOK_WEEKS if w <= week and str(w) not in self.state.get("outlook_windows", {})]
        if not due or week > max(due) + 1:
            return False
        window = max(due)
        lo, hi = self.knobs["outlook_floor"], self.knobs["outlook_ceiling"]
        pcts = {bid: int(min(hi, max(lo, self._calibrate(bid, b, num(decisions[bid].get("outlook_pct"), self._base(b))))))
                for bid, b in book.items()}
        props = self.tools.props("credit_file_outlook")
        key = self.tools.key(self.run_id, "outlook", window)
        try:
            obj = next((p for p in ("chances", "outlooks") if (props.get(p) or {}).get("type") == "object"), None)
            arr = next((p for p in ("outlooks", "chances", "items", "entries") if p in props), None)
            if obj:  # {"chances": {borrower: percent}}, all borrowers in one filing
                self.tools.call("credit_file_outlook", {obj: {k: int(v) for k, v in pcts.items()}}, key=key)
            elif arr or not props:
                item_props = ((props.get(arr) or {}).get("items") or {}).get("properties") or {}
                bk = next((n for n in ("borrower", "borrower_id", "id") if n in item_props), "borrower")
                pk = next((n for n in ("pct", "percent", "chance", "probability", "value") if n in item_props), "pct")
                self.tools.call("credit_file_outlook", {arr or "outlooks": [{bk: k, pk: v} for k, v in pcts.items()]},
                                key=key)
            else:
                pk = next((n for n in ("pct", "percent", "chance", "probability", "value") if n in props), "pct")
                bk = self._arg("credit_file_outlook", "borrower", "borrower_id", "id")
                for k, v in pcts.items():
                    self.tools.call("credit_file_outlook", {bk: k, pk: v}, key=f"{key}-{k}")
        except (ToolError, Stopped):
            return False
        for k, v in pcts.items():
            self.state["outlooks"].setdefault(k, []).append(v)
            self.rec.write("outlook", run_id=self.run_id, week=window, borrower=k, pct=v, filed_in_week=week,
                           **self.tracer.link())
        self.state.setdefault("outlook_windows", {})[str(window)] = week
        return True

    # ------------------------------------------------------------------ the last tick
    def _outcomes(self, desk: dict) -> str:
        if self.state["outcomes"] is not None:
            return "outcomes already recorded"
        out = {}
        for bid, b in desk["borrowers"].items():
            out[bid] = b["stopped"]
            self.rec.write("outcome", run_id=self.run_id, borrower=bid, stopped=b["stopped"], left=b["left"],
                           raw={k: v for k, v in b["raw"].items() if k not in ("name",)}, **self.tracer.link())
        self.state["outcomes"] = out
        self._save()
        self.tracer.flush()
        stopped = [k for k, v in out.items() if v]
        return f"quarter valued: {len(stopped)} stopped trading ({', '.join(stopped) or 'none'}); outcomes recorded"


def _text(v: Any) -> str:
    if isinstance(v, str):
        return v
    if isinstance(v, dict):
        t = pick(v, "text", "content", "body", "markdown", "page")
        if isinstance(t, str):
            return t
    return json.dumps(v, ensure_ascii=False, default=str)
