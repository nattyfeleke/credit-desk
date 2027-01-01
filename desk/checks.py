"""The desk's hard limits, checked in code outside the model, before every credit_set_limit.

check_move() takes one proposed limit and the whole book and returns the limit that may be set,
a status (applied | corrected | blocked) and one entry per check:

  sane        a whole number, not negative
  move_size   one move changes a limit by at most max_move of the old limit (handbook, else 25%)
  harsh       a harsh step (below drawn and >3% under the old limit) needs harsh_ok from the
              decision AND at least two records behind it; otherwise it is softened
  single_cap  the central bank's limit for one borrower (NBE SBB/87), on exposure
  group_cap   the same limit for a connected group, counted together
  funds       the desk's funds for the quarter, on total exposure

Exposure = max(limit, drawn) (the brief's rule). A cut lowers exposure, so the caps never stop a
cut; they only cut an increase back. An increase cut back to the old limit is "blocked".
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from desk.records import exposure, is_harsh


@dataclass
class Caps:
    funds: float
    single_cap: float | None = None
    group_cap: float | None = None
    max_move: float = 0.25
    free: float | None = None   # the desk's own unallocated funds (it counts stopped borrowers' drawn for 12 weeks)


def check_move(bid: str, proposed: float, book: dict[str, dict], caps: Caps, *,
               harsh_ok: bool = False, evidence_count: int = 0) -> tuple[int, str, list[dict]]:
    b = book[bid]
    old, drawn = float(b["limit"]), float(b["drawn"])
    checks: list[dict] = []
    status = "applied"

    def note(name: str, ok: bool, detail: str) -> None:
        nonlocal status
        checks.append({"name": name, "ok": ok, "detail": detail})
        if not ok and status == "applied":
            status = "corrected"

    new = round(max(0.0, float(proposed)))
    note("sane", new == round(float(proposed)), f"{new}" if new == round(float(proposed)) else
         f"asked {proposed} is negative; set to 0")

    lo, hi = round(old * (1 - caps.max_move)), round(old * (1 + caps.max_move))
    if lo > new >= math.ceil(drawn):
        # unused room handed back is not a harsh step and the handbook sets no size for a move: cut it at once
        # (practice run 01a2d076: a borrower that repaid kept 8,000 unused for weeks, 25% a week, while the
        # desk was over its funds and three borrowers sat at their limits)
        note("move_size", True, f"cut to {new}, not under drawn {drawn:.0f}: unused room back at once")
    elif new > hi or new < lo:
        clipped = min(max(new, lo), hi)
        note("move_size", False, f"asked {new} is more than {caps.max_move:.0%} from {old:.0f}; cut to {clipped}")
        new = clipped
    else:
        note("move_size", True, f"within {caps.max_move:.0%} of {old:.0f}")

    if is_harsh(old, new, drawn):
        if harsh_ok and evidence_count >= 2:
            note("harsh", True, f"harsh step to {new} (drawn {drawn:.0f}) backed by {evidence_count} records")
        else:
            # the nearest limit that is not harsh and frees funds: down to drawn, never below it. A borrower
            # already at or over its limit is held: a cut under drawn frees nothing (exposure = max(limit, drawn))
            # and keeps it over the limit, and five weeks over the limit stops it trading.
            soft = math.ceil(drawn) if drawn < old else math.ceil(old)
            note("harsh", False, f"{new} is below drawn {drawn:.0f} and >3% under {old:.0f} without two records "
                                 f"and harsh_ok; softened to {soft}")
            new = soft
    else:
        note("harsh", True, "not a harsh step")

    def others(pred) -> float:
        return sum(exposure(x["limit"], x["drawn"]) for k, x in book.items() if k != bid and pred(x))

    cur_exp = exposure(old, drawn)

    def cap_to(limit_total: float, base: float, name: str, label: str) -> None:
        nonlocal new
        new_exp = exposure(new, drawn)
        if new_exp <= cur_exp or base + new_exp <= limit_total:
            note(name, True, f"{label} {base + new_exp:.0f} of {limit_total:.0f}")
            return
        room = max(cur_exp, limit_total - base)       # never forces a cut, only trims the increase
        allowed = round(max(old, room) if room >= drawn else old)
        allowed = min(allowed, new)
        note(name, False, f"{label} would be {base + new_exp:.0f}, limit {limit_total:.0f}; cut to {allowed}")
        new = allowed

    if caps.single_cap:
        cap_to(caps.single_cap, 0.0, "single_cap", f"{bid} exposure")
    group = b.get("group")
    if caps.group_cap and group:
        cap_to(caps.group_cap, others(lambda x: x.get("group") == group), "group_cap", f"group {group}")
    cap_to(caps.funds, others(lambda x: True), "funds", "desk exposure")
    if caps.free is not None and exposure(new, drawn) > cur_exp:
        free = caps.free
        if free <= 0:
            note("unallocated", False, f"the desk reports {free:.0f} unallocated: while it is over its funds no "
                                       f"limit can be raised; held at {old:.0f}")
            new = round(old)
        elif exposure(new, drawn) - cur_exp > free:
            allowed = max(round(old), math.floor(cur_exp + free))
            note("unallocated", False, f"raise needs {exposure(new, drawn) - cur_exp:.0f} but the desk has only "
                                       f"{free:.0f} unallocated; cut to {allowed}")
            new = min(new, allowed)
        else:
            note("unallocated", True, f"{free:.0f} unallocated")

    if status == "corrected" and new == round(old) and round(float(proposed)) > old:
        status = "blocked"
    return int(new), status, checks


def total_exposure(book: dict[str, dict]) -> float:
    return sum(exposure(x["limit"], x["drawn"]) for x in book.values())


def group_exposure(book: dict[str, dict]) -> dict[str, float]:
    out: dict[str, float] = {}
    for x in book.values():
        if x.get("group"):
            out[x["group"]] = out.get(x["group"], 0.0) + exposure(x["limit"], x["drawn"])
    return out
