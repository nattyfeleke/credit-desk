# G03: Graded run 3: building materials held and secured from week 1

- **Run:** [01a2d4ac-d768-7662-b102-7f55bf18c483](https://simhours.10academy.org/play/runs/01a2d4ac-d768-7662-b102-7f55bf18c483) (graded)
- **Version that played:** commit `5ea94b9`
- **Score:** 0
- **Who proposed the limits:** plain-code rules, every week (no model answered)
- **Stopped trading by the valuation:** Building materials B06 (week 7), General wholesale B09 (week 7), Civil works supplies B07 (week 9), Steel and cement wholesale B02 (week 14)
- **Book value, our estimate:** -9,722 thousand birr (method in `desk/report.py`; not the grader's figure)

**Changed before this run**
- A file that says the main customer has slowed down is a warning from week 1: no new money, security registered
- Security goes first to the borrowers nearest their limit
- No cut of a healthy limit that is 75% used

**What it taught**
- 0, with a busy steel yard and both contractors' certificates approved: the first live test of the steel room
- The steel wholesaler lasted the quarter (with a busy yard it had stopped in weeks 8-9 before) and then stopped in week 14, after its largest buyer had stopped
- A contractor with approved certificates was held at its opening limit, as in earlier runs. In those runs the bureau's payment showed by week 9; here it showed in week 11, and the contractor stopped in week 9
- Every raise it asked for from week 6 was refused, because the desk was over its funds. The margin had to be made in weeks 1-3
- No model answered all quarter: the plain-code rules made every proposal

## Borrowers

| Borrower | Business | Opening limit | Highest limit | Highest drawn | Limit wk 13 | Security asked | Result |
|---|---|---|---|---|---|---|---|
| B01 Zewdu Trading | School supplies | 5,844 | 5,844 | 5,436 | 4,229 | no | trading |
| B02 Tesfaye Enterprise | Steel and cement wholesale | 7,402 | 9,400 | 10,284 | 9,400 | no | stopped week 14 |
| B03 Haile Brothers | Metal works | 5,454 | 5,454 | 5,454 | 5,454 | no | trading |
| B04 Desta Enterprise | Edible oil | 5,454 | 5,454 | 5,224 | 5,425 | no | trading |
| B05 Yonas PLC | Coffee export | 4,480 | 4,480 | 3,299 | 3,945 | no | trading |
| B06 Lemlem PLC | Building materials | 7,207 | 7,207 | 9,309 | 6,136 | week 1 | stopped week 7 |
| B07 Genet PLC | Civil works supplies | 6,623 | 6,623 | 9,694 | 6,623 | no | stopped week 9 |
| B08 Birtukan PLC | Coffee export | 4,480 | 4,480 | 3,303 | 3,945 | no | trading |
| B09 Negash and Family | General wholesale | 7,986 | 7,986 | 8,818 | 7,305 | week 1 | stopped week 7 |
| B10 Alemu and Sons | Civil works supplies | 6,623 | 6,623 | 8,850 | 6,623 | no | trading |

## Outlooks beside what happened

| Borrower | Business | Week 2 | Week 6 | Week 10 | What happened |
|---|---|---|---|---|---|
| B01 | School supplies | 15% | 15% | 8% | still trading |
| B02 | Steel and cement wholesale | 8% | 8% | 25% | stopped week 14 |
| B03 | Metal works | 15% | 15% | 15% | still trading |
| B04 | Edible oil | 8% | 8% | 8% | still trading |
| B05 | Coffee export | 8% | 8% | 15% | still trading |
| B06 | Building materials | 90% | 90% | 95% | stopped week 7 |
| B07 | Civil works supplies | 10% | 10% | 95% | stopped week 9 |
| B08 | Coffee export | 8% | 8% | 8% | still trading |
| B09 | General wholesale | 90% | 90% | 95% | stopped week 7 |
| B10 | Civil works supplies | 10% | 8% | 92% | still trading |

Brier score (0 is perfect, 0.25 is a coin toss): week 2: 0.175, week 6: 0.175, week 10: 0.148.

## Decisions, week by week

Limits the desk changed or tried to change, visits and security. Borrowers not listed were held at their limit. Every decision, held ones included, is in `desk.jsonl`.

### Week 1

Funds 60,321, unallocated -1,232 at the opening. Limits proposed by: code.

- Visit B09 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."
- Visit B02 (Steel and cement wholesale): "Yard busy. The clerk keeps a list of builders and contractors who buy on three weeks' credit."

- Security registered: B06 (Building materials)
- Security registered: B09 (General wholesale)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 1,266 | 5,844 → 5,436 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.05, util 22%, swing 0% | free_funds: raises need 2666 but only -1232 is free: unused room trimmed 5844 -> 5436 (uses 22%) |
| B02 Steel and cement wholesale | 6,136 | 7,402 → 9,252 | Steady; no change needed | statement: credits change -0.01, util 83%, swing 0%; visit: Yard busy. The clerk keeps a list of builders and contractors who buy on three weeks' credit. | seller_room: busy shop that sells on credit to borrowers here: room for 2 weeks of their deliveries, 7402 toward 10068, before the desk runs out of funds (1590 to ; move_size: asked 10068 is more than 25% from 7402; cut to 9252 |
| B04 Edible oil | 4,772 | held 5,454 | Steady; no change needed | statement: credits change -0.01, util 87%, swing 0% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 221 / purchase lot 323, rated green: rais |
| B05 Coffee export | 2,922 | 4,480 → 3,945 | Steady; no change needed | statement: credits change -0.03, util 65%, swing 0% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 9114 / purchase lot 1859, rated green: ra; seller_room: room moved to B02, a healthy supplier whose buyers pay late: 4480 -> 3945 |
| B06 Building materials | 6,136 | 7,207 → 6,136 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change -0.08, util 85%, swing 0%; visit: (earlier visit, its file: main customer has slowed down) | red_freeze: rated red (its file: main customer has slowed down): no new money, limit 6847 -> drawn 6136; the room goes back to the desk |
| B07 Civil works supplies | 4,772 | held 6,623 | Warning signs in the statement; trim the unused part, keep what is drawn | statement: credits change -0.54, util 72%, swing 0% | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 10267; asked 6292 -> 6623 |
| B08 Coffee export | 2,922 | 4,480 → 3,945 | Steady; no change needed | statement: credits change 2.88, util 65%, swing 0% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 9045 / purchase lot 1834, rated green: ra; seller_room: room moved to B02, a healthy supplier whose buyers pay late: 4480 -> 3945 |
| B09 General wholesale | 7,305 | 7,986 → 7,305 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change 0.0, util 91%, swing 0%; visit: Shop open and tidy. Fewer cartons than the stock list. | red_freeze: rated red (week 1: Shop open and tidy. Fewer cartons than the stock list.): no new money, limit 7587 -> drawn 7305; the room goes back to the desk |
| B10 Civil works supplies | 4,480 | held 6,623 | Warning signs in the statement; trim the unused part, keep what is drawn | statement: credits change -0.52, util 68%, swing 0% | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 9918; asked 6292 -> 6623 |

### Week 2

Funds 60,321, unallocated 148 at the opening. Limits proposed by: code.

- Visit B07 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B10 (Civil works supplies): "Yard full. The owner shows approved certificates."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 1,296 | held 5,436 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.03, util 24%, swing 0% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 3768 / purchase lot 0, rated amber: rais |
| B02 Steel and cement wholesale | 6,441 | 9,252 → 9,400 | Steady; no change needed | statement: credits change -0.03, util 70%, swing 0% | seller_room: busy shop that sells on credit to borrowers here: room for 2 weeks of their deliveries, 9252 toward 10068, before the desk runs out of funds (148 to m; funds: desk exposure would be 60989, limit 60321; cut to 9400 |
| B04 Edible oil | 5,068 | held 5,454 | Steady; no change needed | statement: credits change -0.05, util 93%, swing 0% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 296 a week / last year's rise over the same weeks 0 / purchase lot 323, rated green: rais |
| B05 Coffee export | 2,962 | held 3,945 | Steady; no change needed | statement: credits change 0.02, util 75%, swing 0% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 40 a week / last year's rise over the same weeks 10826 / purchase lot 1859, rated green:  |
| B07 Civil works supplies | 5,429 | held 6,623 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change -0.42, util 82%, swing 0%; visit: Yard full. The owner shows approved certificates. | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 10267; asked 6292 -> 6623 |
| B08 Coffee export | 2,951 | held 3,945 | Steady; no change needed | statement: credits change 3.05, util 75%, swing 0% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 29 a week / last year's rise over the same weeks 10756 / purchase lot 1834, rated green:  |
| B10 Civil works supplies | 5,043 | held 6,623 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change -0.35, util 76%, swing 0%; visit: Yard full. The owner shows approved certificates. | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 9918; asked 6292 -> 6623 |

### Week 3

Funds 60,321, unallocated 0 at the opening. Limits proposed by: code.

- Visit B04 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B03 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 1,307 | held 5,436 | Steady; no change needed | statement: credits change 0.01, util 24%, swing 1% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 20 a week / last year's rise over the same weeks 3757 / purchase lot 0, rated green: rais |
| B02 Steel and cement wholesale | 6,948 | held 9,400 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.09, util 74%, swing 3% | seller_room: busy shop that sells on credit to borrowers here: room for 2 weeks of their deliveries, 9400 toward 10068, before the desk runs out of funds (0 to mov; funds: desk exposure would be 60989, limit 60321; cut to 9400 |
| B04 Edible oil | 5,224 | held 5,454 | Steady; no change needed | statement: credits change -0.0, util 96%, swing 5%; visit: Presses at full capacity. New import contracts are on the desk, for arrival from next month. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 226 a week / last year's rise over the same weeks 0 / purchase lot 323, rated green: rais |
| B05 Coffee export | 2,989 | held 3,945 | Steady; no change needed | statement: credits change 0.01, util 76%, swing 1% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 10815 / purchase lot 1859, rated green:  |
| B07 Civil works supplies | 6,064 | held 6,623 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.16, util 92%, swing 10% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 646 a week / last year's rise over the same weeks 3166 / purchase lot 0, rated amber: rai |
| B08 Coffee export | 2,983 | held 3,945 | Warning signs in the statement; trim the unused part, keep what is drawn | statement: credits change -0.75, util 76%, swing 1% | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 17125; asked 3748 -> 3945 |
| B10 Civil works supplies | 5,624 | held 6,623 | Steady; no change needed | statement: credits change 0.0, util 85%, swing 9% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 572 a week / last year's rise over the same weeks 3246 / purchase lot 0, rated green: rai |

### Week 4

Funds 60,321, unallocated -706 at the opening. Limits proposed by: code.

- Visit B01 (School supplies): "Shop calm. The owner talks about the new school term."
- Visit B08 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 1,346 | held 5,436 | Steady; no change needed | statement: credits change 0.04, util 25%, swing 1%; visit: Shop calm. The owner talks about the new school term. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 27 a week / last year's rise over the same weeks 3718 / purchase lot 0, rated green: rais; funds: desk exposure would be 61162, limit 60321; cut to 5436 |
| B05 Coffee export | 3,016 | held 3,945 | Steady; no change needed | statement: credits change 0.02, util 76%, swing 2% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 31 a week / last year's rise over the same weeks 10820 / purchase lot 1859, rated green:  |
| B06 Building materials | 6,563 | held 6,136 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change -0.26, util 107%, swing 0%; visit: (earlier visit, its file: main customer has slowed down) | no_raise_on_red: asked 6563 but the statement/visit band is red; held at 6136 |
| B07 Civil works supplies | 6,623 | held 6,623 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.09, util 100%, swing 20% | feed_need: suppliers waiting 81.0 / weeks over limit 0.0 / drawn growing 617 a week / last year's rise over the same weeks 3155 / purchase lot 0, rated amber: ra; move_size: asked 10845 is more than 25% from 6623; cut to 8279; funds: desk exposure would be 62683, limit 60321; cut to 6623 |
| B08 Coffee export | 3,015 | held 3,945 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change -0.75, util 76%, swing 2%; visit: Washing station ready. The contract and the bank slip of the buyer's advance are in the office. | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 17125; asked 3748 -> 3945 |
| B09 General wholesale | 7,584 | held 7,305 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change -0.18, util 104%, swing 0%; visit: (earlier visit, week 1: Shop open and tidy. Fewer cartons than the stock list.) | no_raise_on_red: asked 7584 but the statement/visit band is red; held at 7305 |
| B10 Civil works supplies | 6,195 | held 6,623 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 94%, swing 17% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 572 a week / last year's rise over the same weeks 3250 / purchase lot 0, rated amber: rai; move_size: asked 10390 is more than 25% from 6623; cut to 8279; funds: desk exposure would be 62683, limit 60321; cut to 6623 |

### Week 5

Funds 60,321, unallocated -1,786 at the opening. Limits proposed by: code.

- Visit B02 (Steel and cement wholesale): "Yard busy. The clerk keeps a list of builders and contractors who buy on three weeks' credit."
- Visit B05 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 2,678 | held 5,436 | Mixed signs; hold the limit and watch the next statement | statement: credits change 0.01, util 49%, swing 1% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 353 a week / last year's rise over the same weeks 2386 / purchase lot 0, rated amber: rai; funds: desk exposure would be 62242, limit 60321; cut to 5436 |
| B05 Coffee export | 3,060 | held 3,945 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.03, util 78%, swing 2%; visit: Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 10795 / purchase lot 1859, rated amber:  |
| B06 Building materials | 7,202 | held 6,136 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change -0.27, util 117%, swing 7%; visit: (earlier visit, its file: main customer has slowed down) | no_raise_on_red: asked 7202 but the statement/visit band is red; held at 6136 |
| B07 Civil works supplies | 6,623 | held 6,623 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 100%, swing 28% | feed_need: suppliers waiting 727.0 / weeks over limit 0.0 / drawn growing 463 a week / last year's rise over the same weeks 3155 / purchase lot 0, rated amber: r; move_size: asked 11556 is more than 25% from 6623; cut to 8279; funds: desk exposure would be 63763, limit 60321; cut to 6623 |
| B08 Coffee export | 3,034 | held 3,945 | Steady; no change needed | statement: credits change 0.01, util 77%, swing 2% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 28 a week / last year's rise over the same weeks 10700 / purchase lot 1834, rated green:  |
| B09 General wholesale | 8,025 | held 7,305 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change -0.0, util 110%, swing 4%; visit: (earlier visit, week 1: Shop open and tidy. Fewer cartons than the stock list.) | no_raise_on_red: asked 8025 but the statement/visit band is red; held at 7305 |
| B10 Civil works supplies | 6,623 | held 6,623 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.03, util 100%, swing 26% | feed_need: suppliers waiting 159.0 / weeks over limit 0.0 / drawn growing 536 a week / last year's rise over the same weeks 2822 / purchase lot 0, rated amber: r; move_size: asked 10565 is more than 25% from 6623; cut to 8279; funds: desk exposure would be 63763, limit 60321; cut to 6623 |

### Week 6

Funds 60,321, unallocated -3,420 at the opening. Limits proposed by: code.

- Visit B07 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B10 (Civil works supplies): "Yard full. The owner shows approved certificates."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 4,132 | held 5,436 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 76%, swing 26% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 709 a week / last year's rise over the same weeks 932 / purchase lot 0, rated amber: rais; funds: desk exposure would be 63876, limit 60321; cut to 5436 |
| B03 Metal works | 5,000 | held 5,454 | Warning signs in the statement; trim the unused part, keep what is drawn | statement: credits change -0.1, util 92%, swing 9% | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5500; asked 5181 -> 5454 |
| B04 Edible oil | 4,713 | held 5,454 | Steady; no change needed | statement: credits change -0.01, util 86%, swing 21% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -89 a week / last year's rise over the same weeks 0 / purchase lot 323, rated green: rais; funds: desk exposure would be 63827, limit 60321; cut to 5454 |
| B05 Coffee export | 3,091 | held 3,945 | Steady; no change needed | statement: credits change -0.03, util 78%, swing 3% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 10784 / purchase lot 1859, rated green:  |
| B06 Building materials | 7,839 | held 6,136 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change -0.43, util 128%, swing 17%; visit: (earlier visit, its file: main customer has slowed down) | no_raise_on_red: asked 7839 but the statement/visit band is red; held at 6136 |
| B07 Civil works supplies | 7,204 | held 6,623 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 109%, swing 28%; visit: Yard full. The owner shows approved certificates. | feed_need: suppliers waiting 794.0 / weeks over limit 1.0 / drawn growing 444 a week / last year's rise over the same weeks 2574 / purchase lot 0, rated amber: r; move_size: asked 11630 is more than 25% from 6623; cut to 8279; funds: desk exposure would be 64816, limit 60321; cut to 7204; desk: the desk refused: over_the_desk_funds |
| B08 Coffee export | 3,069 | held 3,945 | Steady; no change needed | statement: credits change 0.01, util 78%, swing 3% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 10665 / purchase lot 1834, rated green:  |
| B09 General wholesale | 8,441 | held 7,305 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change 0.01, util 116%, swing 10%; visit: (earlier visit, week 1: Shop open and tidy. Fewer cartons than the stock list.) | no_raise_on_red: asked 8441 but the statement/visit band is red; held at 7305 |
| B10 Civil works supplies | 6,623 | held 6,623 | Steady; no change needed | statement: credits change -0.01, util 100%, swing 32%; visit: Yard full. The owner shows approved certificates. | feed_need: suppliers waiting 747.0 / weeks over limit 0.0 / drawn growing 395 a week / last year's rise over the same weeks 2822 / purchase lot 0, rated green: r; move_size: asked 11212 is more than 25% from 6623; cut to 8279; funds: desk exposure would be 65397, limit 60321; cut to 6623 |

### Week 7

Funds 60,321, unallocated -5,510 at the opening. Limits proposed by: code.

- Visit B04 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B03 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 5,436 | held 5,436 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 100%, swing 53% | feed_need: suppliers waiting 72.0 / weeks over limit 0.0 / drawn growing 1032 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 66454, limit 60321; cut to 5436 |
| B02 Steel and cement wholesale | 8,521 | held 9,400 | Receipts growing and the line swings with trade; one small step up | statement: credits change 0.05, util 91%, swing 23% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 393 a week / last year's rise over the same weeks 0 / purchase lot 0, rated green: raised; funds: desk exposure would be 67102, limit 60321; cut to 9400 |
| B04 Edible oil | 5,044 | held 5,454 | Steady; no change needed | statement: credits change -0.01, util 92%, swing 21%; visit: Presses at full capacity. New import contracts are on the desk, for arrival from next month. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -45 a week / last year's rise over the same weeks 0 / purchase lot 323, rated green: rais; funds: desk exposure would be 66281, limit 60321; cut to 5454 |
| B05 Coffee export | 3,122 | held 3,945 | Steady; no change needed | statement: credits change 0.02, util 79%, swing 4% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 33 a week / last year's rise over the same weeks 10731 / purchase lot 1859, rated green:  |
| B06 Building materials | 8,575 | held 6,136 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change -0.13, util 140%, swing 28%; visit: (earlier visit, its file: main customer has slowed down) | no_raise_on_red: asked 8575 but the statement/visit band is red; held at 6136 |
| B07 Civil works supplies | 7,823 | held 6,623 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 118%, swing 37% | feed_need: suppliers waiting 794.0 / weeks over limit 2.0 / drawn growing 440 a week / last year's rise over the same weeks 1413 / purchase lot 0, rated amber: r; move_size: asked 11033 is more than 25% from 6623; cut to 8279; funds: desk exposure would be 66287, limit 60321; cut to 7823; desk: the desk refused: over_the_desk_funds |
| B08 Coffee export | 3,104 | held 3,945 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.04, util 79%, swing 4% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 10611 / purchase lot 1834, rated amber:  |
| B09 General wholesale | 8,620 | held 7,305 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change 0.21, util 118%, swing 16%; visit: (earlier visit, week 1: Shop open and tidy. Fewer cartons than the stock list.) | no_raise_on_red: asked 8620 but the statement/visit band is red; held at 7305 |
| B10 Civil works supplies | 7,179 | held 6,623 | Mixed signs; hold the limit and watch the next statement | statement: credits change 0.0, util 108%, swing 32% | feed_need: suppliers waiting 794.0 / weeks over limit 1.0 / drawn growing 389 a week / last year's rise over the same weeks 1722 / purchase lot 0, rated amber: r; move_size: asked 10665 is more than 25% from 6623; cut to 8279; funds: desk exposure would be 66931, limit 60321; cut to 7179; desk: the desk refused: over_the_desk_funds |

### Week 8

Funds 60,321, unallocated -7,643 at the opening. Limits proposed by: code.

- Visit B01 (School supplies): "Shop calm. The owner talks about the new school term."
- Visit B08 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 5,436 | held 5,436 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 100%, swing 76%; visit: Shop calm. The owner talks about the new school term. | feed_need: suppliers waiting 126.0 / weeks over limit 0.0 / drawn growing 1022 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rai; funds: desk exposure would be 68647, limit 60321; cut to 5436 |
| B02 Steel and cement wholesale | 8,646 | held 9,400 | Receipts growing and the line swings with trade; one small step up | statement: credits change 0.07, util 92%, swing 22% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 296 a week / last year's rise over the same weeks 0 / purchase lot 0, rated green: raised; funds: desk exposure would be 69054, limit 60321; cut to 9400 |
| B04 Edible oil | 5,175 | held 5,454 | Warning signs in the statement; trim the unused part, keep what is drawn | statement: credits change -0.43, util 95%, swing 21% | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 6048; asked 5181 -> 5454 |
| B05 Coffee export | 3,140 | held 3,945 | Steady; no change needed | statement: credits change 0.02, util 80%, swing 4% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 31 a week / last year's rise over the same weeks 8995 / purchase lot 1859, rated green: r |
| B07 Civil works supplies | 8,447 | held 6,623 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.0, util 128%, swing 36% | feed_need: suppliers waiting 794.0 / weeks over limit 3.0 / drawn growing 456 a week / last year's rise over the same weeks 890 / purchase lot 0, rated amber: ra; move_size: asked 11145 is more than 25% from 6623; cut to 8279; desk: the desk refused: over_the_desk_funds |
| B08 Coffee export | 3,141 | held 3,945 | Steady; no change needed | statement: credits change -0.03, util 80%, swing 4%; visit: Washing station ready. The contract and the bank slip of the buyer's advance are in the office. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 8749 / purchase lot 1834, rated green: r |
| B10 Civil works supplies | 7,756 | held 6,623 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 117%, swing 32% | feed_need: suppliers waiting 794.0 / weeks over limit 2.0 / drawn growing 390 a week / last year's rise over the same weeks 1177 / purchase lot 0, rated amber: r; move_size: asked 10700 is more than 25% from 6623; cut to 8279; funds: desk exposure would be 68487, limit 60321; cut to 7756; desk: the desk refused: over_the_desk_funds |

### Week 9

Funds 60,321, unallocated -8,839 at the opening. Limits proposed by: code.

- Visit B02 (Steel and cement wholesale): "Yard busy. The clerk keeps a list of builders and contractors who buy on three weeks' credit."
- Visit B05 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 4,489 | held 5,436 | Mixed signs; hold the limit and watch the next statement | statement: credits change 0.55, util 83%, swing 76% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 453 a week / last year's rise over the same weeks 557 / purchase lot 0, rated amber: rais; funds: desk exposure would be 70127, limit 60321; cut to 5436 |
| B04 Edible oil | 4,013 | 5,454 → 5,425 | Warning signs in the statement; trim the unused part, keep what is drawn | statement: credits change -0.39, util 74%, swing 21% | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5425; asked 5181 -> 5425 |
| B05 Coffee export | 3,175 | held 3,945 | Steady; no change needed | statement: credits change 0.02, util 80%, swing 4%; visit: Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 29 a week / last year's rise over the same weeks 7164 / purchase lot 1859, rated green: r |
| B07 Civil works supplies | 9,076 | held 6,623 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 137%, swing 36% | feed_need: suppliers waiting 794.0 / weeks over limit 4.0 / drawn growing 613 a week / last year's rise over the same weeks 352 / purchase lot 0, rated amber: ra; move_size: asked 11245 is more than 25% from 6623; cut to 8279; desk: the desk refused: over_the_desk_funds |
| B08 Coffee export | 3,179 | held 3,945 | Steady; no change needed | statement: credits change 0.01, util 81%, swing 4% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 36 a week / last year's rise over the same weeks 7011 / purchase lot 1834, rated green: r |
| B10 Civil works supplies | 8,323 | held 6,623 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.02, util 126%, swing 32% | feed_need: suppliers waiting 794.0 / weeks over limit 3.0 / drawn growing 425 a week / last year's rise over the same weeks 661 / purchase lot 0, rated amber: ra; move_size: asked 10756 is more than 25% from 6623; cut to 8279; desk: the desk refused: over_the_desk_funds |

### Week 10

Funds 60,321, unallocated -9,955 at the opening. Limits proposed by: code.

- Visit B10 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B03 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 3,386 | held 5,436 | Steady; no change needed | statement: credits change 1.13, util 62%, swing 75% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -186 a week / last year's rise over the same weeks 1768 / purchase lot 0, rated green: ra; funds: desk exposure would be 70510, limit 60321; cut to 5436 |
| B02 Steel and cement wholesale | 9,400 | held 9,400 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.15, util 100%, swing 17% | feed_need: suppliers waiting 128.0 / weeks over limit 0.0 / drawn growing 276 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 71357, limit 60321; cut to 9400 |
| B05 Coffee export | 3,211 | held 3,945 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.03, util 81%, swing 4% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 5269 / purchase lot 1859, rated amber: r |
| B08 Coffee export | 3,205 | held 3,945 | Steady; no change needed | statement: credits change 0.01, util 81%, swing 4% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 5241 / purchase lot 1834, rated green: r |
| B10 Civil works supplies | 8,850 | held 6,623 | Mixed signs; hold the limit and watch the next statement | statement: credits change 0.02, util 134%, swing 32%; visit: Yard full. The owner shows approved certificates. | feed_need: suppliers waiting 794.0 / weeks over limit 4.0 / drawn growing 557 a week / last year's rise over the same weeks 1894 / purchase lot 0, rated amber: r; move_size: asked 12692 is more than 25% from 6623; cut to 8279; desk: the desk refused: over_the_desk_funds |

### Week 11

Funds 60,321, unallocated -7,993 at the opening. Limits proposed by: code.

- Visit B04 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B08 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 2,316 | held 5,436 | Steady; no change needed | statement: credits change 0.37, util 43%, swing 51% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -780 a week / last year's rise over the same weeks 3643 / purchase lot 0, rated green: ra; funds: desk exposure would be 69433, limit 60321; cut to 5436 |
| B02 Steel and cement wholesale | 9,665 | held 9,400 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.2, util 103%, swing 19% | feed_need: suppliers waiting 888.0 / weeks over limit 1.0 / drawn growing 286 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 70258, limit 60321; cut to 9665; desk: the desk refused: over_the_desk_funds |
| B03 Metal works | 5,428 | held 5,454 | Mixed signs; hold the limit and watch the next statement | statement: credits change 0.03, util 100%, swing 10% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 79 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised ; funds: desk exposure would be 69091, limit 60321; cut to 5454 |
| B04 Edible oil | 4,445 | held 5,425 | Receipts growing and the line swings with trade; one small step up | statement: credits change 0.73, util 82%, swing 21%; visit: Presses at full capacity. New import contracts are on the desk, for arrival from next month. | funds: desk exposure would be 68857, limit 60321; cut to 5425 |
| B05 Coffee export | 3,234 | held 3,945 | Steady; no change needed | statement: credits change -0.03, util 82%, swing 4% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 28 a week / last year's rise over the same weeks 3517 / purchase lot 1859, rated green: r |
| B08 Coffee export | 3,246 | held 3,945 | Steady; no change needed | statement: credits change 0.01, util 82%, swing 4%; visit: Washing station ready. The contract and the bank slip of the buyer's advance are in the office. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 36 a week / last year's rise over the same weeks 6028 / purchase lot 1834, rated green: r |
| B10 Civil works supplies | 4,842 | held 6,623 | Mixed signs; hold the limit and watch the next statement | statement: credits change 4.51, util 73%, swing 34% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -584 a week / last year's rise over the same weeks 7910 / purchase lot 0, rated amber: ra; move_size: asked 14028 is more than 25% from 6623; cut to 8279; funds: desk exposure would be 69970, limit 60321; cut to 6623 |

### Week 12

Funds 60,321, unallocated -8,066 at the opening. Limits proposed by: code.

- Visit B02 (Steel and cement wholesale): "Yard busy. The clerk keeps a list of builders and contractors who buy on three weeks' credit."
- Visit B01 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 1,202 | 5,436 → 4,229 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.0, util 22%, swing 57%; visit: Shop calm. The owner talks about the new school term. | free_funds: raises need 6944 but only -8066 is free: unused room trimmed 5436 -> 4229 (uses 22%) |
| B02 Steel and cement wholesale | 9,738 | held 9,400 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.07, util 104%, swing 15%; visit: Yard busy. The clerk keeps a list of builders and contractors who buy on three weeks' credit. | feed_need: suppliers waiting 888.0 / weeks over limit 2.0 / drawn growing 273 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 69131, limit 60321; cut to 9738; desk: the desk refused: over_the_desk_funds |
| B03 Metal works | 5,454 | held 5,454 | Mixed signs; hold the limit and watch the next statement | statement: credits change 0.01, util 100%, swing 8% | feed_need: suppliers waiting 2.0 / weeks over limit 0.0 / drawn growing 58 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised ; funds: desk exposure would be 67728, limit 60321; cut to 5454 |
| B04 Edible oil | 4,588 | held 5,425 | Warning signs in the statement; trim the unused part, keep what is drawn | statement: credits change -0.41, util 85%, swing 21% | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5425; asked 5154 -> 5425 |
| B05 Coffee export | 3,273 | held 3,945 | Steady; no change needed | statement: credits change 0.02, util 83%, swing 4% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 33 a week / last year's rise over the same weeks 1863 / purchase lot 1859, rated green: r |
| B08 Coffee export | 3,274 | held 3,945 | Steady; no change needed | statement: credits change 0.01, util 83%, swing 4% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 33 a week / last year's rise over the same weeks 5984 / purchase lot 1834, rated green: r |
| B10 Civil works supplies | 1,671 | held 6,623 | Steady; no change needed | statement: credits change 7.31, util 25%, swing 61% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -1521 a week / last year's rise over the same weeks 8083 / purchase lot 0, rated green: r; move_size: asked 10730 is more than 25% from 6623; cut to 8279; funds: desk exposure would be 68836, limit 60321; cut to 6623 |

### Week 13

Funds 60,321, unallocated -7,405 at the opening. Limits proposed by: code.

- Visit B03 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B05 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 1,222 | 4,229 → 3,172 | Warning signs in the statement; trim the unused part, keep what is drawn | statement: credits change -0.27, util 29%, swing 100% | free_funds: raises need 5594 but only -7405 is free: unused room trimmed 4018 -> 2753 (uses 29%); move_size: asked 2753 is more than 25% from 4229; cut to 3172 |
| B02 Steel and cement wholesale | 10,284 | held 9,400 | Mixed signs; hold the limit and watch the next statement | statement: credits change 0.15, util 109%, swing 13% | feed_need: suppliers waiting 888.0 / weeks over limit 3.0 / drawn growing 307 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 14994 is more than 25% from 9400; cut to 11750; funds: desk exposure would be 67257, limit 60321; cut to 10284; desk: the desk refused: over_the_desk_funds |
| B04 Edible oil | 4,739 | held 5,425 | Warning signs in the statement; trim the unused part, keep what is drawn | statement: credits change -0.82, util 87%, swing 21% | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5569; asked 5154 -> 5425 |
| B05 Coffee export | 3,299 | held 3,945 | Steady; no change needed | statement: credits change 0.01, util 84%, swing 4%; visit: Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 31 a week / last year's rise over the same weeks 3986 / purchase lot 1859, rated green: r |
| B08 Coffee export | 3,303 | held 3,945 | Steady; no change needed | statement: credits change 0.01, util 84%, swing 4% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 31 a week / last year's rise over the same weeks 6148 / purchase lot 1834, rated green: r |
| B10 Civil works supplies | 1,545 | 6,623 → 5,745 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.15, util 23%, swing 108% | free_funds: raises need 5594 but only -6140 is free: unused room trimmed 6623 -> 5745 (uses 23%) |
