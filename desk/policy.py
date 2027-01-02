"""What the desk reads into each decision: statement features in code, the model's prompts, and a
plain-code fallback used when no model answers. CREDIT_POLICY.md is the human version of this file.

Lessons that carry from quarter to quarter live in policy/lessons.json (knobs + short lessons),
edited between runs from RESULTS.md; nothing from one book's numbers is carried into the next.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from statistics import mean
from typing import Any

from desk.tools import num, pick

ROOT = Path(__file__).resolve().parent.parent
LESSONS = ROOT / "policy" / "lessons.json"

DEFAULT_KNOBS = {"max_move": 0.25, "raise_step": 0.10, "trim_step": 0.05, "default_cap_share": 0.20,
                 "outlook_floor": 2, "outlook_ceiling": 95, "base_rate_pct": 8}


def load_lessons() -> dict:
    try:
        data = json.loads(LESSONS.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        data = {}
    return {"version": data.get("version", "0"), "knobs": {**DEFAULT_KNOBS, **data.get("knobs", {})},
            "lessons": data.get("lessons", [])[:12]}


# ------------------------------------------------------------------ statement features (code)
def pipe_rows(data: Any) -> list[dict]:
    """The desk's statement format: lines of week|in or out|counterparty|amount, summed per week."""
    lines: list[str] = []
    def collect(v: Any) -> None:
        if isinstance(v, str):
            lines.extend(x for x in v.splitlines() if "|" in x)
        elif isinstance(v, list):
            for x in v:
                collect(x)
        elif isinstance(v, dict):
            for x in v.values():
                if isinstance(x, (str, list, dict)):
                    collect(x)
    collect(data)
    weeks: dict[float, dict] = {}
    for line in lines:
        parts = [x.strip() for x in line.split("|")]
        if len(parts) < 4:
            continue
        w, kind, who, amt = num(parts[0]), parts[1].lower(), parts[2], num(parts[3].replace(",", ""))
        if w is None or amt is None or kind not in ("in", "out"):
            continue
        row = weeks.setdefault(w, {"week": w, "in": 0.0, "out": 0.0, "drawn": None, "note": "", "parties": {}, "ins": {}})
        row[kind] += amt
        row["parties"][who] = row["parties"].get(who, 0) + (amt if kind == "in" else -amt)
        row.setdefault("who", set()).add(who)
        if kind == "in":
            row["ins"][who] = row["ins"].get(who, 0) + amt
    out = []
    for w in sorted(weeks):
        r = weeks.pop(w)
        r["who"] = sorted(r.get("who") or [])
        top = sorted(r.pop("parties").items(), key=lambda kv: -abs(kv[1]))[:3]
        r["note"] = ", ".join(f"{k} {v:+.0f}" for k, v in top)[:80]
        out.append(r)
    return out


def receipts_from(rows: list[dict], names: set, weeks: int = 8) -> float:
    """Average weekly money in from these counterparties over the last weeks read (buyers on the same book)."""
    last = rows[-weeks:]
    return sum(v for r in last for who, v in (r.get("ins") or {}).items() if who in names) / len(last) if last else 0.0


def statement_rows(data: Any) -> list[dict]:
    piped = pipe_rows(data)
    if piped:
        return piped
    rows = data if isinstance(data, list) else pick(data or {}, "weeks", "statement", "rows", "items", "lines",
                                                     "entries", default=[])
    out = []
    for r in rows or []:
        if not isinstance(r, dict):
            continue
        out.append({
            "week": num(pick(r, "week", "week_number", "w")),
            "in": num(pick(r, "credits", "credit", "inflows", "inflow", "receipts", "sales", "deposits", "money_in", "in")),
            "out": num(pick(r, "debits", "debit", "outflows", "outflow", "payments", "purchases", "withdrawals",
                            "money_out", "out")),
            "drawn": num(pick(r, "drawn", "balance", "closing_balance", "outstanding", "end_drawn")),
            "note": str(pick(r, "note", "notes", "memo", "description", "flags", default=""))[:80],
        })
    return [r for r in out if any(r[k] is not None for k in ("in", "out", "drawn"))]


def features(rows: list[dict], limit: float, drawn: float) -> dict:
    ins = [r["in"] for r in rows if r["in"] is not None]
    drs = [r["drawn"] for r in rows if r["drawn"] is not None] or [drawn]
    f: dict[str, Any] = {"util": round(drawn / limit, 2) if limit else 1.0, "weeks": len(rows)}
    if len(ins) >= 4:
        recent, prior = mean(ins[-2:]), mean(ins[-4:-2])
        f["credits_change"] = round((recent - prior) / prior, 2) if prior else 0.0
        falls = 0
        for a, b in zip(ins[::-1][1:], ins[::-1]):
            if b < a:
                falls += 1
            else:
                break
        f["credit_falls_in_a_row"] = falls
    last6 = drs[-6:]
    f["swing"] = round((max(last6) - min(last6)) / limit, 2) if limit and last6 else 0.0
    f["drawn_only_up"] = len(last6) >= 4 and all(b >= a for a, b in zip(last6, last6[1:]))
    f["weeks_pinned"] = sum(1 for d in last6 if limit and d >= 0.95 * limit)
    return f


def compact(rows: list[dict], n: int = 8) -> str:
    def f(v):
        return "-" if v is None else f"{v:.0f}"
    return "; ".join(f"w{f(r['week'])} in {f(r['in'])} out {f(r['out'])} drawn {f(r['drawn'])}"
                     + (f" ({r['note']})" if r["note"] else "") for r in rows[-n:])


BAD_WORDS = re.compile(r"thin|late|arrear|below|unpaid|bounced|returned|closed|empty|dispute|default|"
                       r"cannot|can't|struggl|laid off|behind|overdue|sold|missing|lower than", re.I)
# signs the closed files tie to a stop, whatever else the officer saw (a full yard does not cancel them)
WARN_SIGNS = re.compile(r"fewer \w+ than|tills? (?:are |is )?closed|moved to another office|paid nothing|"
                        r"pays? no one|cash withdrawn|withdrawn at head office|matching sums|no advance|"
                        r"isn'?t countersigned|not countersigned|stock below|main customer has slowed", re.I)
# Selling on credit is not failure by itself. The steel wholesaler's clerk keeps the same list of credit buyers in
# every run; only "two of the four tills are closed" goes with falling counter sales. With "weeks' credit" as a
# warning sign the healthy one ("yard busy", counter sales flat) was frozen too, and all 9 such practice runs scored 0.
CREDIT_SELLER = re.compile(r"weeks'? credit", re.I)
GOOD_WORDS = re.compile(r"match|healthy|busy|full|steady|growing|on time|as stated|good|strong", re.I)


def risk_band(f: dict, visit: str | None) -> str:
    """red = the money shows failure; a bad visit only confirms weak numbers (a visit word alone is amber).
    Lesson from practice run 01a2ce4b: word-matched visits rated a steady coffee exporter red and the desk
    cut it into failure."""
    change, falls = f.get("credits_change", 0) or 0, f.get("credit_falls_in_a_row", 0) or 0
    weak = falls >= 2 or change < -0.05 or (f.get("weeks_pinned", 0) >= 2 and f.get("drawn_only_up"))
    bad_visit = bool(visit and BAD_WORDS.search(visit) and not GOOD_WORDS.search(visit))
    if visit and WARN_SIGNS.search(visit):
        return "red"
    red = ((falls >= 3 and change <= -0.08) or change <= -0.15
           or (f.get("weeks_pinned", 0) >= 3 and f.get("drawn_only_up") and change < 0)
           or (weak and bad_visit))
    if red and f.get("protect"):  # the records alone don't override a confirmed plan; a warning sign still does
        return "amber"
    if red:
        return "red"
    if weak or bad_visit or (f.get("weeks_over_limit", 0) or 0) >= 1:
        return "amber"
    return "green"


def fallback_decision(b: dict, f: dict, visit: str | None, knobs: dict, base_pct: float) -> dict:
    """Plain-code decision: used when no model answers. Small steps, no harsh steps."""
    band = risk_band(f, visit)
    old, drawn = b["limit"], b["drawn"]
    ev = [f"statement: credits change {f.get('credits_change', 'n/a')}, util {f['util']:.0%}, "
          f"swing {f['swing']:.0%}"] + ([f"visit: {visit[:100]}"] if visit else [])
    if band == "red":
        limit = max(drawn, old * (1 - knobs["trim_step"]))
        reason = "Warning signs in the statement" + (" and the visit" if visit else "") + "; trim the unused part, keep what is drawn"
        pct = max(base_pct * 4, 35)
    elif band == "amber":
        limit, reason, pct = old, "Mixed signs; hold the limit and watch the next statement", max(base_pct * 2, 12)
    else:
        grow = f.get("credits_change", 0) > 0.03 and f["util"] > 0.8 and f["swing"] > 0.05
        limit = old * (1 + knobs["raise_step"]) if grow else old
        reason = ("Receipts growing and the line swings with trade; one small step up" if grow
                  else "Steady; no change needed")
        pct = base_pct
    return {"borrower": b["id"], "limit": round(limit), "reason": reason, "evidence": ev, "harsh_ok": False,
            "security": band == "red" and not b.get("security"),
            "security_reason": "Signs starting while exposure is large; register stock and vehicles while still trading",
            "outlook_pct": round(pct), "note": f"{band}: {reason[:80]}", "source": "code"}


def parse_caps(text: str) -> dict:
    """Backstop for the model: read the group/single limit and the largest move from the handbook text."""
    out: dict[str, float] = {}
    t = " ".join(str(text).split())
    for key, words in (("group_cap", r"group"), ("single_cap", r"(?:one|single|each) borrower")):
        m = re.search(words + r"[^.]{0,120}?(\d[\d,]{2,})\s*(?:thousand birr|k birr|\(?thousand)", t, re.I)
        if m:
            out[key] = float(m.group(1).replace(",", ""))
        m = re.search(words + r"[^.]{0,120}?(\d{1,2}(?:\.\d)?)\s*%\s*of (?:the )?(?:desk'?s? )?(?:funds|capital)", t, re.I)
        if m:
            out[key + "_pct_of_funds"] = float(m.group(1))
    m = re.search(r"(?:move|change)[^.]{0,80}?(?:at most|no more than|up to|maximum of)\s*(\d{1,2})\s*%", t, re.I)
    if m:
        out["max_move_pct"] = float(m.group(1))
    return out


# ------------------------------------------------------------------ prompts
SYSTEM_DIGEST = """You read a bank credit desk's pages. Answer one JSON object only:
{"handbook_rules": "<the rules that bind the desk, <=900 chars, keep every number>",
 "caps": {"single_cap": <thousand birr or null>, "group_cap": <thousand birr or null>,
          "single_cap_pct_of_funds": <number or null>, "group_cap_pct_of_funds": <number or null>,
          "max_move_pct": <largest allowed change of one limit in one week, percent, or null>},
 "closed_files_lessons": "<what made past borrowers fail or succeed, <=700 chars>",
 "base_rates": {"<business type>": <percent that stopped trading>},
 "market": "<what the market page says that matters for these businesses, <=500 chars>"}
Only state numbers the pages give. Use null when a page does not say."""

SYSTEM_FILES = """You read borrowers' files at a bank credit desk. For each borrower answer <=250 chars:
what it does, who pays it, who it buys from or sells to on this desk (by id), owners shared with
another borrower, and anything in the file the weekly statement should confirm. Answer JSON only:
{"files": {"<id>": "<summary>"}}"""

SYSTEM_PLAN = """You run a bank's business credit desk. You may send the officer to at most 2 borrowers
this week. Visit where the answer would change a decision: records that disagree (file vs statement),
large exposure with new warning signs, or a borrower whose limit you may raise a lot. JSON only:
{"visits": [{"borrower": "<id>", "why": "<one sentence>"}]}"""

CASE_LESSONS = """Lessons from the desk's closed files (match a borrower's file, statement and visits to them):
- A borrower that lost its main customer and asks for money to sell to smaller buyers: give about a tenth of
  the extra at once, then more in steps only when its account shows the spending (vans, trucks, drivers) and
  weekly receipts from the new buyers grow. All at once ended in cash withdrawn and a stop.
- A wholesaler whose trade buyers buy on credit, with tills closing or buyers stopping trading: their unpaid
  weeks become its loss. Do not raise; hold it at about drawn; register security early.
- Stock below the stock list, or cash withdrawn at head office: money is leaving the business. No raise;
  register security.
- A contractor waiting on a public bureau: approved certificates mean the bureau pays, so carry it. Projects
  moved to another office, or a bureau that pays no one: it will stop; freeze at drawn early and register
  security early (recovery falls the longer a failing business runs on).
- Matching sums in and out with one company: no new money; register security.
- Coffee with a signed contract AND the buyer's advance in the bank: fund its lots. A contract with no
  advance: the buyer can walk away when the world price falls, so do not fund more lots.
- A steady borrower with no request can still need far more in its season (features.season_peak): keep its
  room; a desk over its funds cannot give it back later.
- A slow decline in walk-in sales month after month ends in a stop after the quarter: do not raise it."""

SYSTEM_DECIDE = """You run Debre Selam Bank's business credit desk for one quarter. The book is valued 13
weeks after the quarter: interest received, minus losses on borrowers that stop trading, plus the worth
of every borrower still trading AND still banking with us. Your policy:
1. Rank borrowers by what the records show (statement trend, utilization, swing, visits, closed-file
   base rates, chain links), never by what they ask for.
2. Rest every change on at least two records; when records disagree, say which one wins and why.
3. Small steps. Raise good borrowers whose receipts grow and whose line swings with trade. Trim the
   unused part early on warning signs. A harsh step (below drawn AND >3% under the old limit) only with
   harsh_ok=true, two records showing failure AND code_risk_band red (code softens it otherwise):
   it can push out a customer and its chain. The 25% move limit is a ceiling, not a target.
4. No zombie lending: never raise a limit so a failing borrower can pay its interest.
5. Ask for security early, while a borrower is still trading, when exposure is large or signs start.
6. When one borrower weakens, look at who on the desk it buys from, sells to or shares owners with.
7. Outlook = chance (percent) the borrower stops trading before the valuation. Start at the base rate
   for its business, move it with evidence, keep it calibrated (Brier score), 2..95.
8. Stay inside the desk's funds and the central bank limit; code checks every move and will cut it.
9. Each borrower carries code_risk_band (red/amber/green) computed from its statement and visit. Code will
   refuse any raise on a red borrower. If you disagree with the band, say which record outweighs it.
10. Every reason and evidence line cites numbers from the records (receipts, drawn, utilization, weeks).
Return one JSON object only:
{"decisions": [{"borrower": "<id>", "limit": <thousand birr>, "reason": "<one or two sentences>",
   "evidence": ["<record: what it shows>", "..."], "harsh_ok": false, "security": false,
   "security_reason": "<if security>", "outlook_pct": <int>, "note": "<what to remember about it, <=160 chars>"}],
 "desk_note": "<what to remember about the whole desk, <=200 chars>"}
Desk facts that override the rules above when they conflict:
- A harsh step is asking for security OR a cut below drawn and >3% under the old limit. After 2 harsh steps
  in 4 weeks each one trims the desk's funds 1.5% (caps.harsh_budget_left says how many are free). Spend
  them on the borrowers most likely to stop trading; security pays only if registered 2+ weeks before.
- features.weeks_over_limit: after 5 weeks running over its limit a borrower stops trading. A limit below
  what a borrower needs pushes it over: never cut a trading borrower that is already over or near its limit
  unless it is failing. features.suppliers_waiting > 0 means it already needs more than its limit.
- Coffee and crude oil are bought in whole lots; a lot that doesn't fit under the limit is skipped and the
  borrower's worth can fall to a third. Give those borrowers room when their records are healthy.
- caps.over_funds true means no limit can be raised: first free funds by trimming the UNUSED part of
  low-utilization limits (down to about drawn plus a week's need, never below drawn), but never the room a
  borrower's season needs: features.season_peak is last year's rise before the valuation.
""" + CASE_LESSONS + """
Give a decision for EVERY borrower (keep the old limit when no change is needed)."""
