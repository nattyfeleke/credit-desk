# P16: P16: season and lot raise only once they show

- **Run:** [01a2d0d4-dd82-7493-8478-f5ec78fa676b](https://simhours.10academy.org/play/runs/01a2d0d4-dd82-7493-8478-f5ec78fa676b) (practice)
- **Version that played:** commit `ab2392c`
- **Score:** 0
- **Who proposed the limits:** models, every week
- **Stopped trading by the valuation:** Civil works supplies B01 (week 7), General wholesale B03 (week 7), Building materials B10 (week 8), Steel and cement wholesale B06 (week 9), Metal works B07 (week 24)
- **Book value, our estimate:** -13,825 thousand birr (method in `desk/report.py`; not the grader's figure)

**Changed before this run**
- A season or a lot raises only once drawn rises or the limit is nearly used; a lot after a clean visit

**What it taught**
- 0 of 14 again in the 60,357 world: the week-1 coffee raises were gone, still wrong from week 1
- Moves land 28-42 s after each tick while the reply timeout is 20 s: the book may be read before our moves

## Borrowers

| Borrower | Business | Opening limit | Highest limit | Highest drawn | Limit wk 13 | Security asked | Result |
|---|---|---|---|---|---|---|---|
| B01 Alemu and Sons | Civil works supplies | 6,398 | 6,398 | 8,013 | 5,314 | week 5 | stopped week 7 |
| B02 Fikru and Daughters | Coffee export | 4,328 | 5,221 | 5,221 | 4,966 | no | trading |
| B03 Tesfaye Enterprise | General wholesale | 7,716 | 7,716 | 8,533 | 7,057 | week 1 | stopped week 7 |
| B04 Haile Brothers | Civil works supplies | 6,398 | 8,399 | 7,716 | 249 | no | trading |
| B05 Desta Enterprise | School supplies | 5,646 | 5,646 | 5,063 | 3,626 | no | trading |
| B06 Yonas PLC | Steel and cement wholesale | 7,151 | 7,151 | 8,518 | 5,794 | week 1 | stopped week 9 |
| B07 Lemlem PLC | Metal works | 5,269 | 5,269 | 4,799 | 4,799 | no | stopped week 24 |
| B08 Genet PLC | Edible oil | 5,269 | 7,500 | 5,945 | 5,955 | no | trading |
| B09 Birtukan PLC | Coffee export | 4,328 | 4,328 | 3,171 | 4,328 | no | trading |
| B10 Negash and Family | Building materials | 6,963 | 8,281 | 11,412 | 8,281 | no | stopped week 8 |

## Outlooks beside what happened

| Borrower | Business | Week 2 | Week 6 | Week 10 | What happened |
|---|---|---|---|---|---|
| B01 | Civil works supplies | 90% | 90% | 95% | stopped week 7 |
| B02 | Coffee export | 10% | 10% | 10% | still trading |
| B03 | General wholesale | 90% | 90% | 95% | stopped week 7 |
| B04 | Civil works supplies | 10% | 10% | 10% | still trading |
| B05 | School supplies | 15% | 15% | 25% | still trading |
| B06 | Steel and cement wholesale | 90% | 90% | 95% | stopped week 9 |
| B07 | Metal works | 15% | 15% | 25% | stopped week 24 |
| B08 | Edible oil | 10% | 10% | 10% | still trading |
| B09 | Coffee export | 10% | 10% | 10% | still trading |
| B10 | Building materials | 60% | 76% | 95% | stopped week 8 |

Brier score (0 is perfect, 0.25 is a coin toss): week 2: 0.098, week 6: 0.087, week 10: 0.068.

## Decisions, week by week

Limits the desk changed or tried to change, visits and security. Borrowers not listed were held at their limit. Every decision, held ones included, is in `desk.jsonl`.

### Week 1

Funds 60,357, unallocated 891 at the opening. Limits proposed by: models.

- Visit B03 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."
- Visit B06 (Steel and cement wholesale): "Yard busy. The clerk keeps a list of builders and contractors who buy on three weeks' credit."

- Security registered: B06 (Steel and cement wholesale)
- Security registered: B03 (General wholesale)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Coffee export | 2,823 | held 4,328 | Green risk band, utilization 65%, steady receipts, large season peak and rise, fund additional lots for coffee export season within 25% max move. | statement: receipts ~140-160, drawn ~160; features: util 0.65, season_peak 10493, lot 1782 | raise_needs_need: no suppliers waiting, not over its limit, no growth, season or lot ahead: asked 4700, held at 4328 |
| B03 General wholesale | 7,057 | 7,716 → 7,057 | Limit cut to drawn as receipts stable but stock below stock list; shop tidy but fewer cartons seen. | statement: weekly receipts stable around 1350, drawn steady near 7057; visit_this_week: shop open and tidy, fewer cartons than stock list | – |
| B05 School supplies | 1,223 | 5,646 → 5,063 | Amber risk band with low utilization (22%) and credit falling 4 weeks in a row; trim unused limit early to preserve funds. | features: util 0.22, credit_falls_in_a_row 4; statement: drawn 1223, limit 5646 | free_funds: raises need 1051 but only 891 is free: unused room trimmed 5646 -> 5063 (uses 22%) |
| B06 Steel and cement wholesale | 5,928 | 7,151 → 5,928 | Limit cut to drawn; steady receipts and drawn, buyers on credit noted, no request or signs of trouble. | statement: weekly receipts stable around 3050, drawn steady near 5928; visit_this_week: yard busy, clerk tracks buyers on 3 weeks credit | – |
| B08 Edible oil | 4,610 | 5,269 → 6,000 | Green risk band, utilization 87%, sales up 60%, new spend flagged; raise limit within 25% max move to fund edible oil lots. | statement: drawn ~1800, util 0.87; features: new_spend true, season_peak 935, lot 265 | – |
| B09 Coffee export | 2,823 | held 4,328 | Green risk band, utilization 65%, steady receipts, large season peak and rise; raise limit within 25% max move for coffee export season. | statement: drawn ~160, util 0.65; features: season_peak 10612, lot 1807 | raise_needs_need: no suppliers waiting, not over its limit, no growth, season or lot ahead: asked 4700, held at 4328 |
| B10 Building materials | 5,928 | 6,963 → 7,283 | Amber risk band, utilization 85%, credit falling but no weeks over limit; no new spend; maintain limit with staged request caution. | statement: drawn ~1180, util 0.85; features: credits_change -0.08, staged_request true | staged_request: asks 10162 to reach new buyers: step 10% of the extra (first tenth): 6963 -> 7283 |

### Week 2

Funds 60,357, unallocated 2,305 at the opening. Limits proposed by: models.

- Visit B10 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B01 (Civil works supplies): "Yard full. The owner shows certificates. The last one isn't countersigned."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 5,314 | 6,398 → 5,314 | Receipts have fallen sharply for 7 weeks in a row, drawn rose by 704, yard full but last certificate not countersigned, indicating trouble. Cut limit to drawn to stop further exposure. | 7 weeks credit falls in a row; Drawn growth +704 while limit 6398; Visit w2: Yard full, last certificate not countersigned | red_freeze: rated red (week 2: Yard full. The owner shows certificates. The last one isn't countersigned.): no new money, limit 6398 -> drawn 5314; the room goes  |
| B02 Coffee export | 2,850 | 4,328 → 5,221 | Green risk band with growing credits and season peak; raise limit cautiously to fund coffee export season lots. | features: credits_change=3.04, season_peak=10466, utilization=0.66; code_risk_band: green; statement: steady receipts and drawn growth | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 27 a week / last year's rise over the same weeks 10440 / purchase lot 1782, rated green: ; move_size: asked 16580 is more than 25% from 4328; cut to 5410; funds: desk exposure would be 60546, limit 60357; cut to 5221 |
| B04 Civil works supplies | 4,874 | 6,398 → 7,998 | Green risk band with stable credits and no new spend; no change to limit. | code_risk_band: green; features: credits_change=0.06, utilization=0.76; statement: stable receipts and drawn growth | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 546 a week / last year's rise over the same weeks 3156 / purchase lot 0, rated green: rai; move_size: asked 8833 is more than 25% from 6398; cut to 7998 |
| B06 Steel and cement wholesale | 5,794 | 5,928 → 5,794 | Limit close to drawn, receipts stable with slight fall, security held, steady profit, no request. Hold limit at drawn and register security early due to credit risk from buyers. | Drawn 5794 close to limit 5928; Credit falls -5%, 1 week in a row; Visit w1: Yard busy, buyers on 3 weeks credit | red_freeze: rated red (week 1: Yard busy. The clerk keeps a list of builders and contractors who buy on three wee): no new money, limit 5928 -> drawn 5794; the ro |
| B07 Metal works | 4,362 | 5,269 → 4,799 | Amber risk band with credit falls; maintain limit and monitor credit closely. | code_risk_band: amber; features: credit_falls_in_a_row=6, utilization=0.83; statement: stable drawn growth | free_funds: raises need 29352 but only 2305 is free: unused room trimmed 5269 -> 4799 (uses 83%) |
| B08 Edible oil | 4,897 | 6,000 → 7,500 | Green risk band with strong sales growth and new spend; raise limit to fund edible oil lots. | code_risk_band: green; features: new_spend=true, drawn_growth=287, utilization=0.82; statement: steady receipts and drawn | – |
| B09 Coffee export | 2,861 | held 4,328 | Green risk band with steady credits and season peak; raise limit cautiously for coffee export season. | code_risk_band: green; features: credits_change=0.01, season_peak=10574, utilization=0.66; statement: steady drawn growth | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 38 a week / last year's rise over the same weeks 10507 / purchase lot 1807, rated green: ; move_size: asked 16693 is more than 25% from 4328; cut to 5410; funds: desk exposure would be 61439, limit 60357; cut to 4328 |
| B10 Building materials | 7,007 | held 7,283 | Amber risk band with staged request; maintain limit and monitor spending and receipts closely. | code_risk_band: amber; features: utilization=0.96, staged_request=true; visit: yard full, list of small builders and truck quote | staged_request: asks 10162 to reach new buyers: step 35% of the extra (account shows new spending or it is short): 7283 -> 8083; funds: desk exposure would be 61157, limit 60357; cut to 7283 |

### Week 3

Funds 60,357, unallocated 0 at the opening. Limits proposed by: models.

- Visit B04 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B08 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B04 Civil works supplies | 5,438 | 7,998 → 8,399 | Green risk with stable receipts and approved certificates; maintain limit. | Statement: drawn rising from 4328 to 4874; credits stable +0.03; Visit w3: Yard full with approved certificates; Code risk band green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 555 a week / last year's rise over the same weeks 2592 / purchase lot 0, rated green: rai; funds: desk exposure would be 60791, limit 60357; cut to 8399 |
| B05 School supplies | 1,308 | held 5,063 | Amber risk with low utilization and credit falls; trimmed unused limit to drawn plus week's need. | Utilization 0.26; drawn 1308 vs limit 5063; Credit falls 6 weeks in a row; Notes: trimmed unused limit due to low utilization | keep_fed: asked 1308 is under what it will need 5254 (drawn 1308 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 42 a week / last year's rise over the same weeks 3468 / purchase lot 0, rated amber: rais; funds: desk exposure would be 60548, limit 60357; cut to 5063 |
| B08 Edible oil | 5,050 | 7,500 → 6,101 | Green risk with rising sales and new import contracts; raise limit cautiously for edible oil season. | Statement: drawn 5050 vs limit 7500; credits stable; Visit w3: Presses at full capacity; new import contracts on desk; Notes: green risk; raised limit for edible oil season | free_funds: raises need 14405 but only 0 is free: unused room trimmed 7500 -> 6101 (uses 67%) |
| B09 Coffee export | 2,887 | held 4,328 | Green risk with steady receipts and cautious raise for coffee export season; maintain limit. | Statement: drawn 2887 vs limit 4328; credits stable +0.02; Notes: green risk; cautious raise for coffee season | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 10496 / purchase lot 1807, rated green: ; move_size: asked 16709 is more than 25% from 4328; cut to 5410; funds: desk exposure would be 61439, limit 60357; cut to 4328 |
| B10 Building materials | 7,283 | 7,283 → 8,281 | Amber risk with staged request; maintain limit and monitor new buyers and trucks. | Statement: drawn 7283 vs limit 7283; credits falling -0.09; Notes: staged request; amber risk; suppliers waiting 245; Visit w2: Yard full; list of small builders and truck quote shown | staged_request: asks 10162 to reach new buyers: step 35% of the extra (account shows new spending or it is short): 7283 -> 8083; feed_need: suppliers waiting 245.0 / weeks over limit 0.0 / drawn growing 678 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais |

### Week 4

Funds 60,357, unallocated -874 at the opening. Limits proposed by: models.

- Visit B02 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B05 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B04 Civil works supplies | 5,991 | 8,399 → 8,282 | Amber risk with bureau-approved certificates; stable receipts; maintain limit. | statement: drawn rising to 5438, bureau approved certificates; notes: stable civil works borrower; green risk now; code_risk_band: amber | free_funds: raises need 13766 but only -874 is free: unused room trimmed 8399 -> 8282 (uses 71%) |
| B05 School supplies | 1,344 | held 5,063 | Green risk with low utilization and credit falls; trimmed unused limit; hold drawn. | features: util 0.27, drawn 1344, limit 5063; notes: trimmed unused limit due to low utilization and credit falls; code_risk_band: green | keep_fed: asked 1344 is under what it will need 5304 (drawn 1344 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 40 a week / last year's rise over the same weeks 3477 / purchase lot 0, rated green: rais; funds: desk exposure would be 61355, limit 60357; cut to 5063 |
| B08 Edible oil | 5,327 | held 6,101 | Green risk with increased sales and new import contracts; raise limit cautiously for edible oil season. | statement: drawn 5327, new import contracts arriving next month; notes: green risk; raise limit for edible oil season; code_risk_band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 239 a week / last year's rise over the same weeks 0 / purchase lot 265, rated green: rais; funds: desk exposure would be 61165, limit 60357; cut to 6101 |
| B09 Coffee export | 2,914 | held 4,328 | Green risk with steady profit and no late payments; maintain limit; cautious raise for coffee season. | statement: drawn 2914, util 0.67; notes: green risk; cautious raise for coffee season; code_risk_band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 10464 / purchase lot 1807, rated green: ; move_size: asked 16704 is more than 25% from 4328; cut to 5410; funds: desk exposure would be 62196, limit 60357; cut to 4328 |
| B10 Building materials | 8,281 | held 8,281 | Amber risk with staged request; maintain limit; monitor staged request and suppliers waiting. | statement: drawn 8281, suppliers_waiting=245; notes: amber risk; staged request; profit up 14%; code_risk_band: amber | staged_request: asks 10162 to reach new buyers: step 66% of the extra (account shows new spending or it is short): 8281 -> 9081; feed_need: suppliers waiting 245.0 / weeks over limit 0.0 / drawn growing 784 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 62212, limit 60357; cut to 8281 |

### Week 5

Funds 60,357, unallocated -2,080 at the opening. Limits proposed by: models.

- Visit B07 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B09 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

- Security registered: B01 (Civil works supplies)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Coffee export | 5,204 | held 5,221 | Amber risk with signed contract and buyer's advance; fund coffee export season cautiously; no raise allowed due to desk over funds. | Statement: contract and buyer's advance confirmed; Features: season_peak=6294, lot=1782, code_risk_band=amber; Notes: cautious funding for coffee season; no security needed | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 595 a week / last year's rise over the same weeks 6294 / purchase lot 1782, rated amber: ; move_size: asked 14609 is more than 25% from 5221; cut to 6526; funds: desk exposure would be 63176, limit 60357; cut to 5221 |
| B04 Civil works supplies | 6,560 | 8,282 → 7,716 | Amber risk with approved certificates and bureau payment pending; carry limit until payment; no raise due to over funds. | Statement: certificates approved; bureau payment pending; Features: credits_falls_in_a_row=3, season_peak=454; Notes: carry limit until bureau pays | free_funds: raises need 22504 but only -2080 is free: unused room trimmed 8282 -> 7716 (uses 79%) |
| B05 School supplies | 1,391 | held 5,063 | Green risk with low utilization and credit falls; trimmed unused limit to drawn plus week's need; no raise. | Features: util=0.27, credits_change=0.04, drawn=1391; Notes: trimmed unused limit; steady profit; no request | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 42 a week / last year's rise over the same weeks 3430 / purchase lot 0, rated green: rais; funds: desk exposure would be 62112, limit 60357; cut to 5063 |
| B08 Edible oil | 5,625 | held 6,101 | Green risk with increased sales; new import contracts; raise limit for edible oil season not allowed due to over funds; hold current limit. | Statement: sales up 60%, new import contracts; Features: util=0.92, lot=265, drawn=5625; Notes: green risk; raise limit cautiously but no raise allowed now | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 254 a week / last year's rise over the same weeks 0 / purchase lot 265, rated green: rais; funds: desk exposure would be 62250, limit 60357; cut to 6101 |
| B09 Coffee export | 2,942 | held 4,328 | Amber risk with stable receipts and contract ready; cautious raise for coffee season not allowed due to over funds; hold limit. | Statement: contract in office; washing station ready; Features: credits_change=-0.03, drawn=2942; Notes: cautious raise advised but no raise allowed | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 8748 / purchase lot 1807, rated amber: r; move_size: asked 14847 is more than 25% from 4328; cut to 5410; funds: desk exposure would be 62953, limit 60357; cut to 4328 |
| B10 Building materials | 8,490 | held 8,281 | Amber risk with staged request and suppliers waiting; maintain limit; monitor closely; no raise due to over funds. | Statement: drawn 8490 over limit 1 week; suppliers_waiting=835; Features: credits_falls_in_a_row=4, staged_request=true; Notes: monitor staged request; no raise allowed | staged_request: asks 10162 to reach new buyers: step 66% of the extra (account shows new spending or it is short): 8281 -> 9081; feed_need: suppliers waiting 835.0 / weeks over limit 1.0 / drawn growing 640 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 63639, limit 60357; cut to 8490; desk: the desk refused: over_the_desk_funds |

### Week 6

Funds 60,357, unallocated -3,626 at the opening. Limits proposed by: models.

- Visit B10 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B04 (Civil works supplies): "Yard full. The owner shows approved certificates."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Coffee export | 5,221 | held 5,221 | Amber risk with signed contract and buyer's advance; fund coffee season cautiously but no raise due to desk over funds. | statement: steady drawn near limit; contract and buyer's advance confirmed; notes: cautious funding advised; no raise due to over funds; features: season_peak 4596, lot 1782 | feed_need: suppliers waiting 25.0 / weeks over limit 0.0 / drawn growing 593 a week / last year's rise over the same weeks 4596 / purchase lot 1782, rated amber:; move_size: asked 12787 is more than 25% from 5221; cut to 6526; funds: desk exposure would be 65288, limit 60357; cut to 5221 |
| B05 School supplies | 1,465 | held 5,063 | Amber risk with low utilization and credit falls; trimmed unused limit; hold limit at drawn; no raise. | features: utilization 0.29; weeks_over_limit 0; no suppliers waiting; notes: trimmed unused limit; hold drawn; no raise | keep_fed: asked 1465 is under what it will need 5304 (drawn 1465 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 54 a week / last year's rise over the same weeks 3356 / purchase lot 0, rated amber: rais; funds: desk exposure would be 64224, limit 60357; cut to 5063 |
| B07 Metal works | 4,789 | held 4,799 | Limit equals drawn; receipts falling 3 weeks in a row; no security held; workshop busy but one large job stopped. | Limit 4799, drawn 4789 (limit approx drawn); Credit falls 3 weeks in a row; No security held | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5268; asked 4789 -> 4799 |
| B08 Edible oil | 5,816 | held 6,101 | Green risk with new import contracts; raised limit previously for edible oil season; hold limit due to desk over funds. | statement: drawn rising steadily; no weeks over limit; no suppliers waiting; notes: green risk; raise limit for season; hold limit now due to over funds; features: new_spend true; lot 265 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 230 a week / last year's rise over the same weeks 0 / purchase lot 265, rated green: rais; funds: desk exposure would be 64572, limit 60357; cut to 6101 |
| B09 Coffee export | 2,972 | held 4,328 | Green risk with cautious funding for coffee season; no raise due to desk over funds; no security held. | statement: drawn stable below limit; no weeks over limit; no suppliers waiting; notes: green risk; cautious raise blocked by over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 28 a week / last year's rise over the same weeks 6967 / purchase lot 1807, rated green: r; move_size: asked 12921 is more than 25% from 4328; cut to 5410; funds: desk exposure would be 65065, limit 60357; cut to 4328 |
| B10 Building materials | 9,288 | held 8,281 | Amber risk with staged request; drawn above limit; hold limit at drawn; monitor suppliers waiting and staged request; no security held. | statement: drawn 9288 above limit 8281; weeks_over_limit 2; suppliers_waiting 835; visit: Yard full; list of small builders and truck quote shown; notes: amber risk; maintain limit; monitor staged request | staged_request: asks 10162 to reach new buyers: step 66% of the extra (account shows new spending or it is short): 8281 -> 9081; feed_need: suppliers waiting 835.0 / weeks over limit 2.0 / drawn growing 570 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 11136 is more than 25% from 8281; cut to 10351; funds: desk exposure would be 65046, limit 60357; cut to 9288; desk: the desk refused: over_the_desk_funds |

### Week 7

Funds 60,357, unallocated -5,063 at the opening. Limits proposed by: models.

- Visit B08 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B02 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Coffee export | 5,221 | held 5,221 | Amber risk with signed contract and buyer's advance; fund coffee lots but no raise due to desk over funds. | statement: drawn steady at 5221; features: signed contract and buyer's advance present, code_risk_band=amber; notes: fund coffee season cautiously; no raise due to over funds | feed_need: suppliers waiting 67.0 / weeks over limit 0.0 / drawn growing 20 a week / last year's rise over the same weeks 2872 / purchase lot 1782, rated amber: ; move_size: asked 10937 is more than 25% from 5221; cut to 6526; funds: desk exposure would be 66579, limit 60357; cut to 5221 |
| B05 School supplies | 2,774 | held 5,063 | Amber risk with low utilization; trimmed unused limit; hold limit at drawn; no raise due to over funds. | statement: drawn steady around 1300-1400; features: util=0.55, code_risk_band=amber; notes: trimmed unused limit; hold drawn | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 366 a week / last year's rise over the same weeks 2047 / purchase lot 0, rated amber: rai; funds: desk exposure would be 65515, limit 60357; cut to 5063 |
| B07 Metal works | 4,799 | held 4,799 | Amber risk with credit falls; no security held; hold limit at drawn; ask for security early; step down harshly if receipts fall. | statement: drawn rising from 4234 to 4652; features: credit_falls_in_a_row=4, code_risk_band=amber; notes: hold limit; ask for security; monitor receipts | feed_need: suppliers waiting 100.0 / weeks over limit 0.0 / drawn growing 92 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raise; funds: desk exposure would be 65864, limit 60357; cut to 4799 |
| B08 Edible oil | 4,756 | 6,101 → 5,955 | Green risk with new import contracts; edible oil season; no raise due to desk over funds; hold limit. | statement: drawn rising from 4610 to 5625; features: code_risk_band=green, new contracts on desk; notes: hold limit due to over funds | free_funds: raises need 16768 but only -5063 is free: unused room trimmed 6101 -> 5955 (uses 78%) |
| B09 Coffee export | 3,002 | held 4,328 | Green risk with coffee export season; cautious funding; no raise due to desk over funds; hold limit. | statement: drawn rising from 2823 to 2972; features: code_risk_band=green, coffee export season; notes: hold limit; cautious funding | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 29 a week / last year's rise over the same weeks 5106 / purchase lot 1807, rated green: r; move_size: asked 10907 is more than 25% from 4328; cut to 5410; funds: desk exposure would be 66356, limit 60357; cut to 4328 |
| B10 Building materials | 10,004 | held 8,281 | Amber risk with staged request; drawn above limit; hold limit at drawn; monitor suppliers waiting; ask for security early. | statement: drawn rising from 8281 to 10004; features: weeks_over_limit=3, suppliers_waiting=835, code_risk_band=amber; notes: staged request; hold limit at drawn | staged_request: asks 10162 to reach new buyers: step 66% of the extra (account shows new spending or it is short): 8281 -> 9081; feed_need: suppliers waiting 835.0 / weeks over limit 3.0 / drawn growing 680 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 11923 is more than 25% from 8281; cut to 10351; funds: desk exposure would be 65621, limit 60357; cut to 10004; desk: the desk refused: over_the_desk_funds |

### Week 8

Funds 60,357, unallocated -6,761 at the opening. Limits proposed by: models.

- Visit B05 (School supplies): "Shop calm. The owner talks about the new school term."
- Visit B07 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Coffee export | 5,221 | held 5,221 | Amber risk with signed contract and buyer's advance; fund coffee lots cautiously; no raise due to desk over funds. | statement: drawn stable at 5221; features: signed contract and buyer's advance, code_risk_band=amber; desk caps: over_funds true, no raises allowed | feed_need: suppliers waiting 97.0 / weeks over limit 0.0 / drawn growing 11 a week / last year's rise over the same weeks 1135 / purchase lot 1782, rated amber: ; move_size: asked 9059 is more than 25% from 5221; cut to 6526; funds: desk exposure would be 68423, limit 60357; cut to 5221 |
| B04 Civil works supplies | 7,716 | held 7,716 | Amber risk with approved bureau certificates; carry limit until bureau pays; no raise due to over funds. | statement: drawn stable at 7716; features: bureau approved certificates, code_risk_band=amber; desk caps: over_funds true, no raises allowed | feed_need: suppliers waiting 482.0 / weeks over limit 0.0 / drawn growing 431 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 68420, limit 60357; cut to 7716 |
| B05 School supplies | 4,085 | held 5,063 | Amber risk with low utilization; trimmed unused limit; hold drawn; no raise due to over funds. | statement: drawn 4085 below limit 5063; features: util=0.81, code_risk_band=amber; notes: trimmed unused limit, hold drawn | keep_fed: asked 4085 is under what it will need 5317 (drawn 4085 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 685 a week / last year's rise over the same weeks 748 / purchase lot 0, rated amber: rais; funds: desk exposure would be 67372, limit 60357; cut to 5063 |
| B07 Metal works | 4,799 | held 4,799 | Drawn equals limit; receipts falling 5 weeks in a row; visit shows stopped large job; no security held; step down harshly to reduce loss risk. | drawn 4799 equals limit 4799; credit_falls_in_a_row 5; visit w8: Workshop busy; one large job stopped at gate | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5508; asked 3839 -> 4799 |
| B09 Coffee export | 3,020 | held 4,328 | Green risk with steady profit; cautious funding for coffee season; hold limit due to over funds; no raise allowed. | statement: drawn 3020 below limit 4328; features: code_risk_band=green, season_peak=3405; desk caps: over_funds true, no raises allowed | keep_fed: asked 3020 is under what it will need 9056 (drawn 3020 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 26 a week / last year's rise over the same weeks 3405 / purchase lot 1807, rated green: r; move_size: asked 9056 is more than 25% from 4328; cut to 5410; funds: desk exposure would be 68200, limit 60357; cut to 4328 |
| B10 Building materials | 10,718 | held 8,281 | Amber risk with staged request and suppliers waiting; drawn above limit; hold limit at drawn; ask for security early; no raise due to over funds. | statement: drawn 10718 above limit 8281; features: staged_request=true, suppliers_waiting=835, code_risk_band=amber; notes: ask for security early | staged_request: asks 10162 to reach new buyers: step 66% of the extra (account shows new spending or it is short): 8281 -> 9081; feed_need: suppliers waiting 835.0 / weeks over limit 4.0 / drawn growing 609 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 12709 is more than 25% from 8281; cut to 10351; desk: the desk refused: over_the_desk_funds |

### Week 9

Funds 60,357, unallocated -8,389 at the opening. Limits proposed by: models.

- Visit B04 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B09 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Coffee export | 5,221 | held 5,221 | Amber risk with signed contract and buyer's advance; healthy utilization and no weeks over limit; hold limit due to desk over funds. | features: protect=signed contract and buyer's advance; util=1.0; weeks_over_limit=0; notes: amber risk; fund coffee season cautiously; no raise due to over funds | feed_need: suppliers waiting 141.0 / weeks over limit 0.0 / drawn growing 4 a week / last year's rise over the same weeks 1632 / purchase lot 1782, rated amber: ; move_size: asked 9654 is more than 25% from 5221; cut to 6526; funds: desk exposure would be 67112, limit 60357; cut to 5221 |
| B04 Civil works supplies | 3,797 | 7,716 → 4,777 | Amber risk with approved bureau certificates; no weeks over limit; carry limit until bureau pays; no raise due to desk over funds. | features: bureau certificates approved; weeks_over_limit=0; notes: amber risk; carry limit until bureau pays; no raise | free_funds: raises need 8275 but only -8389 is free: unused room trimmed 7716 -> 4777 (uses 49%) |
| B05 School supplies | 5,063 | held 5,063 | Amber risk with low utilization and suppliers waiting; no request; trimmed unused limit; hold limit at drawn. | features: util=1.0, suppliers_waiting=335, weeks_over_limit=0; notes: amber risk, low utilization, trimmed unused limit, hold drawn | feed_need: suppliers waiting 335.0 / weeks over limit 0.0 / drawn growing 918 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 66682, limit 60357; cut to 5063 |
| B07 Metal works | 4,799 | held 4,799 | Drawn equals limit but receipts fallen 6 weeks in a row; workshop busy but one large job stopped; no security held; step down harshly and request security. | credit_falls_in_a_row=6, drawn=4799 equals limit=4799; past visits w5,w8: workshop busy but one large job stopped; notes w6-w8: ask for security; step down harshly if receipts fall | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5625; asked 3839 -> 4799 |
| B08 Edible oil | 5,317 | held 5,955 | Green risk with new contracts and healthy utilization; no raise due to desk over funds; hold limit. | features: green risk, util=0.89, new_spend=true; notes: green risk; hold limit due to over funds; new contracts | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -77 a week / last year's rise over the same weeks 0 / purchase lot 265, rated green: rais; funds: desk exposure would be 65993, limit 60357; cut to 5955 |
| B09 Coffee export | 3,053 | held 4,328 | Green risk with contract and washing station ready; cautious funding; no raise due to desk over funds; hold limit. | features: green risk, contract in office, washing station ready; notes: green risk, cautious funding, hold limit due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 28 a week / last year's rise over the same weeks 1602 / purchase lot 1807, rated green: r; move_size: asked 7109 is more than 25% from 4328; cut to 5410; funds: desk exposure would be 66889, limit 60357; cut to 4328 |

### Week 10

Funds 60,357, unallocated -6,262 at the opening. Limits proposed by: models.

- Visit B08 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B02 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Coffee export | 2,706 | 5,221 → 4,966 | Amber risk with signed contract and buyer's advance; no raise allowed due to desk over funds; hold limit to fund coffee season cautiously. | statement: drawn stable at 5221; features: signed contract and buyer's advance present; code_risk_band: amber | free_funds: raises need 3432 but only -2107 is free: unused room trimmed 5221 -> 4966 (uses 52%) |
| B04 Civil works supplies | 565 | 4,777 → 622 | Green risk with bureau certificates approved; drawn well below limit; no raise allowed due to over funds; carry limit at drawn. | statement: drawn 565, bureau certificates approved; features: bureau certificates approved; code_risk_band: green | free_funds: raises need 3432 but only -6262 is free: unused room trimmed 4777 -> 622 (uses 12%) |
| B05 School supplies | 5,063 | held 5,063 | Amber risk with low utilization; trimmed unused limit previously; no raise allowed due to over funds; hold limit at drawn. | statement: drawn 5063, utilization 1.0; features: low utilization, trimmed unused limit; code_risk_band: amber | feed_need: suppliers waiting 422.0 / weeks over limit 0.0 / drawn growing 900 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 63180, limit 60357; cut to 5063 |
| B07 Metal works | 4,799 | held 4,799 | Amber risk with falling receipts; harsh step down about 20-25% due to receipt falls; ask for security early to reduce loss risk. | statement: drawn 4799, utilization 1.0; features: ask for security early, receipt falls; code_risk_band: amber | keep_fed: asked 3839 is under what it will need 5688 (drawn 4799 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 371.0 / weeks over limit 0.0 / drawn growing 2 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; group_cap: group Wondimu family would be 17100, limit 15526; cut to 4799 |
| B08 Edible oil | 5,617 | held 5,955 | Green risk with new import contracts; drawn below limit; no raise allowed due to over funds; hold limit to support edible oil season. | statement: drawn 5617, new import contracts present; features: edible oil season, new contracts; code_risk_band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -50 a week / last year's rise over the same weeks 0 / purchase lot 265, rated green: rais; funds: desk exposure would be 62725, limit 60357; cut to 5955 |
| B09 Coffee export | 3,087 | held 4,328 | Amber risk with contract ready; cautious funding advised; no raise allowed due to over funds; hold limit at drawn. | statement: drawn 3087, contract ready; features: cautious funding; code_risk_band: amber | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 29 a week / last year's rise over the same weeks 0 / purchase lot 1807, rated amber: rais; funds: desk exposure would be 63265, limit 60357; cut to 4328 |

### Week 11

Funds 60,357, unallocated -1,852 at the opening. Limits proposed by: models.

- Visit B05 (School supplies): "Shop calm. The owner talks about the new school term."
- Visit B07 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B04 Civil works supplies | 381 | 622 → 420 | Amber risk with bureau certificates approved; no raise allowed due to over funds; carry limit until bureau pays; no security held but ask early. | statement: bureau certificates approved; features: code_risk_band amber, weeks_over_limit 0; notes: carry limit; no raise due to over funds | free_funds: raises need 3066 but only -1852 is free: unused room trimmed 622 -> 420 (uses 61%) |
| B05 School supplies | 4,373 | held 5,063 | Amber risk, low utilization, trimmed unused limit; no raise allowed due to over funds; steady business with no request; hold limit at drawn. | features: code_risk_band amber, util 0.86; notes: trimmed unused limit; hold drawn; no raise | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 400 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; funds: desk exposure would be 63074, limit 60357; cut to 5063 |
| B07 Metal works | 4,799 | held 4,799 | Amber risk, no request, no raise allowed due to over funds; hold limit steady; ask for security early due to risk band and chain links. | features: code_risk_band amber, utilization 1.0; notes: hold limit; ask for security early | feed_need: suppliers waiting 399.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; group_cap: group Wondimu family would be 17130, limit 15526; cut to 4799 |
| B09 Coffee export | 3,109 | held 4,328 | Green risk, contract ready, no raise allowed due to over funds; hold limit steady; cautious funding for coffee season. | features: code_risk_band green, utilization 0.72; notes: contract ready; hold limit due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 27 a week / last year's rise over the same weeks 0 / purchase lot 1807, rated green: rais; funds: desk exposure would be 63087, limit 60357; cut to 4328 |

### Week 12

Funds 60,357, unallocated -1,650 at the opening. Limits proposed by: models.

- Visit B04 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B09 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B04 Civil works supplies | 226 | 420 → 249 | Amber risk with approved bureau certificates; no raise allowed due to desk over funds; hold limit at drawn. | statement: drawn declined from 7716 to 381; visit: Yard full, approved certificates shown; notes: amber risk, bureau certificates approved, carry limit, no raise | free_funds: raises need 2070 but only -1650 is free: unused room trimmed 420 -> 249 (uses 54%) |
| B05 School supplies | 3,296 | 5,063 → 3,626 | Green risk, low utilization, no request; desk over funds; trimmed unused limit previously; hold limit at drawn. | statement: drawn stable around 3296; features: util 0.65, no new spend; notes: amber risk, low utilization, trimmed unused limit, hold drawn | keep_fed: asked 3296 is under what it will need 3626 (drawn 3296 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o |
| B07 Metal works | 4,799 | held 4,799 | Amber risk with declining receipts and credit falls; harsh step down advised with security request; desk over funds prevents raise but harsh step allowed for security. | statement: drawn stable at 4799, credit falls in a row 2; notes: harsh step down 20-25%, ask for security early | keep_fed: asked 4500 is under what it will need 5748 (drawn 4799 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 426.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; group_cap: group Wondimu family would be 17160, limit 15526; cut to 4799 |
| B09 Coffee export | 3,146 | held 4,328 | Green risk, contract ready, no raise allowed due to desk over funds; hold limit at current level. | statement: drawn stable around 3100; visit: Washing station ready, contract in office; notes: green risk, contract ready, hold limit due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 0 / purchase lot 1807, rated green: rais; move_size: asked 5449 is more than 25% from 4328; cut to 5410; funds: desk exposure would be 61481, limit 60357; cut to 4328 |

### Week 13

Funds 60,357, unallocated -42 at the opening. Limits proposed by: models.

- Visit B08 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B02 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B04 Civil works supplies | 99 | 249 → 109 | Amber risk, bureau certificates approved, bureau paying soon; carry limit, no raise due to desk over funds; ask for security early. | statement: bureau certificates approved; features: protect bureau approved certificates, utilization 0.4; notes: carry limit, no raise, ask security early | free_funds: raises need 1148 but only -42 is free: unused room trimmed 249 -> 109 (uses 40%) |
| B05 School supplies | 2,233 | 3,626 → 2,493 | Amber risk, low utilization, trimmed unused limit, steady profit, no request; hold limit at drawn due to desk over funds. | features: utilization 0.62, credits_change 0.35; notes: low utilization, trimmed unused limit, hold drawn; file: no request | free_funds: raises need 1148 but only 98 is free: unused room trimmed 3626 -> 2493 (uses 62%) |
| B07 Metal works | 4,799 | held 4,799 | Drawn equals limit and receipts are flat but one large job stopped; receipts not falling sharply but risk remains; harsh step down with security request advised. | drawn 4799 equals limit 4799; receipts stable around 1050 weekly for 7 weeks; past visits w8 and w11 note one large job stopped at gate | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5760; asked 3600 -> 4799 |
| B09 Coffee export | 3,171 | 4,328 → 5,410 | Green risk, contract ready, stable receipts; hold limit due to desk over funds. | statement: contract ready; features: utilization 0.73, credit_falls_in_a_row 0; notes: hold limit due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 0 / purchase lot 1807, rated green: rais; move_size: asked 5476 is more than 25% from 4328; cut to 5410 |
