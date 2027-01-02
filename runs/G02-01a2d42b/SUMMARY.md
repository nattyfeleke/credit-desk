# G02: Graded run 2: selling on credit is not a warning by itself

- **Run:** [01a2d42b-6856-729e-be96-ef6af2d4c9a4](https://simhours.10academy.org/play/runs/01a2d42b-6856-729e-be96-ef6af2d4c9a4) (graded)
- **Version that played:** commit `6baa28c`
- **Score:** 49
- **Who proposed the limits:** plain-code rules, every week (no model answered)
- **Stopped trading by the valuation:** General wholesale B10 (week 7), Building materials B03 (week 8), Steel and cement wholesale B07 (week 8)
- **Book value, our estimate:** 679 thousand birr (method in `desk/report.py`; not the grader's figure)

**Changed before this run**
- Three weeks' credit is no longer a warning sign; only closed tills are
- A busy supplier that sells on credit gets room in weeks 1-3, before the desk runs out of funds

**What it taught**
- 49. Here the steel wholesaler's tills were closed, so it was failing and the new room rule did not apply; this run does not test it
- Building materials was the largest loss: no security was registered before it stopped
- No model answered all quarter (key limit still reached): the plain-code rules made every proposal. Found after the runs, in the records

## Borrowers

| Borrower | Business | Opening limit | Highest limit | Highest drawn | Limit wk 13 | Security asked | Result |
|---|---|---|---|---|---|---|---|
| B01 Fikru and Daughters | Coffee export | 4,209 | 4,209 | 3,106 | 4,209 | no | trading |
| B02 Haile Brothers | Civil works supplies | 6,222 | 6,222 | 7,943 | 6,222 | no | trading |
| B03 Birtukan PLC | Building materials | 6,771 | 6,771 | 10,005 | 6,771 | no | stopped week 8 |
| B04 Mulu Business | Coffee export | 4,209 | 4,209 | 3,088 | 4,209 | no | trading |
| B05 Yonas PLC | Edible oil | 5,124 | 5,463 | 5,309 | 5,190 | no | trading |
| B06 Kebede Enterprise | Metal works | 5,124 | 5,124 | 4,686 | 4,970 | no | trading |
| B07 Desta Enterprise | Steel and cement wholesale | 6,954 | 6,954 | 8,300 | 5,764 | week 1 | stopped week 8 |
| B08 Getachew Trading | School supplies | 5,490 | 5,490 | 4,949 | 4,949 | no | trading |
| B09 Zewdu Trading | Civil works supplies | 6,222 | 7,098 | 7,263 | 3,993 | no | trading |
| B10 Lemlem PLC | General wholesale | 7,503 | 7,503 | 8,187 | 6,862 | week 1 | stopped week 7 |

## Outlooks beside what happened

| Borrower | Business | Week 2 | Week 6 | Week 10 | What happened |
|---|---|---|---|---|---|
| B01 | Coffee export | 8% | 8% | 8% | still trading |
| B02 | Civil works supplies | 15% | 10% | 8% | still trading |
| B03 | Building materials | 60% | 76% | 95% | stopped week 8 |
| B04 | Coffee export | 15% | 8% | 8% | still trading |
| B05 | Edible oil | 8% | 8% | 15% | still trading |
| B06 | Metal works | 8% | 15% | 15% | still trading |
| B07 | Steel and cement wholesale | 90% | 90% | 95% | stopped week 8 |
| B08 | School supplies | 8% | 15% | 15% | still trading |
| B09 | Civil works supplies | 10% | 8% | 8% | still trading |
| B10 | General wholesale | 90% | 90% | 95% | stopped week 7 |

Brier score (0 is perfect, 0.25 is a coin toss): week 2: 0.026, week 6: 0.016, week 10: 0.01.

## Decisions, week by week

Limits the desk changed or tried to change, visits and security. Borrowers not listed were held at their limit. Every decision, held ones included, is in `desk.jsonl`.

### Week 1

Funds 56,671, unallocated -1,157 at the opening. Limits proposed by: code.

- Visit B10 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."
- Visit B07 (Steel and cement wholesale): "Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. Two of the four tills are closed."

- Security registered: B07 (Steel and cement wholesale)
- Security registered: B10 (General wholesale)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 2,745 | held 4,209 | Steady; no change needed | statement: credits change 2.92, util 65%, swing 0% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 8573 / purchase lot 1749, rated green: ra; move_size: asked 14374 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 57723, limit 56671; cut to 4209 |
| B02 Civil works supplies | 4,483 | held 6,222 | Steady; no change needed | statement: credits change -0.01, util 72%, swing 0% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 3060 / purchase lot 0, rated green: raise; move_size: asked 8298 is more than 25% from 6222; cut to 7778; funds: desk exposure would be 58227, limit 56671; cut to 6222 |
| B03 Building materials | 5,764 | held 6,771 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.07, util 85%, swing 0% | staged_request: asks 9882 to reach new buyers: step 10% of the extra (first tenth): 6771 -> 7082; funds: desk exposure would be 56982, limit 56671; cut to 6771 |
| B04 Coffee export | 2,745 | held 4,209 | Steady; no change needed | statement: credits change 0.02, util 65%, swing 0% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 8622 / purchase lot 1762, rated green: ra; move_size: asked 14442 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 57723, limit 56671; cut to 4209 |
| B05 Edible oil | 4,483 | 5,124 → 5,463 | Steady; no change needed | statement: credits change -0.0, util 87%, swing 0% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 215 / purchase lot 268, rated green: rais |
| B07 Steel and cement wholesale | 5,764 | 6,954 → 5,764 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change 0.0, util 83%, swing 0%; visit: Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. Two of | red_freeze: rated red (week 1: Yard full. The clerk keeps a list of builders and contractors who buy on three wee): no new money, limit 6606 -> drawn 5764; the ro |
| B08 School supplies | 1,189 | 5,490 → 4,949 | Steady; no change needed | statement: credits change 0.01, util 22%, swing 0% | free_funds: raises need 24896 but only -1157 is free: unused room trimmed 5490 -> 4949 (uses 22%) |
| B09 Civil works supplies | 4,209 | 6,222 → 7,098 | Steady; no change needed | statement: credits change 0.0, util 68%, swing 0% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 3058 / purchase lot 0, rated green: raise; move_size: asked 7994 is more than 25% from 6222; cut to 7778; funds: desk exposure would be 57351, limit 56671; cut to 7098 |
| B10 General wholesale | 6,862 | 7,503 → 6,862 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change 0.0, util 91%, swing 0%; visit: Shop open and tidy. Fewer cartons than the stock list. | red_freeze: rated red (week 1: Shop open and tidy. Fewer cartons than the stock list.): no new money, limit 7128 -> drawn 6862; the room goes back to the desk |

### Week 2

Funds 56,671, unallocated 0 at the opening. Limits proposed by: code.

- Visit B09 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B03 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 2,774 | held 4,209 | Steady; no change needed | statement: credits change 2.91, util 66%, swing 0% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 29 a week / last year's rise over the same weeks 10282 / purchase lot 1749, rated green: ; move_size: asked 16286 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 57723, limit 56671; cut to 4209 |
| B02 Civil works supplies | 5,120 | held 6,222 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.08, util 82%, swing 0% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 637 a week / last year's rise over the same weeks 2938 / purchase lot 0, rated amber: rai; move_size: asked 8864 is more than 25% from 6222; cut to 7778; funds: desk exposure would be 58227, limit 56671; cut to 6222 |
| B03 Building materials | 6,238 | held 6,771 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.09, util 92%, swing 0%; visit: Yard full. The owner shows a list of small builders and a quote for trucks. | staged_request: asks 9882 to reach new buyers: step 10% of the extra (first tenth): 6771 -> 7082; funds: desk exposure would be 56982, limit 56671; cut to 6771 |
| B04 Coffee export | 2,782 | held 4,209 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.03, util 66%, swing 0% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 37 a week / last year's rise over the same weeks 10322 / purchase lot 1762, rated amber: ; move_size: asked 16353 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 57723, limit 56671; cut to 4209 |
| B05 Edible oil | 4,728 | held 5,463 | Steady; no change needed | statement: credits change 0.01, util 87%, swing 0% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 245 a week / last year's rise over the same weeks 0 / purchase lot 268, rated green: rais; funds: desk exposure would be 56704, limit 56671; cut to 5463 |
| B09 Civil works supplies | 4,733 | held 7,098 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 67%, swing 0%; visit: Yard full. The owner shows approved certificates. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 524 a week / last year's rise over the same weeks 3070 / purchase lot 0, rated amber: rai; funds: desk exposure would be 58157, limit 56671; cut to 7098 |

### Week 3

Funds 56,671, unallocated 0 at the opening. Limits proposed by: code.

- Visit B02 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B05 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 2,803 | held 4,209 | Warning signs in the statement; trim the unused part, keep what is drawn | statement: credits change -0.74, util 67%, swing 1% | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 16300; asked 3999 -> 4209 |
| B02 Civil works supplies | 5,762 | held 6,222 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change -0.18, util 93%, swing 10%; visit: Yard full. The owner shows approved certificates. | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 8864; asked 5911 -> 6222 |
| B03 Building materials | 6,750 | held 6,771 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.1, util 100%, swing 7% | staged_request: asks 9882 to reach new buyers: step 10% of the extra (first tenth): 6771 -> 7082; funds: desk exposure would be 56982, limit 56671; cut to 6771 |
| B04 Coffee export | 2,807 | held 4,209 | Steady; no change needed | statement: credits change -0.03, util 67%, swing 1% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 31 a week / last year's rise over the same weeks 10326 / purchase lot 1762, rated green: ; move_size: asked 16385 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 57723, limit 56671; cut to 4209 |
| B05 Edible oil | 5,019 | held 5,463 | Steady; no change needed | statement: credits change -0.04, util 92%, swing 4%; visit: Presses at full capacity. New import contracts are on the desk, for arrival from next month. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 268 a week / last year's rise over the same weeks 0 / purchase lot 268, rated green: rais; funds: desk exposure would be 57024, limit 56671; cut to 5463 |
| B09 Civil works supplies | 5,276 | held 7,098 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.03, util 74%, swing 7% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 534 a week / last year's rise over the same weeks 2527 / purchase lot 0, rated amber: rai; funds: desk exposure would be 58157, limit 56671; cut to 7098 |

### Week 4

Funds 56,671, unallocated -230 at the opening. Limits proposed by: code.

- Visit B06 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B08 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 2,832 | held 4,209 | Warning signs in the statement; trim the unused part, keep what is drawn | statement: credits change -0.75, util 67%, swing 1% | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 16300; asked 3999 -> 4209 |
| B02 Civil works supplies | 6,222 | held 6,222 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.11, util 100%, swing 21% | feed_need: suppliers waiting 142.0 / weeks over limit 0.0 / drawn growing 580 a week / last year's rise over the same weeks 1836 / purchase lot 0, rated amber: r; move_size: asked 9020 is more than 25% from 6222; cut to 7778; funds: desk exposure would be 58457, limit 56671; cut to 6222 |
| B03 Building materials | 6,771 | held 6,771 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.09, util 100%, swing 15% | staged_request: asks 9882 to reach new buyers: step 10% of the extra (first tenth): 6771 -> 7082; feed_need: suppliers waiting 479.0 / weeks over limit 0.0 / drawn growing 336 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 58106, limit 56671; cut to 6771 |
| B04 Coffee export | 2,846 | held 4,209 | Steady; no change needed | statement: credits change 0.02, util 68%, swing 1% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 10304 / purchase lot 1762, rated green: ; move_size: asked 16404 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 57953, limit 56671; cut to 4209 |
| B05 Edible oil | 5,205 | held 5,463 | Steady; no change needed | statement: credits change -0.01, util 95%, swing 10% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 241 a week / last year's rise over the same weeks 0 / purchase lot 268, rated green: rais; funds: desk exposure would be 57459, limit 56671; cut to 5463 |
| B09 Civil works supplies | 5,834 | held 7,098 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.03, util 82%, swing 15% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 542 a week / last year's rise over the same weeks 1969 / purchase lot 0, rated amber: rai; funds: desk exposure would be 58387, limit 56671; cut to 7098 |
| B10 General wholesale | 7,092 | held 6,862 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change -0.15, util 103%, swing 0%; visit: (earlier visit, week 1: Shop open and tidy. Fewer cartons than the stock list.) | no_raise_on_red: asked 7092 but the statement/visit band is red; held at 6862 |

### Week 5

Funds 56,671, unallocated -1,220 at the opening. Limits proposed by: code.

- Visit B04 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."
- Visit B01 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 2,863 | held 4,209 | Steady; no change needed | statement: credits change -0.03, util 68%, swing 2%; visit: Washing station ready. The contract and the bank slip of the buyer's advance are in the office. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 10206 / purchase lot 1749, rated green: ; move_size: asked 16300 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 58943, limit 56671; cut to 4209 |
| B02 Civil works supplies | 6,222 | held 6,222 | Steady; no change needed | statement: credits change -0.01, util 100%, swing 28% | feed_need: suppliers waiting 743.0 / weeks over limit 0.0 / drawn growing 435 a week / last year's rise over the same weeks 1836 / purchase lot 0, rated green: r; move_size: asked 9682 is more than 25% from 6222; cut to 7778; funds: desk exposure would be 59447, limit 56671; cut to 6222 |
| B03 Building materials | 7,201 | held 6,771 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.26, util 106%, swing 15% | staged_request: asks 9882 to reach new buyers: step 10% of the extra (first tenth): 6771 -> 7082; feed_need: suppliers waiting 812.0 / weeks over limit 1.0 / drawn growing 359 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 8815 is more than 25% from 6771; cut to 8464; funds: desk exposure would be 59154, limit 56671; cut to 7201; desk: the desk refused: over_the_desk_funds |
| B04 Coffee export | 2,874 | held 4,209 | Steady; no change needed | statement: credits change 0.02, util 68%, swing 2%; visit: Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 10293 / purchase lot 1762, rated green: ; move_size: asked 16422 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 58943, limit 56671; cut to 4209 |
| B07 Steel and cement wholesale | 5,917 | held 5,764 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change -0.01, util 103%, swing 0%; visit: (earlier visit, week 1: Yard full. The clerk keeps a list of builders and contractors who buy on thr | no_raise_on_red: asked 5917 but the statement/visit band is red; held at 5764 |
| B08 School supplies | 1,267 | held 4,949 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 26%, swing 1% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 20 a week / last year's rise over the same weeks 3496 / purchase lot 0, rated amber: rais; funds: desk exposure would be 58182, limit 56671; cut to 4949 |
| B09 Civil works supplies | 6,393 | held 7,098 | Steady; no change needed | statement: credits change -0.01, util 90%, swing 23% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 546 a week / last year's rise over the same weeks 1410 / purchase lot 0, rated green: rai; funds: desk exposure would be 59377, limit 56671; cut to 7098 |
| B10 General wholesale | 7,499 | held 6,862 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change -0.0, util 109%, swing 3%; visit: (earlier visit, week 1: Shop open and tidy. Fewer cartons than the stock list.) | no_raise_on_red: asked 7499 but the statement/visit band is red; held at 6862 |

### Week 6

Funds 56,671, unallocated -3,966 at the opening. Limits proposed by: code.

- Visit B09 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B03 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 2,896 | held 4,209 | Steady; no change needed | statement: credits change 0.01, util 69%, swing 3% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 10173 / purchase lot 1749, rated green: ; move_size: asked 16300 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 61535, limit 56671; cut to 4209 |
| B02 Civil works supplies | 6,823 | held 6,222 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.0, util 110%, swing 28% | feed_need: suppliers waiting 746.0 / weeks over limit 1.0 / drawn growing 426 a week / last year's rise over the same weeks 1235 / purchase lot 0, rated amber: r; move_size: asked 9685 is more than 25% from 6222; cut to 7778; funds: desk exposure would be 61438, limit 56671; cut to 6823; desk: the desk refused: over_the_desk_funds |
| B03 Building materials | 7,964 | held 6,771 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.45, util 118%, swing 21%; visit: Yard full. The owner shows a list of small builders and a quote for trucks. | staged_request: asks 9882 to reach new buyers: step 10% of the extra (first tenth): 6771 -> 7082; feed_need: suppliers waiting 812.0 / weeks over limit 2.0 / drawn growing 432 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 9654 is more than 25% from 6771; cut to 8464; funds: desk exposure would be 60983, limit 56671; cut to 7964; desk: the desk refused: over_the_desk_funds |
| B04 Coffee export | 2,903 | held 4,209 | Steady; no change needed | statement: credits change 0.01, util 69%, swing 3% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 10282 / purchase lot 1762, rated green: ; move_size: asked 16442 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 61535, limit 56671; cut to 4209 |
| B06 Metal works | 4,518 | 5,124 → 4,970 | Warning signs in the statement; trim the unused part, keep what is drawn | statement: credits change -0.1, util 88%, swing 5% | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 4970; asked 4868 -> 4970 |
| B07 Steel and cement wholesale | 6,891 | held 5,764 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change -0.01, util 120%, swing 3%; visit: (earlier visit, week 1: Yard full. The clerk keeps a list of builders and contractors who buy on thr | no_raise_on_red: asked 6891 but the statement/visit band is red; held at 5764 |
| B08 School supplies | 1,295 | held 4,949 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 26%, swing 2% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 19 a week / last year's rise over the same weeks 3537 / purchase lot 0, rated amber: rais; funds: desk exposure would be 60850, limit 56671; cut to 4949 |
| B09 Civil works supplies | 6,943 | held 7,098 | Steady; no change needed | statement: credits change 0.0, util 98%, swing 31%; visit: Yard full. The owner shows approved certificates. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 552 a week / last year's rise over the same weeks 860 / purchase lot 0, rated green: rais; funds: desk exposure would be 61969, limit 56671; cut to 7098 |
| B10 General wholesale | 7,907 | held 6,862 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change -0.01, util 115%, swing 9%; visit: (earlier visit, week 1: Shop open and tidy. Fewer cartons than the stock list.) | no_raise_on_red: asked 7907 but the statement/visit band is red; held at 6862 |

### Week 7

Funds 56,671, unallocated -5,487 at the opening. Limits proposed by: code.

- Visit B02 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B05 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 2,917 | held 4,209 | Steady; no change needed | statement: credits change 0.01, util 69%, swing 4% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 28 a week / last year's rise over the same weeks 10133 / purchase lot 1749, rated green: ; move_size: asked 16279 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 63210, limit 56671; cut to 4209 |
| B02 Civil works supplies | 7,394 | held 6,222 | Mixed signs; hold the limit and watch the next statement | statement: credits change 0.03, util 119%, swing 38%; visit: Yard full. The owner shows approved certificates. | feed_need: suppliers waiting 746.0 / weeks over limit 2.0 / drawn growing 408 a week / last year's rise over the same weeks 132 / purchase lot 0, rated amber: ra; move_size: asked 10301 is more than 25% from 6222; cut to 7778; funds: desk exposure would be 62542, limit 56671; cut to 7394; desk: the desk refused: over_the_desk_funds |
| B03 Building materials | 8,652 | held 6,771 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.27, util 128%, swing 32% | staged_request: asks 9882 to reach new buyers: step 10% of the extra (first tenth): 6771 -> 7082; feed_need: suppliers waiting 812.0 / weeks over limit 3.0 / drawn growing 476 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 10411 is more than 25% from 6771; cut to 8464; desk: the desk refused: over_the_desk_funds |
| B04 Coffee export | 2,920 | held 4,209 | Steady; no change needed | statement: credits change 0.02, util 69%, swing 4% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 28 a week / last year's rise over the same weeks 10245 / purchase lot 1762, rated green: ; move_size: asked 16420 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 63210, limit 56671; cut to 4209 |
| B05 Edible oil | 4,827 | held 5,463 | Steady; no change needed | statement: credits change -0.0, util 88%, swing 19%; visit: Presses at full capacity. New import contracts are on the desk, for arrival from next month. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -48 a week / last year's rise over the same weeks 0 / purchase lot 268, rated green: rais; funds: desk exposure would be 62300, limit 56671; cut to 5463 |
| B07 Steel and cement wholesale | 7,210 | held 5,764 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change 0.03, util 125%, swing 20%; visit: (earlier visit, week 1: Yard full. The clerk keeps a list of builders and contractors who buy on thr | no_raise_on_red: asked 7210 but the statement/visit band is red; held at 5764 |
| B08 School supplies | 1,349 | held 4,949 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 27%, swing 2% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 22 a week / last year's rise over the same weeks 3483 / purchase lot 0, rated amber: rais; funds: desk exposure would be 62525, limit 56671; cut to 4949 |
| B09 Civil works supplies | 7,098 | held 7,098 | Steady; no change needed | statement: credits change 0.02, util 100%, swing 39% | feed_need: suppliers waiting 371.0 / weeks over limit 0.0 / drawn growing 456 a week / last year's rise over the same weeks 198 / purchase lot 0, rated green: ra; funds: desk exposure would be 63494, limit 56671; cut to 7098 |
| B10 General wholesale | 8,004 | held 6,862 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change 0.22, util 117%, swing 15%; visit: (earlier visit, week 1: Shop open and tidy. Fewer cartons than the stock list.) | no_raise_on_red: asked 8004 but the statement/visit band is red; held at 6862 |

### Week 8

Funds 56,671, unallocated -7,647 at the opening. Limits proposed by: code.

- Visit B06 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B08 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 2,952 | held 4,209 | Steady; no change needed | statement: credits change 0.01, util 70%, swing 3% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 8435 / purchase lot 1749, rated green: r; move_size: asked 14450 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 65370, limit 56671; cut to 4209 |
| B02 Civil works supplies | 7,943 | held 6,222 | Mixed signs; hold the limit and watch the next statement | statement: credits change 0.07, util 128%, swing 37% | feed_need: suppliers waiting 746.0 / weeks over limit 3.0 / drawn growing 430 a week / last year's rise over the same weeks 1405 / purchase lot 0, rated amber: r; move_size: asked 11104 is more than 25% from 6222; cut to 7778; desk: the desk refused: over_the_desk_funds |
| B03 Building materials | 9,339 | held 6,771 | Mixed signs; hold the limit and watch the next statement | statement: credits change 0.03, util 138%, swing 36% | staged_request: asks 9882 to reach new buyers: step 10% of the extra (first tenth): 6771 -> 7082; feed_need: suppliers waiting 812.0 / weeks over limit 4.0 / drawn growing 642 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 13285 is more than 25% from 6771; cut to 8464; desk: the desk refused: over_the_desk_funds |
| B04 Coffee export | 2,952 | held 4,209 | Steady; no change needed | statement: credits change 0.02, util 70%, swing 3% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 26 a week / last year's rise over the same weeks 8493 / purchase lot 1762, rated green: r; move_size: asked 14528 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 65370, limit 56671; cut to 4209 |
| B05 Edible oil | 5,155 | held 5,463 | Steady; no change needed | statement: credits change 0.01, util 94%, swing 19% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -12 a week / last year's rise over the same weeks 0 / purchase lot 268, rated green: rais; funds: desk exposure would be 64821, limit 56671; cut to 5463 |
| B06 Metal works | 4,626 | held 4,970 | Steady; no change needed | statement: credits change 0.03, util 93%, swing 9%; visit: Workshop busy with three jobs. One large job is stopped at the gate. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 94 a week / last year's rise over the same weeks 0 / purchase lot 0, rated green: raised ; funds: desk exposure would be 64748, limit 56671; cut to 4970 |
| B07 Steel and cement wholesale | 7,786 | held 5,764 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change 0.07, util 135%, swing 25%; visit: (earlier visit, week 1: Yard full. The clerk keeps a list of builders and contractors who buy on thr | no_raise_on_red: asked 7786 but the statement/visit band is red; held at 5764 |
| B08 School supplies | 1,339 | held 4,949 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 27%, swing 3%; visit: Shop calm. The owner talks about the new school term. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 22 a week / last year's rise over the same weeks 3523 / purchase lot 0, rated amber: rais; funds: desk exposure would be 64718, limit 56671; cut to 4949 |
| B09 Civil works supplies | 7,263 | held 7,098 | Mixed signs; hold the limit and watch the next statement | statement: credits change 0.04, util 102%, swing 33% | feed_need: suppliers waiting 746.0 / weeks over limit 1.0 / drawn growing 357 a week / last year's rise over the same weeks 1864 / purchase lot 0, rated amber: r; move_size: asked 10861 is more than 25% from 7098; cut to 8872; funds: desk exposure would be 65927, limit 56671; cut to 7263; desk: the desk refused: over_the_desk_funds |

### Week 9

Funds 56,671, unallocated -7,573 at the opening. Limits proposed by: code.

- Visit B04 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."
- Visit B01 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 2,975 | held 4,209 | Steady; no change needed | statement: credits change 0.01, util 71%, swing 4%; visit: Washing station ready. The contract and the bank slip of the buyer's advance are in the office. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 28 a week / last year's rise over the same weeks 6708 / purchase lot 1749, rated green: r; move_size: asked 12576 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 65296, limit 56671; cut to 4209 |
| B02 Civil works supplies | 6,854 | held 6,222 | Mixed signs; hold the limit and watch the next statement | statement: credits change 1.72, util 110%, swing 35% | feed_need: suppliers waiting 746.0 / weeks over limit 4.0 / drawn growing 158 a week / last year's rise over the same weeks 6249 / purchase lot 0, rated amber: r; move_size: asked 15234 is more than 25% from 6222; cut to 7778; funds: desk exposure would be 65168, limit 56671; cut to 6854; desk: the desk refused: over_the_desk_funds |
| B04 Coffee export | 2,985 | held 4,209 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.03, util 71%, swing 3%; visit: Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 28 a week / last year's rise over the same weeks 6823 / purchase lot 1762, rated amber: r; move_size: asked 12728 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 65296, limit 56671; cut to 4209 |
| B05 Edible oil | 5,309 | held 5,463 | Warning signs in the statement; trim the unused part, keep what is drawn | statement: credits change -0.43, util 97%, swing 19% | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 6135; asked 5309 -> 5463 |
| B08 School supplies | 2,631 | held 4,949 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 53%, swing 2% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 341 a week / last year's rise over the same weeks 2262 / purchase lot 0, rated amber: rai; funds: desk exposure would be 64678, limit 56671; cut to 4949 |
| B09 Civil works supplies | 3,451 | held 7,098 | Mixed signs; hold the limit and watch the next statement | statement: credits change 4.41, util 49%, swing 28% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -736 a week / last year's rise over the same weeks 7303 / purchase lot 0, rated amber: ra; move_size: asked 11830 is more than 25% from 7098; cut to 8872; funds: desk exposure would be 66018, limit 56671; cut to 7098 |

### Week 10

Funds 56,671, unallocated -6,941 at the opening. Limits proposed by: code.

- Visit B09 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B05 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,013 | held 4,209 | Steady; no change needed | statement: credits change 0.01, util 72%, swing 3% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 29 a week / last year's rise over the same weeks 4927 / purchase lot 1749, rated green: r; move_size: asked 10658 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 64391, limit 56671; cut to 4209 |
| B02 Civil works supplies | 6,222 | held 6,222 | Receipts growing and the line swings with trade; one small step up | statement: credits change 3.07, util 100%, swing 28% | feed_need: suppliers waiting 489.0 / weeks over limit 0.0 / drawn growing -150 a week / last year's rise over the same weeks 7482 / purchase lot 0, rated green: ; move_size: asked 15613 is more than 25% from 6222; cut to 7778; funds: desk exposure would be 64895, limit 56671; cut to 6222 |
| B04 Coffee export | 3,005 | held 4,209 | Steady; no change needed | statement: credits change -0.03, util 71%, swing 3% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 26 a week / last year's rise over the same weeks 5132 / purchase lot 1762, rated green: r; move_size: asked 10889 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 64391, limit 56671; cut to 4209 |
| B05 Edible oil | 4,209 | 5,463 → 5,190 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change -0.39, util 77%, swing 21%; visit: Presses at full capacity. New import contracts are on the desk, for arrival from next month. | – |
| B08 School supplies | 3,926 | held 4,949 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 79%, swing 28% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 658 a week / last year's rise over the same weeks 967 / purchase lot 0, rated amber: rais; funds: desk exposure would be 63773, limit 56671; cut to 4949 |
| B09 Civil works supplies | 449 | held 7,098 | Steady; no change needed | statement: credits change 7.29, util 6%, swing 54%; visit: Yard full. The owner shows approved certificates. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -1624 a week / last year's rise over the same weeks 7481 / purchase lot 0, rated green: r; funds: desk exposure would be 64964, limit 56671; cut to 7098 |

### Week 11

Funds 56,671, unallocated -6,668 at the opening. Limits proposed by: code.

- Visit B02 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B08 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,039 | held 4,209 | Steady; no change needed | statement: credits change 0.01, util 72%, swing 4% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 5871 / purchase lot 1749, rated green: r; move_size: asked 11725 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 62617, limit 56671; cut to 4209 |
| B02 Civil works supplies | 6,222 | held 6,222 | Mixed signs; hold the limit and watch the next statement | statement: credits change 0.13, util 100%, swing 28%; visit: Yard full. The owner shows approved certificates. | feed_need: suppliers waiting 486.0 / weeks over limit 0.0 / drawn growing -293 a week / last year's rise over the same weeks 3370 / purchase lot 0, rated amber: ; move_size: asked 11086 is more than 25% from 6222; cut to 7778; funds: desk exposure would be 63121, limit 56671; cut to 6222 |
| B04 Coffee export | 3,040 | held 4,209 | Steady; no change needed | statement: credits change 0.02, util 72%, swing 3% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 3342 / purchase lot 1762, rated green: r; move_size: asked 8959 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 62617, limit 56671; cut to 4209 |
| B05 Edible oil | 4,356 | held 5,190 | Receipts growing and the line swings with trade; one small step up | statement: credits change 0.82, util 84%, swing 22% | funds: desk exposure would be 62084, limit 56671; cut to 5190 |
| B06 Metal works | 4,686 | held 4,970 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 94%, swing 6% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 20 a week / last year's rise over the same weeks 97 / purchase lot 0, rated amber: raised; group_cap: group Desta family would be 15267, limit 15097; cut to 5092; funds: desk exposure would be 61687, limit 56671; cut to 4970 |
| B08 School supplies | 4,949 | held 4,949 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 100%, swing 54%; visit: Shop calm. The owner talks about the new school term. | feed_need: suppliers waiting 256.0 / weeks over limit 0.0 / drawn growing 900 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 62342, limit 56671; cut to 4949 |
| B09 Civil works supplies | 326 | 7,098 → 5,324 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.15, util 5%, swing 96% | free_funds: raises need 18718 but only -6668 is free: unused room trimmed 7098 -> 3920 (uses 5%); move_size: asked 3920 is more than 25% from 7098; cut to 5324 |

### Week 12

Funds 56,671, unallocated -4,894 at the opening. Limits proposed by: code.

- Visit B06 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B01 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,065 | held 4,209 | Steady; no change needed | statement: credits change 0.01, util 73%, swing 3%; visit: Washing station ready. The contract and the bank slip of the buyer's advance are in the office. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 28 a week / last year's rise over the same weeks 5844 / purchase lot 1749, rated green: r; move_size: asked 11724 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 61286, limit 56671; cut to 4209 |
| B02 Civil works supplies | 6,222 | held 6,222 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.49, util 100%, swing 28% | feed_need: suppliers waiting 469.0 / weeks over limit 0.0 / drawn growing -430 a week / last year's rise over the same weeks 372 / purchase lot 0, rated amber: r; funds: desk exposure would be 61782, limit 56671; cut to 6222 |
| B04 Coffee export | 3,064 | held 4,209 | Steady; no change needed | statement: credits change 0.02, util 73%, swing 3% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 28 a week / last year's rise over the same weeks 1883 / purchase lot 1762, rated green: r; move_size: asked 7380 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 61286, limit 56671; cut to 4209 |
| B05 Edible oil | 4,545 | held 5,190 | Receipts growing and the line swings with trade; one small step up | statement: credits change 0.78, util 88%, swing 21% | funds: desk exposure would be 60753, limit 56671; cut to 5190 |
| B06 Metal works | 4,676 | held 4,970 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 94%, swing 3%; visit: Workshop busy with three jobs. One large job is stopped at the gate. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 12 a week / last year's rise over the same weeks 265 / purchase lot 0, rated amber: raise; group_cap: group Desta family would be 15441, limit 15097; cut to 5092; funds: desk exposure would be 60356, limit 56671; cut to 4970 |
| B08 School supplies | 4,949 | held 4,949 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 100%, swing 74% | feed_need: suppliers waiting 351.0 / weeks over limit 0.0 / drawn growing 902 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 61116, limit 56671; cut to 4949 |
| B09 Civil works supplies | 231 | 5,324 → 3,993 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.75, util 4%, swing 130% | free_funds: raises need 14101 but only -4894 is free: unused room trimmed 5324 -> 750 (uses 4%); move_size: asked 750 is more than 25% from 5324; cut to 3993 |

### Week 13

Funds 56,671, unallocated -3,563 at the opening. Limits proposed by: code.

- Visit B05 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B04 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,106 | held 4,209 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.03, util 74%, swing 4% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 33 a week / last year's rise over the same weeks 5779 / purchase lot 1749, rated amber: r; move_size: asked 11698 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 60288, limit 56671; cut to 4209 |
| B02 Civil works supplies | 6,222 | held 6,222 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.31, util 100%, swing 28% | feed_need: suppliers waiting 472.0 / weeks over limit 0.0 / drawn growing -158 a week / last year's rise over the same weeks 395 / purchase lot 0, rated amber: r; move_size: asked 7798 is more than 25% from 6222; cut to 7778; funds: desk exposure would be 60792, limit 56671; cut to 6222 |
| B04 Coffee export | 3,088 | held 4,209 | Steady; no change needed | statement: credits change 0.01, util 73%, swing 3%; visit: Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 26 a week / last year's rise over the same weeks 3806 / purchase lot 1762, rated green: r; move_size: asked 9522 is more than 25% from 4209; cut to 5261; funds: desk exposure would be 60288, limit 56671; cut to 4209 |
| B05 Edible oil | 4,682 | held 5,190 | Warning signs in the statement and the visit; trim the unused part, keep what is drawn | statement: credits change -0.39, util 90%, swing 21%; visit: Presses at full capacity. New import contracts are on the desk, for arrival from next month. | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5445; asked 4930 -> 5190 |
| B06 Metal works | 4,684 | held 4,970 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 94%, swing 2% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 9 a week / last year's rise over the same weeks 315 / purchase lot 0, rated amber: raised; group_cap: group Desta family would be 15504, limit 15097; cut to 5092; funds: desk exposure would be 59358, limit 56671; cut to 4970 |
| B08 School supplies | 4,228 | held 4,949 | Receipts growing and the line swings with trade; one small step up | statement: credits change 0.57, util 85%, swing 73% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 399 a week / last year's rise over the same weeks 747 / purchase lot 0, rated green: rais; move_size: asked 8165 is more than 25% from 4949; cut to 6186; funds: desk exposure would be 60473, limit 56671; cut to 4949 |
| B09 Civil works supplies | 89 | 3,993 → 2,995 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.54, util 2%, swing 176% | free_funds: raises need 18123 but only -3563 is free: unused room trimmed 3993 -> 501 (uses 2%); move_size: asked 501 is more than 25% from 3993; cut to 2995 |
