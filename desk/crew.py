"""The credit crew: four roles, set up the way a bank's credit department separates duties.

  Analyst            (relationship manager) proposes a limit, reason, evidence and outlook for every
                     borrower: the `decide_limits` step in desk/agent.py.
  Workout            (special assets) takes over borrowers the code rates red: the cut path, security,
                     the outlook. Also owns the officer visits: spend them where the desk knows least.
  Risk reviewer      (independent credit risk, "four eyes") checks every change and every red borrower.
                     It sees the records and the proposed numbers, never the proposer's reasoning, so it
                     cannot be talked into agreeing. Approve, amend or reject; each verdict cites numbers.
  Portfolio manager  (code, not a model) orders the writes: cuts first, since they free funds, then raises
                     ranked by risk and evidence, so scarce funds and group room go to the best borrowers.

Code checks (desk/checks.py) still have the last word on every write. With DESK_CREW=0 the desk runs
as a single agent: the analyst's proposals go straight to the checks.
"""

from __future__ import annotations

import json
import os
from typing import Any

from desk.tools import num

SYSTEM_WORKOUT = """You run the workout (special assets) team of a bank's business credit desk. You get only
the borrowers whose records the code rates RED: receipts falling for weeks, receipts down 15% or more,
the line pinned at its limit while drawn only rises, or an officer visit that found trouble.
Your job is to shrink what the bank can lose before the borrower stops trading, without pushing out a
customer whose trouble is temporary.
1. Read the trend, not one week: how fast are receipts falling, is drawn still rising, what did visits find.
2. Cut the unused part of the limit now (limit down to about drawn).
3. When the limit already equals drawn, holding it shrinks nothing: the loss stays the whole drawn amount.
   If receipts are still falling (3+ weeks, or down 15%+) and a visit or the file confirms trouble, that is
   clear failure: step below drawn, about 20-25% a week, with harsh_ok=true and the two records that show
   it. Keep stepping each week the failure continues. Hold only if receipts have recovered two weeks.
4. Ask for security while the borrower still trades, if the bank holds none.
5. Look at the borrowers it buys from, sells to or shares owners with.
6. Outlook = chance (percent) it stops trading before the valuation; start from the base rate, move it
   with evidence, 2..95. A red borrower is rarely below 20.
7. Asking for security IS a harsh step, like a cut below drawn. After 2 harsh steps in 4 weeks each one trims
   the desk's funds 1.5%: caps.harsh_budget_left says how many are free. Use them on the likeliest failures.
8. weeks_over_limit: 5 weeks over the limit and the borrower stops trading. Cutting below its need pushes it over.
Every reason and evidence line cites numbers. JSON only:
{"decisions": [{"borrower": "<id>", "limit": <number>, "reason": "<one or two sentences>",
  "evidence": ["<record: what it shows>", "..."], "harsh_ok": false, "security": false,
  "security_reason": "", "outlook_pct": <int>, "note": "<=160 chars"}]}"""

SYSTEM_REVIEW = """You are the independent credit risk reviewer of a bank's business credit desk ("four eyes").
Another officer proposed new limits. You see each borrower's records and the proposed numbers and cited
evidence, never the proposer's argument. For each item give a verdict:
  approve  the records support the proposal
  amend    the direction is right but the size is wrong, or a red borrower is being held when it should be
           trimmed: give your limit
  reject   the records do not support a change: keep the old limit
Rules you enforce:
- No raise for a borrower whose receipts are falling, whose line is pinned while drawn only rises, or
  whose visit found trouble (no lending so a failing borrower can pay its interest).
- A raise needs growing receipts AND a line that swings with trade; size it in small steps.
- A cut of a steady borrower needs two records showing weakness: an unneeded cut loses a good customer.
- A red borrower held at its old limit with unused room: amend down toward drawn.
- harsh_ok (a cut below drawn) only when two records show failure. When they do (receipts falling 3+ weeks
  or down 15%+, and a visit or file confirming trouble), a cut below drawn is right: approve it, and if you
  amend below drawn yourself set harsh_ok=true. A failing borrower held at drawn keeps the whole loss.
- A borrower whose receipts have recovered two weeks in a row: reject a cut below drawn.
- The outlook must fit the records; you may correct it.
Each "why" cites numbers from the records. JSON only:
{"reviews": [{"borrower": "<id>", "verdict": "approve|amend|reject", "limit": <number if amend>,
  "harsh_ok": false, "outlook_pct": <int or null>, "why": "<one sentence with numbers>"}]}"""


def enabled() -> bool:
    return os.environ.get("DESK_CREW", "1") != "0"


def workout(models, common: dict, red: list[dict]) -> dict[str, dict]:
    """The workout team's decisions for red borrowers. Empty if no model answers (the analyst's stand)."""
    if not red or not models.available:
        return {}
    try:
        ans = models.json_chat("workout", SYSTEM_WORKOUT, json.dumps({**common, "borrowers": red}, default=str),
                               max_tokens=1800)
    except Exception:
        return {}
    ids = {b["id"] for b in red}
    out = {}
    for d in ans.get("decisions", []):
        bid = str(d.get("borrower"))
        if bid in ids and num(d.get("limit")) is not None:
            out[bid] = {**d, "borrower": bid, "limit": num(d["limit"]), "source": "workout"}
    return out


def needs_review(old: float, d: dict, band: str) -> bool:
    return band == "red" or bool(d.get("harsh_ok")) or abs(d["limit"] - old) > max(1.0, 0.005 * old)


def review(models, common: dict, items: list[dict]) -> dict[str, dict]:
    """The reviewer's verdicts. Each item: the borrower's records plus 'proposal' (numbers, evidence; no reason)."""
    if not items or not models.available:
        return {}
    try:
        ans = models.json_chat("review_limits", SYSTEM_REVIEW, json.dumps({**common, "items": items}, default=str),
                               max_tokens=1500)
    except Exception:
        return {}
    ids = {i["id"] for i in items}
    out = {}
    for r in ans.get("reviews", []):
        bid = str(r.get("borrower"))
        verdict = str(r.get("verdict", "")).lower()
        if bid in ids and verdict in ("approve", "amend", "reject"):
            out[bid] = {"verdict": verdict, "limit": num(r.get("limit")), "harsh_ok": bool(r.get("harsh_ok")),
                        "outlook_pct": num(r.get("outlook_pct")), "why": str(r.get("why", ""))[:300]}
    return out


def apply_review(old: float, d: dict, r: dict | None, drawn: float | None = None) -> dict:
    """The proposal after the reviewer. Keeps what was proposed under 'proposed_limit' and the verdict.
    A cut below drawn has two signatures when both proposer and reviewer ask for one, so it keeps harsh_ok."""
    d = {**d, "proposed_limit": d["limit"], "proposed_by": d.get("source", "model")}
    if r is None:
        d["review"] = {"verdict": "not reviewed", "why": "no change and not red" if "review_skipped" in d
                       else "reviewer unavailable; code checks only"}
        d.pop("review_skipped", None)
        return d
    if r["verdict"] == "reject":
        d.update(limit=old, harsh_ok=False)
    elif r["verdict"] == "amend" and r["limit"] is not None:
        below = drawn is not None and r["limit"] < drawn
        both = below and (bool(d.get("harsh_ok")) or d["proposed_limit"] < drawn)
        d.update(limit=r["limit"], harsh_ok=r["harsh_ok"] or both)
    if r.get("outlook_pct") is not None:
        d["outlook_pct"] = r["outlook_pct"]
    d["review"] = {k: v for k, v in r.items() if v is not None}
    return d


def portfolio_order(book: dict, decisions: dict[str, dict]) -> list[str]:
    """The portfolio manager: cuts first (largest first, they free the most room), then raises ranked by
    urgency (weeks over the limit, then suppliers waiting), then lowest outlook, then most evidence. The checks then give scarce funds and group room in that order."""
    def key(k: str) -> tuple:
        d, old = decisions[k], book[k]["limit"]
        change = d["limit"] - old
        if change <= 0:
            return (0, change, 0, 0, 0)
        return (1, -num(d.get("urgency"), 0), num(d.get("outlook_pct"), 50), -len(d.get("evidence") or []), change)
    return sorted(book, key=key)


def visit_guard(chosen: list[tuple[str, str]], visited: dict[str, list[str]], week: int,
                bands: dict[str, str], rank: list[str]) -> list[tuple[str, str]]:
    """Workout owns visits: a red borrower visited in both of the last two weeks adds little new evidence,
    so the visit goes to the next borrower the desk knows least about."""
    def recent(bid: str) -> int:
        return sum(1 for v in visited.get(bid, []) if v.split(":")[0] in (f"w{week - 1}", f"w{week - 2}"))
    keep = [(b, w) for b, w in chosen if not (bands.get(b) == "red" and recent(b) >= 2)]
    for bid in rank:
        if len(keep) >= 2:
            break
        if bid not in {b for b, _ in keep} and recent(bid) == 0:
            keep.append((bid, f"code: least recent evidence ({bands.get(bid)})"))
    return keep[:2]


SYSTEM_WORKOUT = SYSTEM_WORKOUT + "\n" + __import__("desk.policy", fromlist=["CASE_LESSONS"]).CASE_LESSONS
SYSTEM_REVIEW = SYSTEM_REVIEW + "\n" + __import__("desk.policy", fromlist=["CASE_LESSONS"]).CASE_LESSONS

