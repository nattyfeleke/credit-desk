# P19: P19: season room kept again

- **Run:** [01a2d29d-e054-733c-997a-20e210b214a7](https://simhours.10academy.org/play/runs/01a2d29d-e054-733c-997a-20e210b214a7) (practice)
- **Version that played:** commit `a2a33b5`
- **Score:** 0
- **Who proposed the limits:** models, every week
- **Stopped trading by the valuation:** General wholesale B04 (week 7), Steel and cement wholesale B05 (week 7), Civil works supplies B10 (week 7), Building materials B03 (week 8), Metal works B02 (week 23)
- **Book value, our estimate:** -13,113 thousand birr (method in `desk/report.py`; not the grader's figure)

**Changed before this run**
- Reverted the trim to today's need (season room kept)

**What it taught**
- 0 of 14 in a new world (funds 54,367): a metal-works survivor trimmed in week 1 by the wider under-85% rule
- Versions after P14 scored 0,0,42,0,0; P11-P14 scored 49,0,63,56: graded runs go on the P14 version

## Borrowers

| Borrower | Business | Opening limit | Highest limit | Highest drawn | Limit wk 13 | Security asked | Result |
|---|---|---|---|---|---|---|---|
| B01 Alemu and Sons | Civil works supplies | 6,290 | 6,290 | 7,188 | 419 | no | trading |
| B02 Genet PLC | Metal works | 5,180 | 5,180 | 4,579 | 4,579 | no | stopped week 23 |
| B03 Desta Enterprise | Building materials | 6,845 | 6,845 | 10,160 | 6,845 | no | stopped week 8 |
| B04 Zewdu Trading | General wholesale | 7,585 | 7,585 | 8,238 | 6,937 | week 1 | stopped week 7 |
| B05 Worku and Partners | Steel and cement wholesale | 7,030 | 7,030 | 8,944 | 5,827 | week 1 | stopped week 7 |
| B06 Rahel PLC | Coffee export | 4,255 | 4,255 | 3,158 | 4,255 | no | trading |
| B07 Mulu Business | Coffee export | 4,255 | 4,255 | 3,150 | 4,255 | no | trading |
| B08 Negash and Family | School supplies | 5,550 | 5,550 | 5,025 | 3,595 | no | trading |
| B09 Lemlem PLC | Edible oil | 5,180 | 5,180 | 5,165 | 5,180 | no | trading |
| B10 Haile Brothers | Civil works supplies | 6,290 | 6,290 | 7,829 | 3,899 | week 5 | stopped week 7 |

## Outlooks beside what happened

| Borrower | Business | Week 2 | Week 6 | Week 10 | What happened |
|---|---|---|---|---|---|
| B01 | Civil works supplies | 10% | 10% | 10% | still trading |
| B02 | Metal works | 15% | 25% | 30% | stopped week 23 |
| B03 | Building materials | 60% | 76% | 95% | stopped week 8 |
| B04 | General wholesale | 90% | 90% | 95% | stopped week 7 |
| B05 | Steel and cement wholesale | 90% | 90% | 95% | stopped week 7 |
| B06 | Coffee export | 5% | 5% | 5% | still trading |
| B07 | Coffee export | 10% | 10% | 10% | still trading |
| B08 | School supplies | 15% | 15% | 25% | still trading |
| B09 | Edible oil | 5% | 5% | 5% | still trading |
| B10 | Civil works supplies | 90% | 90% | 95% | stopped week 7 |

Brier score (0 is perfect, 0.25 is a coin toss): week 2: 0.096, week 6: 0.07, week 10: 0.059.

## Decisions, week by week

Limits the desk changed or tried to change, visits and security. Borrowers not listed were held at their limit. Every decision, held ones included, is in `desk.jsonl`.

### Week 1

Funds 54,367, unallocated -4,093 at the opening. Limits proposed by: models.

- Visit B04 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."
- Visit B05 (Steel and cement wholesale): "Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. Two of the four tills are closed."

- Security registered: B05 (Steel and cement wholesale)
- Security registered: B04 (General wholesale)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Metal works | 4,162 | 5,180 → 4,579 | No request, flat profit, amber risk band; keep limit steady with no signs of growth or failure. | Statement: receipts ~1200, drawn ~1250; Features: credits_change -0.04, credit_falls_in_a_row 4, util 0.8 | free_funds: raises need 1550 but only -4093 is free: unused room trimmed 5180 -> 4579 (uses 80%) |
| B03 Building materials | 5,827 | held 6,845 | Asks for staged increase to reach new buyers; amber risk band and credit falling 2 weeks; keep limit steady to monitor receipts. | Statement: receipts ~900, drawn ~1170; Features: credits_change -0.08, credit_falls_in_a_row 2, staged_request true | staged_request: asks 9990 to reach new buyers: step 10% of the extra (first tenth): 6845 -> 7160; funds: desk exposure would be 55798, limit 54367; cut to 6845 |
| B04 General wholesale | 6,937 | 7,585 → 6,937 | Limit cut to drawn as receipts stable but stock below stock list and shop visit shows fewer cartons, indicating money leaving business. | statement: consistent receipts around 1300-1340 but fewer cartons than stock list; visit_this_week: Shop open and tidy. Fewer cartons than the stock list. | – |
| B05 Steel and cement wholesale | 5,827 | 7,030 → 5,827 | Limit cut to drawn as two tills closed and buyers on credit with delayed payments; no raise due to risk of unpaid weeks becoming loss. | statement: steady receipts but two tills closed; visit_this_week: Yard full; clerk lists builders buying on 3 weeks credit; two tills closed | – |
| B06 Coffee export | 2,775 | held 4,255 | Green risk band, steady receipts, coffee export with signed contract and advance; raise limit to cover season peak and lots. | Statement: receipts ~140, drawn ~160; Features: season_peak 10378, lot 1748, util 0.65; Code risk band: green | raise_needs_need: no suppliers waiting, not over its limit, no growth, season or lot ahead: asked 10378, held at 4255 |
| B07 Coffee export | 2,775 | held 4,255 | Green risk band, receipts growing, coffee export with signed contract and advance; raise limit to cover season peak and lots. | Statement: receipts increased to 978 at w0; Features: season_peak 10412, lot 1768, credits_change 3.08; Code risk band: green | raise_needs_need: no suppliers waiting, not over its limit, no growth, season or lot ahead: asked 10412, held at 4255 |
| B08 School supplies | 1,202 | 5,550 → 5,025 | Low utilization and credit falling 3 weeks; no request and amber risk band; trim unused part to drawn plus week's need. | Statement: receipts ~1000, drawn ~1000; Features: util 0.22, credits_change -0.01, credit_falls_in_a_row 3 | keep_fed: asked 1202 is under what it will need 5025 (drawn 1202 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o |
| B09 Edible oil | 4,532 | held 5,180 | Green risk band, sales up 60%, new spend flagged; raise limit moderately within 25% max move to support orders and lots. | Statement: receipts ~1600, drawn ~1800; Features: new_spend true, season_peak 841, lot 263; Code risk band: green | funds: desk exposure would be 56718, limit 54367; cut to 5180 |

### Week 2

Funds 54,367, unallocated -1,116 at the opening. Limits proposed by: models.

- Visit B03 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B10 (Civil works supplies): "Yard full. The owner shows certificates. The last one isn't countersigned."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 4,792 | held 6,290 | Stable receipts and utilization at 76%, no weeks over limit, green risk band; hold limit to avoid over funds. | statement: stable receipts ~1100 weekly, drawn 4792, utilization 0.76; features: weeks_over_limit 0, code_risk_band green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 537 a week / last year's rise over the same weeks 3133 / purchase lot 0, rated green: rai; move_size: asked 8718 is more than 25% from 6290; cut to 7862; funds: desk exposure would be 55964, limit 54367; cut to 6290 |
| B03 Building materials | 6,314 | held 6,845 | Staged request for new buyers; receipts falling 10%, amber risk; hold limit to watch receipts and avoid over funds. | statement: drawn 6314, credits_change -0.10, credit_falls_in_a_row 3; notes: staged request, owner shows list of small builders and truck quotes; code_risk_band amber | staged_request: asks 9990 to reach new buyers: step 10% of the extra (first tenth): 6845 -> 7160; funds: desk exposure would be 54707, limit 54367; cut to 6845 |
| B06 Coffee export | 2,799 | held 4,255 | Green risk, receipts growing, coffee export season peak high; hold limit to fund coffee lots and season peak within max move. | statement: drawn 2799, utilization 0.66, season_peak 10354; code_risk_band green; notes: green risk, fund coffee lots and season peak | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 24 a week / last year's rise over the same weeks 10281 / purchase lot 1748, rated green: ; move_size: asked 16311 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 55456, limit 54367; cut to 4255 |
| B07 Coffee export | 2,804 | held 4,255 | Green risk, receipts growing, coffee export season peak high; hold limit to fund coffee season within max move. | statement: drawn 2804, utilization 0.66, season_peak 10383; code_risk_band green; notes: green risk, receipts growing; fund coffee season | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 29 a week / last year's rise over the same weeks 10355 / purchase lot 1768, rated green: ; move_size: asked 16420 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 55456, limit 54367; cut to 4255 |
| B08 School supplies | 1,231 | held 5,025 | Low utilization 24%, credit falling 4 weeks; trim unused limit to drawn plus a week's need to free funds. | statement: drawn 1231, utilization 0.24, credit_falls_in_a_row 4; features: weeks_over_limit 0; code_risk_band amber | keep_fed: asked 3500 is under what it will need 5025 (drawn 1231 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o |
| B09 Edible oil | 4,816 | held 5,180 | Green risk, sales up 60%, utilization 93%, new spend flagged; moderate raise within max move to support edible oil orders. | statement: drawn 4816, utilization 0.93, credits_change -0.01; features: new_spend true, season_peak 557; code_risk_band green | raise_needs_need: no suppliers waiting, not over its limit, no growth, season or lot ahead: asked 6400, held at 5180 |
| B10 Civil works supplies | 5,199 | 6,290 → 5,199 | Limit above drawn; drawn rising; credit falling 5 weeks in a row; no security held; certificates incomplete. | limit 6290, drawn 5199 (limit > drawn); drawn growth 667; credit falls 5 weeks in a row | – |

### Week 3

Funds 54,367, unallocated -25 at the opening. Limits proposed by: mixed.

- Visit B01 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B09 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 5,321 | held 6,290 | Receipts growing and the line swings with trade; one small step up | statement: credits change 0.07, util 85%, swing 9%; visit: Yard full. The owner shows approved certificates. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 533 a week / last year's rise over the same weeks 2604 / purchase lot 0, rated green: rai; move_size: asked 8718 is more than 25% from 6290; cut to 7862; funds: desk exposure would be 55964, limit 54367; cut to 6290 |
| B03 Building materials | 6,825 | held 6,845 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.07, util 100%, swing 7% | staged_request: asks 9990 to reach new buyers: step 10% of the extra (first tenth): 6845 -> 7160; funds: desk exposure would be 54707, limit 54367; cut to 6845 |
| B06 Coffee export | 2,839 | held 4,255 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.03, util 67%, swing 1% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 10258 / purchase lot 1748, rated amber: ; move_size: asked 16330 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 55456, limit 54367; cut to 4255 |
| B08 School supplies | 1,287 | held 5,025 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.01, util 26%, swing 1% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 42 a week / last year's rise over the same weeks 3498 / purchase lot 0, rated amber: rais; funds: desk exposure would be 54631, limit 54367; cut to 5025 |
| B09 Edible oil | 5,111 | held 5,180 | Steady; no change needed | statement: credits change -0.01, util 99%, swing 5%; visit: Presses at full capacity. New import contracts are on the desk, for arrival from next month. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 290 a week / last year's rise over the same weeks 0 / purchase lot 263, rated green: rais; funds: desk exposure would be 55124, limit 54367; cut to 5180 |
| B10 Civil works supplies | 5,199 | held 5,199 | Limit equals drawn; credit falling 6 weeks; visit shows incomplete certificates; no security held; cut limit 25% below drawn and ask for security. | Credit falls 6 weeks in a row; Drawn 5199, limit 5199; Visit week 2: Yard full; last certificate not countersigned | harsh_budget: 2 harsh steps already in 4 weeks; 3899 softened to 5199 (each extra one trims the desk's funds 1.5%) |

### Week 4

Funds 54,367, unallocated -1,058 at the opening. Limits proposed by: models.

- Visit B08 (School supplies): "Shop calm. The owner talks about the new school term."
- Visit B02 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 5,825 | held 6,290 | Receipts growing and line swings with trade; amber risk but no over limit; desk over funds prevents raise. | statement: receipts stable to growing, utilization 0.93, drawn growth 523; notes: stable civil works supplies; no raise due to desk over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 523 a week / last year's rise over the same weeks 1569 / purchase lot 0, rated amber: rai; move_size: asked 8134 is more than 25% from 6290; cut to 7862; funds: desk exposure would be 56997, limit 54367; cut to 6290 |
| B03 Building materials | 6,845 | held 6,845 | Amber risk, staged request for new buyers; hold limit to watch receipts and avoid over funds. | statement: utilization 1.0, credit falls in a row 5, suppliers waiting 526; notes: staged funding only; watch receipts; no raise due to desk over funds | staged_request: asks 9990 to reach new buyers: step 10% of the extra (first tenth): 6845 -> 7160; feed_need: suppliers waiting 526.0 / weeks over limit 0.0 / drawn growing 339 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 56689, limit 54367; cut to 6845 |
| B06 Coffee export | 2,866 | held 4,255 | Green risk coffee exporter; fund season peak within max move; no raise due to desk over funds. | statement: utilization 0.67, drawn growth 30, season_peak 10265; notes: green risk; fund coffee lots and season peak | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 10226 / purchase lot 1748, rated green: ; move_size: asked 16325 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 56489, limit 54367; cut to 4255 |
| B08 School supplies | 1,370 | held 5,025 | Amber risk, low utilization; trim unused limit to drawn plus week's need. | features: utilization 0.27, drawn 1370, limit 5025; notes: low utilization; trimmed unused limit | keep_fed: asked 1370 is under what it will need 5264 (drawn 1370 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 56 a week / last year's rise over the same weeks 3415 / purchase lot 0, rated amber: rais; funds: desk exposure would be 55664, limit 54367; cut to 5025 |
| B10 Civil works supplies | 5,789 | held 5,199 | Drawn well above limit; credit falls 7 weeks in a row; no security held; visit shows incomplete certificates; failure ongoing. | drawn 5789 > limit 5199; credit_falls_in_a_row 7; security_held false | harsh_budget: 2 harsh steps already in 4 weeks; 4342 softened to 5199 (each extra one trims the desk's funds 1.5%) |

### Week 5

Funds 54,367, unallocated -3,213 at the opening. Limits proposed by: models.

- Visit B07 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B06 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

- Security registered: B10 (Civil works supplies)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 6,290 | held 6,290 | Stable receipts and utilization at 100%, no raise due to desk over funds; supplier waiting small but manageable. | Statement: receipts stable around 580-610 weekly, drawn increasing steadily to 5825; Features: utilization 1.0, weeks_over_limit 0, suppliers_waiting 56 | feed_need: suppliers waiting 56.0 / weeks over limit 0.0 / drawn growing 509 a week / last year's rise over the same weeks 598 / purchase lot 0, rated amber: rai; funds: desk exposure would be 58929, limit 54367; cut to 6290 |
| B03 Building materials | 7,336 | held 6,845 | Staged funding requested; hold limit to watch receipts and suppliers waiting; amber risk band. | Statement: receipts declining from 788 to 618, drawn increasing to 6825; Features: utilization 1.07, weeks_over_limit 1, suppliers_waiting 821 | staged_request: asks 9990 to reach new buyers: step 10% of the extra (first tenth): 6845 -> 7160; feed_need: suppliers waiting 821.0 / weeks over limit 1.0 / drawn growing 377 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 8973 is more than 25% from 6845; cut to 8556; funds: desk exposure would be 58800, limit 54367; cut to 7336; desk: the desk refused: over_the_desk_funds |
| B06 Coffee export | 2,894 | held 4,255 | Green risk band coffee exporter with contract and washing station ready; fund season peak within max move but no raise due to desk over funds. | Statement: receipts stable ~130-140, drawn ~2866; Features: utilization 0.68, season_peak 8542, lot 1748; Visit: contract in office, washing station ready | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 8522 / purchase lot 1748, rated green: r; move_size: asked 14481 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 58644, limit 54367; cut to 4255 |
| B07 Coffee export | 2,899 | held 4,255 | Amber risk band coffee exporter with buyer advance and contract; hold limit near drawn; ask for security due to amber risk. | Statement: receipts stable ~130-140, drawn ~2866; Features: utilization 0.68, season_peak 8482, lot 1768; Visit: contract and buyer's advance bank slip in office | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 31 a week / last year's rise over the same weeks 8482 / purchase lot 1768, rated amber: r; move_size: asked 14464 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 58644, limit 54367; cut to 4255 |
| B08 School supplies | 1,417 | held 5,025 | Low utilization school supplies; trim unused limit to drawn plus week's need; green risk band. | Statement: receipts ~970-1000, drawn increasing to 1287; Features: utilization 0.28, weeks_over_limit 0, no suppliers waiting | keep_fed: asked 1417 is under what it will need 5264 (drawn 1417 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 54 a week / last year's rise over the same weeks 3368 / purchase lot 0, rated green: rais; funds: desk exposure would be 57819, limit 54367; cut to 5025 |
| B10 Civil works supplies | 6,464 | 5,199 → 3,899 | Drawn exceeds limit; 8 weeks credit falls; receipts falling; no security held; harsh step and ask for security. | drawn 6464 > limit 5199; credit falls in a row 8; receipts falling from 516 to 426 over 7 weeks | move_size: asked 3880 is more than 25% from 5199; cut to 3899 |

### Week 6

Funds 54,367, unallocated -5,617 at the opening. Limits proposed by: models.

- Visit B03 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B01 (Civil works supplies): "Yard full. The owner shows approved certificates."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 6,290 | held 6,290 | Stable civil works supplies; bureau certificates approved; no raise due to desk over funds. | Statement: receipts stable around 580-610, drawn increased to 6290; Visit: Yard full, owner shows approved certificates; Features: utilization 1.0, credit falls 4 weeks, suppliers waiting 592 | feed_need: suppliers waiting 592.0 / weeks over limit 0.0 / drawn growing 374 a week / last year's rise over the same weeks 77 / purchase lot 0, rated amber: rai; funds: desk exposure would be 61349, limit 54367; cut to 6290 |
| B03 Building materials | 8,119 | held 6,845 | Amber risk; staged funding only; main customer slowed; hold limit and watch receipts and suppliers waiting. | Statement: drawn above limit at 8119, weeks over limit 2; Visit: yard full, owner shows list of small builders and truck quote; Features: credit falls 7 weeks in a row, suppliers waiting 821 | staged_request: asks 9990 to reach new buyers: step 10% of the extra (first tenth): 6845 -> 7160; feed_need: suppliers waiting 821.0 / weeks over limit 2.0 / drawn growing 451 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 9834 is more than 25% from 6845; cut to 8556; funds: desk exposure would be 60421, limit 54367; cut to 8119; desk: the desk refused: over_the_desk_funds |
| B06 Coffee export | 2,925 | held 4,255 | Green risk; coffee exporter with signed contract; fund season peak within max move but no raise due to desk over funds. | Statement: drawn steady ~2900, utilization 0.69; Visit: washing station ready; contract in office; Features: season peak 6768, lot 1748 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 6768 / purchase lot 1748, rated green: r; move_size: asked 12586 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 61048, limit 54367; cut to 4255 |
| B07 Coffee export | 2,934 | held 4,255 | Amber risk; coffee exporter with signed contract and buyer advance; hold limit near drawn; ask for security early. | Statement: drawn ~2900, utilization 0.69; Visit: washing station ready; contract and buyer advance slip in office; Features: season peak 6776, lot 1768 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 6776 / purchase lot 1768, rated green: r; move_size: asked 12626 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 61048, limit 54367; cut to 4255 |
| B08 School supplies | 1,417 | held 5,025 | Low utilization borrower; trimmed unused limit to drawn plus week's need; green risk. | Statement: drawn increased slowly to 1417, utilization 0.28; Visit: shop calm; owner preparing for new school term; Features: season peak 3368 | keep_fed: asked 1417 is under what it will need 5264 (drawn 1417 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 46 a week / last year's rise over the same weeks 3368 / purchase lot 0, rated green: rais; funds: desk exposure would be 60223, limit 54367; cut to 5025 |
| B09 Edible oil | 4,480 | held 5,180 | Green risk; edible oil importer with steady sales; no raise due to desk over funds. | Statement: drawn ~4480, utilization 0.86; Visit: presses at full capacity; new import contracts on desk; Features: season peak 361, lot 263 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -84 a week / last year's rise over the same weeks 0 / purchase lot 263, rated green: rais; funds: desk exposure would be 60022, limit 54367; cut to 5180 |
| B10 Civil works supplies | 6,916 | held 3,899 | Limit cut 25% below drawn due to ongoing failure; security held; harsh step applied previously. | drawn=6916, limit=3899, weeks_over_limit=3; credit_falls_in_a_row=9, drawn_only_up=true; visit w2: Yard full; certificates shown but last not countersigned | no_raise_warned: warning sign seen (week 2: Yard full. The owner shows certificates. The last one isn't countersigned.): no new money, asked 5199 -> 3899 |

### Week 7

Funds 54,367, unallocated -8,116 at the opening. Limits proposed by: models.

- Visit B09 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B02 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 6,663 | held 6,290 | Stable civil works borrower with approved certificates; no raise due to desk over funds. | Statement: receipts stable around 590 weekly, drawn steady at 6290; Visits: yard full, owner shows approved certificates; Features: utilization 1.06, weeks over limit 1, suppliers waiting 754 | feed_need: suppliers waiting 754.0 / weeks over limit 1.0 / drawn growing 336 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 8159 is more than 25% from 6290; cut to 7862; funds: desk exposure would be 63682, limit 54367; cut to 6663; desk: the desk refused: over_the_desk_funds |
| B03 Building materials | 8,821 | held 6,845 | Amber risk; staged funding advised; ask for security early due to slowing main customer and suppliers waiting. | Statement: drawn 6845, weeks over limit 3, suppliers waiting 821; Visits: yard full, owner shows list of small builders and truck quotes; Features: credit falls in a row 8, drawn growth 499, staged request true | staged_request: asks 9990 to reach new buyers: step 10% of the extra (first tenth): 6845 -> 7160; feed_need: suppliers waiting 821.0 / weeks over limit 3.0 / drawn growing 499 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 10607 is more than 25% from 6845; cut to 8556; desk: the desk refused: over_the_desk_funds |
| B06 Coffee export | 2,957 | held 4,255 | Green risk coffee exporter; fund season peak cautiously but no raise due to desk over funds. | Statement: drawn 2925, utilization 0.69; Visits: washing station ready; contract in office; Features: green risk band, season_peak 5073, no suppliers waiting | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 5073 / purchase lot 1748, rated green: r; move_size: asked 10756 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 63547, limit 54367; cut to 4255 |
| B07 Coffee export | 2,969 | held 4,255 | Amber risk coffee exporter; signed contract and buyer advance seen; hold limit near drawn; ask for security early. | Statement: drawn 2934, utilization 0.7; Visits: washing station ready; contract and buyer advance bank slip seen; Features: amber risk band, season_peak 5042, no suppliers waiting | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 5042 / purchase lot 1768, rated green: r; move_size: asked 10757 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 63547, limit 54367; cut to 4255 |
| B08 School supplies | 2,716 | held 5,025 | Amber risk with low utilization; trimmed unused limit to drawn plus week's need. | Statement: drawn 1417, utilization 0.54; Visits: shop calm; owner talks about new school term; Features: amber risk band, drawn growth 357, season_peak 2069 | keep_fed: asked 2716 is under what it will need 5264 (drawn 2716 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 357 a week / last year's rise over the same weeks 2069 / purchase lot 0, rated amber: rai; funds: desk exposure would be 62722, limit 54367; cut to 5025 |
| B09 Edible oil | 4,800 | held 5,180 | Green risk edible oil; steady trade; no raise due to desk over funds. | Statement: drawn 4800, utilization 0.93; Visits: presses at full capacity; new import contracts on desk; Features: green risk band, season_peak 41, no suppliers waiting | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -78 a week / last year's rise over the same weeks 0 / purchase lot 263, rated green: rais; funds: desk exposure would be 62873, limit 54367; cut to 5180 |
| B10 Civil works supplies | 7,371 | held 3,899 | Drawn 7371 above limit; ongoing failure with 10 weeks credit falls; harsh steps already taken; continue stepping limit down 25% weekly. | Credit falls in a row 10 weeks; drawn growth 543%; Harsh steps last 4 weeks = 2; harsh budget left = 0; Visit week 2: yard full; certificates shown but last not countersigned | no_raise_warned: warning sign seen (week 2: Yard full. The owner shows certificates. The last one isn't countersigned.): no new money, asked 5533 -> 3899 |

### Week 8

Funds 54,367, unallocated -10,617 at the opening. Limits proposed by: models.

- Visit B08 (School supplies): "Shop calm. The owner talks about the new school term."
- Visit B06 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 7,188 | held 6,290 | Stable civil works borrower with bureau-approved certificates; no raise due to desk over funds and amber risk band. | Statement: drawn steady around 6290-6663 with bureau certificates shown; Visits: Yard full, certificates approved at weeks 3 and 6; Features: utilization 1.14, weeks over limit 2, suppliers waiting 754 | feed_need: suppliers waiting 754.0 / weeks over limit 2.0 / drawn growing 341 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 8737 is more than 25% from 6290; cut to 7862; funds: desk exposure would be 65658, limit 54367; cut to 7188; desk: the desk refused: over_the_desk_funds |
| B03 Building materials | 9,491 | held 6,845 | Amber risk; staged funding with receipts growing; ask for security early due to exposure and signs; no raise due to desk over funds. | Statement: drawn over limit at 9491, weeks over limit 4, suppliers waiting 821; Visits: Yard full, lists of small builders and truck quotes; Features: credit falls in a row 9, swing 0.37, staged request true | staged_request: asks 9990 to reach new buyers: step 10% of the extra (first tenth): 6845 -> 7160; feed_need: suppliers waiting 821.0 / weeks over limit 4.0 / drawn growing 662 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 11344 is more than 25% from 6845; cut to 8556; desk: the desk refused: over_the_desk_funds |
| B06 Coffee export | 2,989 | held 4,255 | Amber risk coffee exporter with contract and buyer advance; fund season peak cautiously; no raise due to desk over funds. | Statement: drawn 2989, utilization 0.7, season peak 3342; Visits: Washing station ready; contract in office; Features: amber risk band, no suppliers waiting | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 31 a week / last year's rise over the same weeks 3342 / purchase lot 1748, rated amber: r; move_size: asked 8887 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 66048, limit 54367; cut to 4255 |
| B07 Coffee export | 2,992 | held 4,255 | Green risk coffee exporter with signed contract and buyer advance; hold limit near drawn; ask for security early. | Statement: drawn 2992, utilization 0.7, season peak 3296; Visits: Contract and buyer advance bank slip seen; Features: green risk band, no suppliers waiting | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 3296 / purchase lot 1768, rated green: r; move_size: asked 8862 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 66048, limit 54367; cut to 4255 |
| B08 School supplies | 4,017 | held 5,025 | Amber risk with low utilization; trimmed unused limit; no raise; steady profit and no request. | Statement: drawn 4017, utilization 0.8, season peak 779; Visits: Shop calm, owner talks about new school term; Features: amber risk band, credit falls in a row 3 | keep_fed: asked 4017 is under what it will need 5276 (drawn 4017 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 662 a week / last year's rise over the same weeks 779 / purchase lot 0, rated amber: rais; funds: desk exposure would be 65235, limit 54367; cut to 5025 |
| B09 Edible oil | 4,952 | held 5,180 | Limit above drawn; receipts stable with sales up 60% in a year; no security held but new import contracts on desk. | Drawn 4952 below limit 5180, utilization 96%; Sales up 60% in a year, presses at full capacity; No security held, borrower asks for more funds | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5737; asked 4952 -> 5180 |

### Week 9

Funds 54,367, unallocated -10,388 at the opening. Limits proposed by: models.

- Visit B01 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B07 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 3,563 | 6,290 → 4,508 | Stable civil works borrower with bureau-approved certificates; no raise due to desk over funds. | Statement w1-w7 shows steady drawn rising to 6290; Visits w6 and w9: Yard full, owner shows approved certificates; Features: util 0.57, drawn_only_up true, bureau approved certificates | free_funds: raises need 6229 but only -10388 is free: unused room trimmed 6290 -> 4508 (uses 57%) |
| B06 Coffee export | 3,024 | held 4,255 | Green risk coffee exporter with contract and buyer advance; fund season peak cautiously but no raise due to desk over funds. | Code risk band green; Features: season_peak 1577, lot 1748, util 0.71; Visits w5 and w8: Washing station ready, contract in office, waiting buyer confirmation | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 1577 / purchase lot 1748, rated green: r; move_size: asked 6984 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 64037, limit 54367; cut to 4255 |
| B07 Coffee export | 3,030 | held 4,255 | Amber risk coffee exporter with contract and buyer advance; hold limit near drawn; ask for security early. | Code risk band amber; Features: season_peak 1497, lot 1768, util 0.71; Visits w5 and w9: Washing station ready, contract and buyer advance slip in office | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 33 a week / last year's rise over the same weeks 1497 / purchase lot 1768, rated green: r; move_size: asked 6925 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 64037, limit 54367; cut to 4255 |
| B08 School supplies | 5,025 | held 5,025 | Amber risk with low utilization; trimmed unused limit previously; hold steady limit with no raise. | Code risk band amber; Features: util 1.0, drawn_only_up true, suppliers_waiting 297; Statement shows drawn steady at 5025 | feed_need: suppliers waiting 297.0 / weeks over limit 0.0 / drawn growing 902 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 63803, limit 54367; cut to 5025 |
| B09 Edible oil | 5,165 | held 5,180 | Limit near drawn; sales up 60% in a year; no late payments; ask for security due to growth and no security held. | Drawn 5165 of limit 5180; Sales up 60% in a year; No late payments | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5971; asked 5165 -> 5180 |

### Week 10

Funds 54,367, unallocated -8,606 at the opening. Limits proposed by: models.

- Visit B09 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B02 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 687 | 4,508 → 756 | Stable civil works borrower with approved certificates; no raise due to desk over funds and green risk band. | Statement weeks 2-9 show steady drawn around 4792-7188; Visits w6 and w9 confirm yard full and approved certificates; Features util 0.15, weeks 17, code_risk_band green | free_funds: raises need 3010 but only -8606 is free: unused room trimmed 4508 -> 756 (uses 15%) |
| B02 Metal works | 4,579 | held 4,579 | Receipts have fallen steadily for 6 weeks, drawn is pinned at limit, and a large job is stalled; no security held yet. | 6 weeks of falling receipts from 1125 to 1019; Drawn pinned at 4579 for 6 weeks; Visit w10: Workshop busy but one large job stopped at gate | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5519; asked 3663 -> 4579 |
| B06 Coffee export | 3,059 | held 4,255 | Green coffee exporter with contract and buyer advance; no raise due to desk over funds; fund season cautiously. | Statement weeks 2-9 drawn rising from 2799 to 3024; Visits w5 and w8 confirm washing station ready and contract in office; Features util 0.72, lot 1748, code_risk_band green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 0 / purchase lot 1748, rated green: rais; funds: desk exposure would be 60254, limit 54367; cut to 4255 |
| B07 Coffee export | 3,056 | held 4,255 | Amber coffee exporter with contract and buyer advance; hold limit near drawn; ask for security early. | Statement weeks 2-9 drawn rising from 2804 to 3030; Visits w5 and w9 confirm washing station ready and buyer advance slip; Features season_peak 62, code_risk_band amber | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 0 / purchase lot 1768, rated green: rais; funds: desk exposure would be 60273, limit 54367; cut to 4255 |
| B08 School supplies | 5,025 | held 5,025 | Amber risk with credit falls and suppliers waiting; trim unused limit; hold steady; no raise. | Statement weeks 2-8 drawn rising from 1231 to 4017; Visits w4 and w8 shop calm; owner talks about new school term; Features util 1.0, credit_falls_in_a_row 5, suppliers_waiting 384, code_risk_band amber | feed_need: suppliers waiting 384.0 / weeks over limit 0.0 / drawn growing 902 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 60146, limit 54367; cut to 5025 |

### Week 11

Funds 54,367, unallocated -4,854 at the opening. Limits proposed by: models.

- Visit B08 (School supplies): "Shop calm. The owner talks about the new school term."
- Visit B06 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 539 | 756 → 593 | Stable civil works borrower with approved certificates; no raise due to desk over funds. | Statement w8-w10 shows steady receipts from City Water Works Agency.; Visits w6 and w9 confirm yard full and approved certificates.; Features show no weeks over limit and no suppliers waiting. | free_funds: raises need 4216 but only -4854 is free: unused room trimmed 756 -> 593 (uses 71%) |
| B02 Metal works | 4,579 | held 4,579 | Amber risk with stalled large job; cut limit ~20% below drawn and register security early to reduce loss risk. | Statement weeks 3-9 show stable drawn at 4579 with suppliers waiting 461.; Visits w7 and w10 note large job stopped at gate.; Code risk band amber; no raise allowed on red but amber allows cautious cut. | keep_fed: asked 3663 is under what it will need 5544 (drawn 4579 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 461.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; group_cap: group Alemayehu family would be 15704, limit 15262; cut to 5102; funds: desk exposure would be 59581, limit 54367; cut to 4579 |
| B06 Coffee export | 3,082 | held 4,255 | Green risk; coffee exporter with contract and buyer advance; no raise due to desk over funds; fund season cautiously. | Drawn 3082 below limit 4255; utilization 0.72.; Visits w8 and w11 confirm washing station ready and contract in office.; Features show season_peak 1.0 and lot 1748. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 31 a week / last year's rise over the same weeks 0 / purchase lot 1748, rated green: rais; funds: desk exposure would be 60116, limit 54367; cut to 4255 |
| B07 Coffee export | 3,081 | held 4,255 | Amber risk; coffee exporter with contract and buyer advance; hold limit near drawn; ask for security early. | Drawn 3081 below limit 4255; utilization 0.72.; Visits w5 and w9 confirm washing station ready and buyer advance.; Features show season_peak 70 and lot 1768. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 28 a week / last year's rise over the same weeks 0 / purchase lot 1768, rated green: rais; move_size: asked 5334 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 60122, limit 54367; cut to 4255 |
| B08 School supplies | 4,353 | held 5,025 | Amber risk; steady profit; trim unused limit on low utilization; hold steady; no raise. | Drawn 4353 below limit 5025; utilization 0.87.; Visits w8 and w11 show calm shop and owner preparing for new school term.; Features show no weeks over limit and no suppliers waiting. | keep_fed: asked 4600 is under what it will need 6139 (drawn 4353 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 409 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; funds: desk exposure would be 60172, limit 54367; cut to 5025 |

### Week 12

Funds 54,367, unallocated -4,691 at the opening. Limits proposed by: models.

- Visit B01 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B07 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 380 | 593 → 419 | Stable civil works borrower with approved certificates; no raise due to desk over funds. | Statement weeks 4-10 show steady receipts and drawn around 6000; Visits confirm yard full and approved certificates; Features util 0.64, weeks_over_limit 0, no suppliers waiting | free_funds: raises need 3265 but only -4691 is free: unused room trimmed 593 -> 419 (uses 64%) |
| B02 Metal works | 4,579 | held 4,579 | Stalled large job and amber risk; hold limit at drawn and register security early. | Statement weeks 4-10 show stable drawn at 4579; Visits note large job stopped at gate; Features suppliers_waiting 483, weeks_over_limit 0, code_risk_band amber | feed_need: suppliers waiting 483.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; group_cap: group Alemayehu family would be 15729, limit 15262; cut to 5102; funds: desk exposure would be 57977, limit 54367; cut to 4579 |
| B06 Coffee export | 3,120 | held 4,255 | Green risk band coffee exporter; fund season cautiously but no raise due to desk over funds. | Drawn 3120 below limit 4255; utilization 0.73; Visits confirm washing station ready and contract in office; Code risk band green; no suppliers waiting; weeks_over_limit 0 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 33 a week / last year's rise over the same weeks 0 / purchase lot 1748, rated green: rais; move_size: asked 5355 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 58518, limit 54367; cut to 4255 |
| B07 Coffee export | 3,122 | held 4,255 | Amber risk band coffee exporter with signed contract and buyer advance; hold limit near drawn and ask for security early. | Drawn 3122 below limit 4255; utilization 0.73; Visits confirm washing station ready, contract and buyer advance seen; Code risk band amber; weeks_over_limit 0; season_peak 64 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 46 / purchase lot 1768, rated amber: rai; move_size: asked 5430 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 58518, limit 54367; cut to 4255 |
| B08 School supplies | 3,268 | 5,025 → 3,595 | Low utilization borrower; trim unused limit; hold steady; no raise. | Drawn 3268 below limit 5025; utilization 0.65; Visits show calm shop and steady receipts; Code risk band green; no suppliers waiting; weeks_over_limit 0 | keep_fed: asked 3268 is under what it will need 3595 (drawn 3268 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o |
| B09 Edible oil | 4,457 | held 5,180 | Receipts stable with no falling trend; drawn near limit; growth and no security held require security registration. | Receipts stable around 1500-1600 weekly, no 3+ weeks fall or 15%+ drop; Drawn 4457 close to limit 5180, weeks_pinned 2 but drawn growth negative; Past visits w7 and w10 confirm presses at full capacity and new import contracts | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5509; asked 4457 -> 5180 |

### Week 13

Funds 54,367, unallocated -3,087 at the opening. Limits proposed by: models.

- Visit B09 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B02 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 249 | 419 → 274 | Stable civil works borrower with approved certificates; no raise due to desk over funds. | Statement w5-w11 shows steady receipts and draws around 6290-7188; Visits w9 and w12 confirm yard full and approved certificates; Notes indicate stable borrower with no raise due to over funds | free_funds: raises need 3372 but only -3087 is free: unused room trimmed 419 -> 274 (uses 59%) |
| B02 Metal works | 4,579 | held 4,579 | Stalled large job; hold limit at drawn and register security early due to risk. | Statement w5-w11 shows drawn steady at 4579; Visit w10 and w13 note workshop busy but one large job stopped; Notes recommend holding limit and registering security early | feed_need: suppliers waiting 490.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; group_cap: group Alemayehu family would be 15736, limit 15262; cut to 5102; funds: desk exposure would be 56755, limit 54367; cut to 4579 |
| B06 Coffee export | 3,158 | held 4,255 | Amber risk coffee exporter; no raise due to desk over funds; fund season cautiously. | Statement shows drawn rising from 2894 to 3120; Visits confirm washing station ready and contract in office; Notes recommend cautious funding; no raise due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 0 / purchase lot 1748, rated amber: rais; move_size: asked 5397 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 57296, limit 54367; cut to 4255 |
| B07 Coffee export | 3,150 | held 4,255 | Green risk coffee exporter with signed contract and buyer advance; hold limit near drawn; ask for security early. | Statement shows drawn rising from 2899 to 3122; Visits confirm washing station ready and buyer's advance in bank; Notes recommend holding limit and asking for security early | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 71 / purchase lot 1768, rated green: rai; move_size: asked 5488 is more than 25% from 4255; cut to 5319; funds: desk exposure would be 57296, limit 54367; cut to 4255 |
| B08 School supplies | 2,217 | 3,595 → 2,518 | Low utilization borrower; trim unused limit; hold limit steady; no raise. | Statement shows drawn fluctuating around 1417 to 4353; Visits note calm shop and new school term; Notes recommend trimming unused limit and holding steady | keep_fed: asked 2217 is under what it will need 2518 (drawn 2217 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o |
| B09 Edible oil | 4,589 | held 5,180 | Receipts stable or rising, presses at full capacity, new contracts arriving; no sign of failure. | w13 visit: Presses at full capacity, new import contracts on desk; Statements show sales up 60% in a year, no receipt falls | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5516; asked 4589 -> 5180 |
