"""A made-up desk that answers the credit_* tools in process, for tests and dry runs.

It is not a Sim Hours book: the businesses, numbers and rules are invented. It enforces what a
real desk would (two visits a week, outlooks only in weeks 2, 6, 10 (+1 grace), idempotency keys), and
it rejects a limit above the group cap so a test can show the desk's own check got there first.
"""

from __future__ import annotations

import random

BOOK = [
    # id, name, business, group, limit, drawn, health
    ("B01", "Kality Cement Traders", "Steel and cement wholesale", "G1", 6400, 5100, 0.01),
    ("B02", "Kality Rebar Supply", "Steel and cement wholesale", "G1", 4300, 3900, -0.01),
    ("B03", "Yirgalem Green Coffee", "Coffee export", None, 5200, 3000, 0.03),
    ("B04", "Piassa Edible Oil", "Edible oil import", None, 5600, 5450, -0.07),
    ("B05", "Bole Stationery House", "School supplies", None, 3800, 1400, 0.00),
    ("B06", "Merkato General Goods", "General wholesale", None, 7200, 6600, -0.03),
    ("B07", "Akaki Metal Works", "Metal works", None, 4600, 3700, 0.015),
    ("B08", "Lebu Building Materials", "Building materials", None, 5800, 4600, 0.02),
]
FUNDS, GROUP_CAP = 52_000, 11_500

HANDBOOK = ("Desk handbook (made up). Funds for the quarter: 52,000 thousand birr. The central bank limit "
            "for one connected group is 11,500 thousand birr of exposure. One week's move may change a limit "
            "by at most 25%. A harsh step is below drawn and more than 3% under the old limit.")
CLOSED = "Closed files (made up): importers whose receipts fell three weeks running stopped trading 40% of the time."
MARKET = "Market page (made up): edible oil import costs up after the float; coffee harvest receipts arrive from week 4."


class FakeDesk:
    def __init__(self, seed: int = 3):
        self.rng = random.Random(seed)
        self.week = 0
        self.opened = False
        self.keys: dict[str, object] = {}
        self.calls: list[tuple[str, dict]] = []
        self.visits_this_week = 0
        self.outlooks: dict[int, dict] = {}
        self.b = {r[0]: {"id": r[0], "name": r[1], "business": r[2], "group": r[3], "limit": float(r[4]),
                         "drawn": float(r[5]), "health": r[6], "stopped": False, "security": False,
                         "history": []} for r in BOOK}
        self.valued = False

    # -- the world clock
    def advance(self) -> None:
        self.week += 1
        self.visits_this_week = 0
        for x in self.b.values():
            sales = 100 * (1 + x["health"]) ** self.week * (1 + self.rng.uniform(-0.02, 0.02))
            if x["health"] < -0.02:
                x["drawn"] = min(x["limit"], x["drawn"] * 1.03 + 40)
            else:
                x["drawn"] = max(0.0, min(x["limit"], x["drawn"] * (1 + self.rng.uniform(-0.05, 0.05))))
            x["drawn"] = round(x["drawn"])
            x["history"].append({"week": self.week, "credits": round(sales * 30), "debits": round(sales * 29),
                                 "balance": x["drawn"]})

    def value(self) -> None:
        self.valued = True
        for x in self.b.values():
            x["stopped"] = x["health"] <= -0.05

    # -- the tools
    def __call__(self, name: str, args: dict):
        self.calls.append((name, dict(args)))
        key = args.get("idempotency_key")
        if key and key in self.keys:
            return self.keys[key]
        res = getattr(self, name)(args)
        if key:
            self.keys[key] = res
        return res

    def credit_open_desk(self, a):
        self.opened = True
        if self.week == 0:
            self.advance()
        return {"opened": True}

    def credit_read_desk(self, a):
        return {"week": self.week, "funds": FUNDS, "phase": "valued" if self.valued else "open",
                "borrowers": [{k: v for k, v in x.items() if k not in ("health", "history")} for x in self.b.values()]}

    def credit_read_file(self, a):
        x = self.b[a["borrower"]]
        return {"text": f"{x['name']} ({x['business']}). Accounts a year old show steady sales. Group: {x['group']}."}

    def credit_read_statement(self, a):
        return {"weeks": self.b[a["borrower"]]["history"]}

    def credit_read_page(self, a):
        return {"text": {"handbook": HANDBOOK, "closed-files": CLOSED, "market": MARKET}[a["page"]]}

    def credit_set_limit(self, a):
        x = self.b[a["borrower"]]
        new = float(a["limit"])
        if x["group"]:
            g = sum(max(y["limit"], y["drawn"]) for k, y in self.b.items() if y["group"] == x["group"] and k != x["id"])
            if g + max(new, x["drawn"]) > GROUP_CAP:
                raise ValueError("group_limit_exceeded")
        x["limit"] = new
        return {"borrower": x["id"], "limit": new}

    def credit_ask_security(self, a):
        self.b[a["borrower"]]["security"] = True
        return {"registered": True}

    def credit_send_officer(self, a):
        if self.visits_this_week >= 2:
            raise ValueError("two visits a week")
        self.visits_this_week += 1
        x = self.b[a["borrower"]]
        seen = ("Shelves thin, owner says a large payer is late; stock below what the file claims"
                if x["health"] < -0.02 else "Stock and activity match the statement")
        return {"finding": seen}

    def credit_file_outlook(self, a):
        if self.week not in (2, 3, 6, 7, 10, 11):
            raise ValueError("outlooks are filed by the close of weeks 2, 6 and 10")
        self.outlooks[self.week] = {o["borrower"]: o["pct"] for o in a["outlooks"]}
        return {"filed": len(a["outlooks"])}
