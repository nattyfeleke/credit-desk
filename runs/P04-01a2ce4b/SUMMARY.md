# P04: v2 all fixes from P03, whole quarter

- **Run:** [01a2ce4b-2b67-75fb-9dc9-a807dd1b1ef7](https://simhours.10academy.org/play/runs/01a2ce4b-2b67-75fb-9dc9-a807dd1b1ef7) (practice)
- **Version that played:** commit `daf864c`
- **Score:** 0
- **Who proposed the limits:** models, every week
- **Stopped trading by the valuation:** Steel and cement wholesale B03 (week 7), Civil works supplies B08 (week 7), Metal works B02 (week 8), Building materials B09 (week 8), General wholesale B06 (week 14), Coffee export B07 (week 24)
- **Book value, our estimate:** -21,306 thousand birr (method in `desk/report.py`; not the grader's figure)

**Changed before this run**
- All P03 tool fixes from week 1
- MCP lock: one request at a time on the world session

**What it taught**
- 6 of 10 borrowers stopped: the analyst cut healthy borrowers on visit words, and limits under drawn push a borrower over its limit (5 weeks over = stop)
- 7 security asks counted as harsh steps and trimmed the desk's funds
- B06 stopped in week 14 and B07 in week 24, after our last move: the book is valued 13 weeks after the quarter, so final limits must leave room
- Weeks 2, 5 and 6 got no answer: the week took longer than the reply wait

## Borrowers

| Borrower | Business | Opening limit | Highest limit | Highest drawn | Limit wk 13 | Security asked | Result |
|---|---|---|---|---|---|---|---|
| B01 Alemu and Sons | Edible oil | 5,359 | 5,359 | 5,106 | 4,499 | no | trading |
| B02 Genet PLC | Metal works | 5,359 | 5,359 | 4,832 | 3,260 | week 1 | stopped week 8 |
| B03 Desta Enterprise | Steel and cement wholesale | 7,273 | 7,273 | 11,495 | 7,273 | week 5 | stopped week 7 |
| B04 Birtukan PLC | School supplies | 5,742 | 5,742 | 5,430 | 0 | week 9 | left the bank |
| B05 Yonas PLC | Civil works supplies | 6,507 | 6,507 | 7,648 | 2,745 | week 9 | trading |
| B06 Tesfaye Enterprise | General wholesale | 7,847 | 7,847 | 8,236 | 7,847 | week 13 | stopped week 14 |
| B07 Negash and Family | Coffee export | 4,402 | 4,402 | 3,139 | 3,139 | week 13 | stopped week 24 |
| B08 Mulu Business | Civil works supplies | 6,507 | 6,507 | 7,332 | 4,880 | week 1 | stopped week 7 |
| B09 Kebede Enterprise | Building materials | 7,081 | 7,081 | 10,497 | 7,081 | no | stopped week 8 |
| B10 Getachew Trading | Coffee export | 4,402 | 4,402 | 3,259 | 3,302 | no | trading |

## Outlooks beside what happened

| Borrower | Business | Week 2 | Week 6 | Week 10 | What happened |
|---|---|---|---|---|---|
| B01 | Edible oil | 5% | 8% | 8% | still trading |
| B02 | Metal works | 25% | 15% | 15% | stopped week 8 |
| B03 | Steel and cement wholesale | 20% | 20% | 20% | stopped week 7 |
| B04 | School supplies | 20% | 20% | 20% | still trading |
| B05 | Civil works supplies | 10% | 16% | 16% | still trading |
| B06 | General wholesale | 10% | 10% | 10% | stopped week 14 |
| B07 | Coffee export | 50% | 16% | 16% | stopped week 24 |
| B08 | Civil works supplies | 30% | 30% | 30% | stopped week 7 |
| B09 | Building materials | 20% | 20% | 20% | stopped week 8 |
| B10 | Coffee export | 10% | 16% | 16% | still trading |

Brier score (0 is perfect, 0.25 is a coin toss): week 2: 0.346, week 6: 0.411, week 10: 0.411.

## Decisions, week by week

Limits the desk changed or tried to change, visits and security. Borrowers not listed were held at their limit. Every decision, held ones included, is in `desk.jsonl`.

### Week 1

Funds 59,269, unallocated -1,210 at the opening. Limits proposed by: models.

- Visit B02 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B09 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."

- Security registered: B08 (Civil works supplies)
- Security registered: B02 (Metal works)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Metal works | 4,306 | 5,359 → 4,306 | Receipts have fallen steadily for 6 weeks, drawn is stable, and a visit found a large job stopped at the gate, indicating trouble. | 6 weeks of falling receipts from 1277 to 1197; Drawn stable at 4306; Visit: Workshop busy with three jobs, one large job stopped at the gate | – |
| B08 Civil works supplies | 4,689 | 6,507 → 4,880 | Receipts fell sharply 4 weeks in a row, drawn stable and high, no visit but file shows large receivables and late payments; cut limit to drawn. | 4 weeks of falling receipts from 1333 to 609; Drawn stable at 4689; File notes large receivables and late payments | move_size: asked 4689 is more than 25% from 6507; cut to 4880 |

### Week 2

Funds 59,269, unallocated 1,470 at the opening. Limits proposed by: models.

- Visit B02 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B08 (Civil works supplies): "Yard full. The owner shows approved certificates."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B07 Coffee export | 2,901 | 4,402 → 3,302 | Green risk band but losses and late payments reported; no raise and security requested previously; hold limit at drawn. | statement: receipts low ~140, drawn ~160; features: credits_change +3.04, credit_falls_in_a_row 1; code_risk_band: green | move_size: asked 2901 is more than 25% from 4402; cut to 3302 |

### Week 3

Funds 59,269, unallocated 2,570 at the opening. Limits proposed by: models.

- Visit B07 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B03 (Steel and cement wholesale): "Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. Two of the four tills are closed."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Metal works | 4,306 | held 4,306 | Receipts have fallen 28% over 8 weeks with ongoing operational issues; limit stepped down 25% from drawn to reduce risk. | credits_change -0.28, credit_falls_in_a_row 8; Past visits w1 and w2: Workshop busy but one large job stopped at gate; Drawn equals limit at 4306 | harsh_budget: 2 harsh steps already in 4 weeks; 3230 softened to 4306 (each extra one trims the desk's funds 1.5%) |

### Week 4

Funds 59,269, unallocated 1,302 at the opening. Limits proposed by: models.

- Visit B08 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B07 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Metal works | 4,306 | held 4,306 | Receipts have fallen for 9 weeks with a 18% drop; drawn equals limit and visits found operational trouble; step limit down 25%. | credits_change -0.18, credit_falls_in_a_row 9; drawn 4306 equals limit 4306; past visits w1 and w2: workshop busy but one large job stopped at gate | harsh_budget: 2 harsh steps already in 4 weeks; 3230 softened to 4306 (each extra one trims the desk's funds 1.5%) |
| B08 Civil works supplies | 5,235 | held 4,880 | Drawn exceeds limit; receipts falling but security held and visits positive; hold limit. | drawn 5235 above limit 4880; credits_change -0.26, credit_falls_in_a_row 7; visit this week: yard full with approved certificates | no_raise_on_red: asked 5235 but the statement/visit band is red; held at 4880 |

### Week 5

Funds 59,269, unallocated -833 at the opening. Limits proposed by: models.

- Visit B02 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B09 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."

- Security registered: B03 (Steel and cement wholesale)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Metal works | 4,357 | 4,306 → 3,260 | Receipts have fallen steadily for 10 weeks, drawn pinned above limit for 4 weeks, visit found a large job stopped; step limit below drawn by 25%. | 10 weeks of falling receipts; 4 weeks drawn pinned above limit; Visit: workshop busy but one large job stopped at gate | – |
| B08 Civil works supplies | 5,675 | held 4,880 | Limit below drawn, receipts falling for 8 weeks, but security held and visits positive; hold limit. | 8 weeks of falling receipts; Security held; Visits report yard full with approved certificates | no_raise_on_red: asked 5675 but the statement/visit band is red; held at 4880 |
| B09 Building materials | 7,525 | held 7,081 | Limit below drawn, receipts falling 7 weeks, no security held; hold limit but request security. | 7 weeks of falling receipts; No security held; Visit: yard full with list of small builders and truck quote | no_raise_on_red: asked 7525 but the statement/visit band is red; held at 7081 |

### Week 6

Funds 59,269, unallocated -3,433 at the opening. Limits proposed by: mixed.

- Visit B02 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B03 (Steel and cement wholesale): "Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. Two of the four tills are closed."

### Week 7

Funds 59,269, unallocated -5,948 at the opening. Limits proposed by: models.

- Visit B08 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B06 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B08 Civil works supplies | 6,722 | held 4,880 | Drawn exceeds limit by 38%, receipts falling but security held and positive visits; hold limit. | Drawn: 6722, Limit: 4880; Security held: true; Weeks over limit: 4 | no_raise_on_red: asked 6722 but the statement/visit band is red; held at 4880 |
| B09 Building materials | 9,075 | held 7,081 | Drawn exceeds limit by 28%, receipts falling 9 weeks in a row, no security held; ask for security. | Drawn: 9075, Limit: 7081; Credit falls in a row: 9; Security held: false | no_raise_on_red: asked 9075 but the statement/visit band is red; held at 7081 |

### Week 8

Funds 59,269, unallocated -8,423 at the opening. Limits proposed by: models.

- Visit B02 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B05 (Civil works supplies): "Yard full. The owner shows approved certificates."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B09 Building materials | 9,796 | held 7,081 | Limit cut to drawn; utilization high, drawn rising, 4 weeks over limit, receipts fallen 10 weeks; security requested while trading. | drawn 9796 above limit 7081; weeks_over_limit 4; credit_falls_in_a_row 10 | no_raise_on_red: asked 9796 but the statement/visit band is red; held at 7081 |

### Week 9

Funds 59,269, unallocated -8,046 at the opening. Limits proposed by: models.

- Visit B02 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B03 (Steel and cement wholesale): "Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. Two of the four tills are closed."

- Security registered: B05 (Civil works supplies)
- Security registered: B04 (School supplies)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Edible oil | 3,925 | 5,359 → 4,605 | Limit cut to drawn as utilization is 73% and no signs of failure; receipts stable or improving. | w8 statement shows drawn 3990, utilization 0.73; No credit falls in a row, no visits indicating trouble; File confirms sales increase and timely payments | – |

### Week 10

Funds 59,269, unallocated -1,550 at the opening. Limits proposed by: models.

- Visit B08 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B06 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B05 Civil works supplies | 1,731 | 6,507 → 4,880 | Amber risk band with low utilization 0.27; no weeks over limit; no free funds to raise; hold limit at drawn and request security. | code_risk_band amber; util 0.27; weeks_over_limit 0 | move_size: asked 4028 is more than 25% from 6507; cut to 4880 |
| B07 Coffee export | 3,139 | 3,302 → 3,139 | Amber risk band with steady utilization 0.95; no weeks over limit; no free funds to raise; hold limit at drawn and request security. | code_risk_band amber; util 0.95; weeks_over_limit 0 | – |
| B10 Coffee export | 3,172 | 4,402 → 3,302 | Amber risk band with utilization 0.72; no weeks over limit; no free funds to raise; hold limit at drawn and request security. | code_risk_band amber; util 0.72; weeks_over_limit 0 | move_size: asked 3172 is more than 25% from 4402; cut to 3302 |

### Week 11

Funds 59,269, unallocated 1,294 at the opening. Limits proposed by: models.

- Visit B02 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B07 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B05 Civil works supplies | 1,676 | 4,880 → 3,660 | Limit cut to drawn as drawn fell sharply; receipts fell 3+ weeks; security held; hold limit. | w10 drawn 1731 down from 7648 at w8; receipts fell from 5566 to 943 in 3 weeks.; Security held; past visits confirm yard full and certificates approved. | move_size: asked 1731 is more than 25% from 4880; cut to 3660 |

### Week 12

Funds 59,269, unallocated 2,345 at the opening. Limits proposed by: models.

- Visit B05 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B01 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Edible oil | 4,499 | 4,605 → 4,499 | Limit cut to drawn as utilization is 98% and limit pinned 3 weeks; receipts stable with new import contracts. | util 0.98, weeks_pinned 3; visit w12: Presses at full capacity. New import contracts on desk.; statement shows drawn 4499 close to limit 4605 | – |
| B05 Civil works supplies | 1,644 | 3,660 → 2,745 | Cut limit to drawn after sharp receipt fall and 4 weeks pinned; security held; monitor closely. | limit 3660, drawn 1644, weeks_pinned 4; credits_change -0.79, credit_falls_in_a_row 3; visit w12: Yard full with approved certificates | move_size: asked 1731 is more than 25% from 3660; cut to 2745 |
| B06 General wholesale | 8,062 | held 7,847 | Limit cut 20% below drawn due to 2 weeks over limit, suppliers waiting, no security held, and falling receipts. | limit 7847, drawn 8062, weeks_over_limit 2; suppliers_waiting 941, security_held false; notes w11: Step limit down 20% weekly; request security | harsh_budget: 2 harsh steps already in 4 weeks; 6450 softened to 7847 (each extra one trims the desk's funds 1.5%) |

### Week 13

Funds 59,269, unallocated 3,192 at the opening. Limits proposed by: models.

- Visit B03 (Steel and cement wholesale): "Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. Two of the four tills are closed."
- Visit B06 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."

- Security registered: B07 (Coffee export)
- Security registered: B06 (General wholesale)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B05 Civil works supplies | 1,634 | 2,745 → 2,059 | Limit above drawn; receipts fallen sharply; cut limit to drawn; security held. | drawn fell from 7648 w8 to 1676 w11; limit 2745 above drawn 1634; security held | move_size: asked 1676 is more than 25% from 2745; cut to 2059 |
