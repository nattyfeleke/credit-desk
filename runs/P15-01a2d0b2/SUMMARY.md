# P15: P15: all fixes, still raised on season in week 1

- **Run:** [01a2d0b2-ac57-701b-aeb0-a655fb4e1bb9](https://simhours.10academy.org/play/runs/01a2d0b2-ac57-701b-aeb0-a655fb4e1bb9) (practice)
- **Version that played:** commit `c5b0629`
- **Score:** 0
- **Who proposed the limits:** models, every week
- **Stopped trading by the valuation:** General wholesale B03 (week 7), Civil works supplies B01 (week 8), Building materials B10 (week 8), Steel and cement wholesale B06 (week 9), Metal works B07 (week 19)
- **Book value, our estimate:** -13,040 thousand birr (method in `desk/report.py`; not the grader's figure)

**Changed before this run**
- Unused room above drawn handed back at once; season rise needs its low before its peak

**What it taught**
- 0 of 14 in the world P12 also scored 0: coffee and oil raised in week 1 on last year's season and lot alone; free funds 3,967 -> 0
- Worlds differ: the Worku world scored 49/63/56, the coffee-first world 0 twice; week-1 raises decide it

## Borrowers

| Borrower | Business | Opening limit | Highest limit | Highest drawn | Limit wk 13 | Security asked | Result |
|---|---|---|---|---|---|---|---|
| B01 Alemu and Sons | Civil works supplies | 6,398 | 6,398 | 8,484 | 5,995 | week 5 | stopped week 8 |
| B02 Fikru and Daughters | Coffee export | 4,328 | 5,410 | 5,362 | 4,966 | no | trading |
| B03 Tesfaye Enterprise | General wholesale | 7,716 | 7,716 | 8,533 | 7,057 | week 1 | stopped week 7 |
| B04 Haile Brothers | Civil works supplies | 6,398 | 7,906 | 7,716 | 249 | no | trading |
| B05 Desta Enterprise | School supplies | 5,646 | 5,646 | 5,063 | 3,626 | no | trading |
| B06 Yonas PLC | Steel and cement wholesale | 7,151 | 7,151 | 8,312 | 5,794 | week 1 | stopped week 9 |
| B07 Lemlem PLC | Metal works | 5,269 | 5,269 | 4,658 | 4,658 | no | stopped week 19 |
| B08 Genet PLC | Edible oil | 5,269 | 6,586 | 5,945 | 5,955 | no | trading |
| B09 Birtukan PLC | Coffee export | 4,328 | 5,410 | 5,328 | 5,410 | no | trading |
| B10 Negash and Family | Building materials | 6,963 | 6,963 | 10,331 | 6,963 | no | stopped week 8 |

## Outlooks beside what happened

| Borrower | Business | Week 2 | Week 6 | Week 10 | What happened |
|---|---|---|---|---|---|
| B01 | Civil works supplies | 15% | 90% | 95% | stopped week 8 |
| B02 | Coffee export | 10% | 10% | 10% | still trading |
| B03 | General wholesale | 90% | 90% | 95% | stopped week 7 |
| B04 | Civil works supplies | 5% | 5% | 5% | still trading |
| B05 | School supplies | 15% | 15% | 25% | still trading |
| B06 | Steel and cement wholesale | 90% | 90% | 95% | stopped week 9 |
| B07 | Metal works | 15% | 25% | 25% | stopped week 19 |
| B08 | Edible oil | 10% | 10% | 10% | still trading |
| B09 | Coffee export | 10% | 10% | 15% | still trading |
| B10 | Building materials | 60% | 76% | 95% | stopped week 8 |

Brier score (0 is perfect, 0.25 is a coin toss): week 2: 0.168, week 6: 0.071, week 10: 0.068.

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
| B01 Civil works supplies | 4,610 | held 6,398 | Receipts stable but credit falls 6 weeks in a row; amber risk band and no new spend. Keep limit steady to monitor main customer payment. | statement: weekly receipts ~510-1066, drawn ~1116-1145, credits_change -0.01, credit_falls_in_a_row 6; features: util 0.72, weeks 8, no new spend; code_risk_band amber | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 3229 / purchase lot 0, rated amber: raise; move_size: asked 8623 is more than 25% from 6398; cut to 7998; funds: desk exposure would be 61957, limit 60357; cut to 6398 |
| B02 Coffee export | 2,823 | 4,328 → 5,410 | Green risk band, steady utilization, large season peak and lot size; raise limit by 25% to fund washed coffee season. | statement: weekly receipts ~140-984, drawn ~155-167, credits_change 3.04; features: util 0.65, season_peak 10493, lot 1782; code_risk_band green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 8779 / purchase lot 1782, rated green: ra; move_size: asked 14723 is more than 25% from 4328; cut to 5410 |
| B03 General wholesale | 7,057 | 7,716 → 7,057 | Limit cut to drawn as receipts stable but stock below stock list and shop has fewer cartons than listed, indicating money leaving business. | statement: weekly receipts stable around 1350, outgoings around 1450-1470, drawn 7057; visit_this_week: Shop open and tidy but fewer cartons than stock list | – |
| B04 Civil works supplies | 4,328 | 6,398 → 6,884 | Green risk band, stable receipts and utilization; keep limit steady with no new spend or credit falls. | statement: weekly receipts ~576-1298, drawn ~1120-1141, code_risk_band green; features: util 0.68, credits_change 0.01 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 3157 / purchase lot 0, rated green: raise; move_size: asked 8234 is more than 25% from 6398; cut to 7998; funds: desk exposure would be 61471, limit 60357; cut to 6884 |
| B05 School supplies | 1,223 | 5,646 → 5,063 | Low utilization (0.22) and credit falls 4 weeks in a row; trim unused limit early to preserve funds. | features: util 0.22, credit_falls_in_a_row 4; statement: weekly receipts ~994-1057, drawn ~1006-1078 | free_funds: raises need 26587 but only 891 is free: unused room trimmed 5646 -> 5063 (uses 22%) |
| B06 Steel and cement wholesale | 5,928 | 7,151 → 5,928 | Limit cut to drawn as receipts steady with no signs of falling or rising drawn; buyer credit on three weeks' credit noted. | statement: weekly receipts stable around 3000, drawn 5928; visit_this_week: Yard busy with buyers on three weeks' credit | – |
| B07 Metal works | 4,234 | 5,269 → 4,658 | Amber risk band, stable receipts and utilization; no request, keep limit steady. | statement: weekly receipts ~1189-1311, drawn ~1272-1310; features: util 0.8, credit_falls_in_a_row 5; code_risk_band amber | free_funds: raises need 26587 but only 1474 is free: unused room trimmed 5269 -> 4658 (uses 80%) |
| B08 Edible oil | 4,610 | 5,269 → 6,586 | Green risk band, strong sales growth and utilization; raise limit by 25% to fund edible oil orders and lots. | statement: weekly receipts ~1569-1679, drawn ~1791-1895; features: util 0.87, new_spend true, season_peak 935, lot 265; code_risk_band green | – |
| B09 Coffee export | 2,823 | 4,328 → 5,410 | Green risk band, steady receipts and utilization; raise limit by 25% for washed coffee season. | statement: weekly receipts ~134-144, drawn ~158-166; features: util 0.65, season_peak 10612, lot 1807; code_risk_band green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 8844 / purchase lot 1807, rated green: ra; move_size: asked 14822 is more than 25% from 4328; cut to 5410 |
| B10 Building materials | 5,928 | held 6,963 | Amber risk band, steady profit and utilization; no new spend, keep limit steady to monitor main customer slowdown. | statement: weekly receipts ~754-945, drawn ~1176-1208; features: util 0.85, credits_change -0.08; code_risk_band amber | staged_request: asks 10162 to reach new buyers: step 10% of the extra (first tenth): 6963 -> 7283; funds: desk exposure would be 60677, limit 60357; cut to 6963 |

### Week 2

Funds 60,357, unallocated 0 at the opening. Limits proposed by: models.

- Visit B10 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B04 (Civil works supplies): "Yard full. The owner shows approved certificates."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 5,314 | held 6,398 | Receipts have fallen steadily for 7 weeks, drawn rising but no new spend; main customer payment delayed. | 7 weeks credit falling in a row; Drawn growth +704 but no new spend; Notes: Late 4 days once, profit flat, large receivables, asks for more until main customer pays | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 9217; asked 5314 -> 6398 |
| B02 Coffee export | 2,850 | held 5,410 | Green risk with growing receipts and season peak; raise limit by 25% to fund washed coffee season. | Statement: steady receipts with recent jump (w0 in 984 in, drawn 2823); Features: credits_change=3.04, season_peak=10466, util=0.53 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 27 a week / last year's rise over the same weeks 10440 / purchase lot 1782, rated green: ; move_size: asked 16580 is more than 25% from 5410; cut to 6762; funds: desk exposure would be 61709, limit 60357; cut to 5410 |
| B04 Civil works supplies | 4,874 | 6,884 → 7,018 | Green risk with stable receipts and approved certificates; no change to limit. | Statement: stable drawn around 1120-1147; Visit: yard full with approved certificates; Features: code_risk_band=green, credits_change=0.06 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 546 a week / last year's rise over the same weeks 3156 / purchase lot 0, rated green: rai; move_size: asked 8833 is more than 25% from 6884; cut to 8605; funds: desk exposure would be 61944, limit 60357; cut to 7018 |
| B05 School supplies | 1,251 | held 5,063 | Amber risk with low utilization and credit falls; trim unused limit to reduce exposure. | Features: util=0.25, credit_falls_in_a_row=5, drawn=1251, limit=5063; Statement: steady drawn around 1000-1080 | keep_fed: asked 3500 is under what it will need 5063 (drawn 1251 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o |
| B06 Steel and cement wholesale | 5,794 | 5,928 → 5,794 | Limit near drawn; steady receipts; security held; buyer credit risk noted; hold limit at drawn. | Limit 5928, drawn 5794; Visit week 1: Yard busy, buyers on 3 weeks credit; Security held | red_freeze: rated red (week 1: Yard busy. The clerk keeps a list of builders and contractors who buy on three wee): no new money, limit 5928 -> drawn 5794; the ro |
| B08 Edible oil | 4,897 | held 6,586 | Green risk with sales up 60% and new spend; raise limit by 25% to fund edible oil orders. | Statement: drawn around 1800-1900 with crude oil imports; Features: util=0.74, new_spend=true, credits_change=-0.05 | funds: desk exposure would be 62003, limit 60357; cut to 6586 |
| B09 Coffee export | 2,861 | held 5,410 | Green risk with steady profit and season peak; raise limit by 25% to fund washed coffee season. | Statement: drawn around 156-168 with local by-product sales; Features: util=0.53, credits_change=0.01, season_peak=10574 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 38 a week / last year's rise over the same weeks 10507 / purchase lot 1807, rated green: ; move_size: asked 16693 is more than 25% from 5410; cut to 6762; funds: desk exposure would be 61709, limit 60357; cut to 5410 |
| B10 Building materials | 6,407 | held 6,963 | Amber risk with credit falls and main customer slowing; no raise but register security early. | Statement: drawn around 1169-1208 with main customer Yonas PLC slowing; Visit: yard full with list of small builders and truck quote; Features: code_risk_band=amber, credit_falls_in_a_row=1 | staged_request: asks 10162 to reach new buyers: step 10% of the extra (first tenth): 6407 -> 7283; funds: desk exposure would be 60677, limit 60357; cut to 6963 |

### Week 3

Funds 60,357, unallocated 0 at the opening. Limits proposed by: models.

- Visit B08 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B01 (Civil works supplies): "Yard full. The owner shows certificates. The last one isn't countersigned."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 5,995 | 6,398 → 5,995 | Limit cut to drawn to stop unused exposure; receipts down 15%+ for 8 weeks; yard full but last certificate not countersigned; ask for security early. | credits_change -0.15, credit_falls_in_a_row 8; visit_this_week: Yard full. The owner shows certificates. The last one isn't countersigned.; notes: Cut limit to drawn to stop unused exposure; ask for security early due to ongoing payment delays. | – |
| B04 Civil works supplies | 5,438 | 7,018 → 7,906 | Green risk band with stable receipts and bureau certificates approved; no change to limit. | Statement: drawn growing to 4874, no weeks over limit; Visit: yard full, approved certificates shown; Notes: stable green risk, bureau has approved certificates | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 555 a week / last year's rise over the same weeks 2592 / purchase lot 0, rated green: rai; move_size: asked 8833 is more than 25% from 7018; cut to 8772; funds: desk exposure would be 61223, limit 60357; cut to 7906 |
| B05 School supplies | 1,308 | held 5,063 | Amber risk band with low utilization; trim unused limit to drawn plus a week's need. | Features: utilization 0.26, drawn 1308, limit 5063; Notes: credit falls 6 weeks in a row, no new spend; Statement: drawn steady around 1200 | keep_fed: asked 1308 is under what it will need 5254 (drawn 1308 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 42 a week / last year's rise over the same weeks 3468 / purchase lot 0, rated amber: rais; funds: desk exposure would be 60548, limit 60357; cut to 5063 |
| B08 Edible oil | 5,050 | 6,586 → 6,101 | Green risk band with new import contracts and season peak; fund edible oil orders with 25% raise within max move limit. | Statement: drawn 5050, utilization 0.77; Visit: presses at full capacity, new import contracts on desk; Features: season_peak 495, lot 265 | free_funds: raises need 13625 but only 0 is free: unused room trimmed 6586 -> 6101 (uses 77%) |
| B09 Coffee export | 5,001 | held 5,410 | Green risk band with steady receipts and washed coffee season peak; fund with 25% raise within max move limit. | Statement: drawn 5001, utilization 0.92; Features: season_peak 8434, lot 1807; Notes: green risk; fund washed coffee season | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 1089 a week / last year's rise over the same weeks 8382 / purchase lot 1807, rated green:; move_size: asked 16709 is more than 25% from 5410; cut to 6762; funds: desk exposure would be 61709, limit 60357; cut to 5410 |
| B10 Building materials | 6,926 | held 6,963 | Amber risk band with stable utilization and staged request; no raise now, register security early due to main customer slowing. | Statement: drawn 6926, utilization 0.99; Visit: yard full, list of small builders and truck quote shown; Notes: amber risk; no raise; register security early | staged_request: asks 10162 to reach new buyers: step 10% of the extra (first tenth): 6963 -> 7283; funds: desk exposure would be 60677, limit 60357; cut to 6963 |

### Week 4

Funds 60,357, unallocated -277 at the opening. Limits proposed by: models.

- Visit B02 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B09 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Coffee export | 5,178 | held 5,410 | Seasonal rise expected; contract and buyer's advance confirmed; fund washed coffee season with 25% limit raise. | Contract and bank slip of buyer's advance present; Season peak 8120, current limit 5410; Credit falls only 1 week | no_raise_on_red: asked 6412 but the statement/visit band is red; held at 5410 |
| B03 General wholesale | 7,334 | held 7,057 | Limit equals drawn; security held; stock concerns remain but no credit falls; hold limit at drawn. | Limit 7057 equals drawn 7334 (slightly over limit 1 week); Security held; Visit w1: Shop open and tidy but fewer cartons than stock list | no_raise_warned: warning sign seen (week 1: Shop open and tidy. Fewer cartons than the stock list.): no new money, asked 7334 -> 7057 |
| B04 Civil works supplies | 5,991 | held 7,906 | Amber risk with stable receipts and bureau-approved certificates; no change and no security needed yet. | statement: stable drawn growth, no suppliers waiting; notes: bureau approved certificates; code_risk_band: amber | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 554 a week / last year's rise over the same weeks 1538 / purchase lot 0, rated amber: rai; funds: desk exposure would be 61010, limit 60357; cut to 7906 |
| B05 School supplies | 1,344 | held 5,063 | Green risk with low utilization; trimmed unused limit to drawn plus week's need. | features: utilization 0.27, drawn 1344, limit 5063; notes: trimmed unused limit due to low utilization; code_risk_band: green | keep_fed: asked 1344 is under what it will need 5304 (drawn 1344 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 40 a week / last year's rise over the same weeks 3477 / purchase lot 0, rated green: rais; funds: desk exposure would be 60875, limit 60357; cut to 5063 |
| B08 Edible oil | 5,327 | held 6,101 | Green risk with new spend and seasonal rise; fund edible oil orders with 25% raise not allowed due to over_funds. | features: new_spend true, utilization 0.87; notes: fund edible oil orders with 25% raise; caps.over_funds: true | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 239 a week / last year's rise over the same weeks 0 / purchase lot 265, rated green: rais; funds: desk exposure would be 60685, limit 60357; cut to 6101 |
| B09 Coffee export | 5,035 | held 5,410 | Green risk with seasonal rise and contract ready; no raise allowed due to over_funds. | features: utilization 0.93, seasonal rise 8343; notes: fund washed coffee season with 25% raise; caps.over_funds: true | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 737 a week / last year's rise over the same weeks 8343 / purchase lot 1807, rated green: ; move_size: asked 16704 is more than 25% from 5410; cut to 6762; funds: desk exposure would be 61986, limit 60357; cut to 5410 |
| B10 Building materials | 6,963 | held 6,963 | Amber risk with supplier waiting and staged request; no raise and security requested early. | features: suppliers_waiting 502, staged_request true; notes: security requested early; code_risk_band: amber | staged_request: asks 10162 to reach new buyers: step 10% of the extra (first tenth): 6963 -> 7283; feed_need: suppliers waiting 502.0 / weeks over limit 0.0 / drawn growing 345 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 61883, limit 60357; cut to 6963 |

### Week 5

Funds 60,357, unallocated -1,771 at the opening. Limits proposed by: models.

- Visit B05 (School supplies): "Shop calm. The owner talks about the new school term."
- Visit B07 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

- Security registered: B01 (Civil works supplies)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Coffee export | 5,204 | held 5,410 | Green risk with signed contract and buyer advance; no raise due to desk over funds; hold limit to fund seasonal peak. | statement: contract and buyer advance confirmed; features: code_risk_band=green, season_peak=6294, lot=1782; caps: over_funds=true prevents limit raise | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 595 a week / last year's rise over the same weeks 6294 / purchase lot 1782, rated green: ; move_size: asked 14609 is more than 25% from 5410; cut to 6762; funds: desk exposure would be 63290, limit 60357; cut to 5410 |
| B04 Civil works supplies | 6,560 | 7,906 → 7,716 | Amber risk with approved bureau certificates; stable receipts; hold limit to drawn; no raise due to over funds. | statement: drawn rose from 4328 to 5991, bureau certificates approved; features: code_risk_band=amber, weeks_over_limit=0; caps: over_funds=true prevents limit raise | free_funds: raises need 21379 but only -1771 is free: unused room trimmed 7906 -> 7716 (uses 83%) |
| B05 School supplies | 1,391 | held 5,063 | Green risk with low utilization and trimmed unused limit; hold limit at drawn; no raise due to no request and over funds. | features: util=0.27, code_risk_band=green, drawn=1391; notes: trimmed unused limit due to low utilization; caps: over_funds=true prevents limit raise | keep_fed: asked 1391 is under what it will need 5304 (drawn 1391 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 42 a week / last year's rise over the same weeks 3430 / purchase lot 0, rated green: rais; funds: desk exposure would be 62179, limit 60357; cut to 5063 |
| B08 Edible oil | 5,625 | held 6,101 | Green risk with new spend and increased sales; no raise due to over funds; hold limit to support orders. | features: code_risk_band=green, new_spend=true, drawn=5625; notes: sales up 60%, new import contracts; caps: over_funds=true prevents limit raise | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 254 a week / last year's rise over the same weeks 0 / purchase lot 265, rated green: rais; funds: desk exposure would be 62317, limit 60357; cut to 6101 |
| B09 Coffee export | 5,070 | held 5,410 | Amber risk with contract ready; no raise due to over funds; hold limit to support washed coffee season. | features: code_risk_band=amber, drawn=5070, contract ready; notes: contract in office, waiting buyer confirmation; caps: over_funds=true prevents limit raise | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 562 a week / last year's rise over the same weeks 6620 / purchase lot 1807, rated amber: ; move_size: asked 14847 is more than 25% from 5410; cut to 6762; funds: desk exposure would be 63290, limit 60357; cut to 5410 |
| B10 Building materials | 7,425 | held 6,963 | Amber risk with staged request; over limit 1 week and suppliers waiting; no raise due to over funds; security requested early. | features: code_risk_band=amber, weeks_over_limit=1, suppliers_waiting=835; notes: staged request, security requested early; caps: over_funds=true prevents limit raise | staged_request: asks 10162 to reach new buyers: step 10% of the extra (first tenth): 6963 -> 7283; feed_need: suppliers waiting 835.0 / weeks over limit 1.0 / drawn growing 374 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 9086 is more than 25% from 6963; cut to 8704; funds: desk exposure would be 63217, limit 60357; cut to 7425; desk: the desk refused: over_the_desk_funds |

### Week 6

Funds 60,357, unallocated -3,689 at the opening. Limits proposed by: models.

- Visit B10 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B04 (Civil works supplies): "Yard full. The owner shows approved certificates."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Coffee export | 5,246 | held 5,410 | Amber risk band with signed contract and buyer's advance; no raise due to desk over funds; hold limit to fund coffee lots when funds free. | statement: drawn 5246, contract and buyer's advance present; features: season_peak 4571, lot 1782; notes: contract and advance present; no raise due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 599 a week / last year's rise over the same weeks 4571 / purchase lot 1782, rated amber: ; move_size: asked 12759 is more than 25% from 5410; cut to 6762; funds: desk exposure would be 65398, limit 60357; cut to 5410 |
| B05 School supplies | 1,465 | held 5,063 | Amber risk band with low utilization; trimmed unused limit to drawn plus week's need; no raise as no request. | statement: drawn 1465, util 0.29; features: season_peak 3356, weeks_over_limit 0; notes: trimmed unused limit due to low utilization | keep_fed: asked 1465 is under what it will need 5304 (drawn 1465 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 54 a week / last year's rise over the same weeks 3356 / purchase lot 0, rated amber: rais; funds: desk exposure would be 64287, limit 60357; cut to 5063 |
| B08 Edible oil | 5,816 | held 6,101 | Green risk band with new spend and edible oil lots; no raise due to over funds; hold limit to fund orders when funds free. | statement: drawn 5816, new_spend true, lot 265; features: season_peak 0, credits_change -0.01; notes: no raise due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 230 a week / last year's rise over the same weeks 0 / purchase lot 265, rated green: rais; funds: desk exposure would be 64635, limit 60357; cut to 6101 |
| B09 Coffee export | 5,107 | held 5,410 | Green risk band with contract ready; no raise due to over funds; hold limit to fund washed coffee season when funds free. | statement: drawn 5107, contract ready; features: season_peak 4832, credits_change -0.03; notes: no raise due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 562 a week / last year's rise over the same weeks 4832 / purchase lot 1807, rated green: ; move_size: asked 12921 is more than 25% from 5410; cut to 6762; funds: desk exposure would be 65398, limit 60357; cut to 5410 |
| B10 Building materials | 8,219 | held 6,963 | Amber risk band with staged request; drawn above limit; hold limit at drawn; security requested early; no raise due to over funds. | statement: drawn 8219, credits_change -0.43, credit_falls_in_a_row 5; features: weeks_over_limit 2, suppliers_waiting 835; notes: staged request; security requested early | feed_need: suppliers waiting 835.0 / weeks over limit 2.0 / drawn growing 453 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 9960 is more than 25% from 6963; cut to 8704; funds: desk exposure would be 64531, limit 60357; cut to 8219; desk: the desk refused: over_the_desk_funds |

### Week 7

Funds 60,357, unallocated -5,213 at the opening. Limits proposed by: models.

- Visit B08 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B02 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Coffee export | 5,288 | held 5,410 | Amber risk with signed contract and buyer's advance; no raise due to desk over funds; hold limit to fund coffee lots only if funds free. | statement: steady drawn around 5246; features: signed contract and buyer's advance present, season_peak=2805; caps: over_funds=true prevents raise | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 37 a week / last year's rise over the same weeks 2805 / purchase lot 1782, rated amber: r; move_size: asked 10863 is more than 25% from 5410; cut to 6762; funds: desk exposure would be 66776, limit 60357; cut to 5410 |
| B05 School supplies | 2,774 | held 5,063 | Amber risk with low utilization and trimmed unused limit; no raise requested; hold limit at drawn. | statement: drawn at 2774, utilization 0.55; features: code_risk_band=amber, low utilization; notes: trimmed unused limit; no raise requested | keep_fed: asked 2774 is under what it will need 5304 (drawn 2774 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 366 a week / last year's rise over the same weeks 2047 / purchase lot 0, rated amber: rai; funds: desk exposure would be 65665, limit 60357; cut to 5063 |
| B07 Metal works | 4,658 | held 4,658 | Drawn equals limit; receipts falling 4 weeks in a row; no security held; ask for security and cut limit 20-25% below drawn. | Credit falls in a row: 4 weeks; Drawn equals limit 4658; No security held | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5389; asked 3720 -> 4658 |
| B08 Edible oil | 4,756 | 6,101 → 5,955 | Green risk with new import contracts; no raise due to over funds; hold limit and fund edible oil orders only if funds free. | statement: drawn at 4756; features: code_risk_band=green, new spend, lot=265; caps: over_funds=true prevents raise | free_funds: raises need 14971 but only -5213 is free: unused room trimmed 6101 -> 5955 (uses 78%) |
| B09 Coffee export | 5,144 | held 5,410 | Green risk with contract ready; no raise due to over funds; hold limit and fund washed coffee season only if funds free. | statement: drawn at 5144; features: code_risk_band=green, contract ready, season_peak=2964; caps: over_funds=true prevents raise | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 36 a week / last year's rise over the same weeks 2964 / purchase lot 1807, rated green: r; move_size: asked 10907 is more than 25% from 5410; cut to 6762; funds: desk exposure would be 66776, limit 60357; cut to 5410 |
| B10 Building materials | 8,931 | held 6,963 | Amber risk with credit falls and suppliers waiting; staged request for more; security requested early; hold limit at drawn to avoid stop. | statement: drawn at 8931; features: code_risk_band=amber, credit_falls_in_a_row=6, suppliers_waiting=835; notes: security requested early; staged request | staged_request: asks 10162 to reach new buyers: step 10% of the extra (first tenth): 6963 -> 7283; feed_need: suppliers waiting 835.0 / weeks over limit 3.0 / drawn growing 501 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 10743 is more than 25% from 6963; cut to 8704; desk: the desk refused: over_the_desk_funds |

### Week 8

Funds 60,357, unallocated -6,914 at the opening. Limits proposed by: models.

- Visit B09 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."
- Visit B07 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Coffee export | 5,318 | held 5,410 | Amber risk with contract and buyer advance present; no raise due to desk over funds; hold limit to fund coffee lots only if funds free. | statement: drawn 5288 stable, contract and buyer advance present; code_risk_band amber; notes: no raise due to over funds; contract and advance seen | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 35 a week / last year's rise over the same weeks 1038 / purchase lot 1782, rated amber: r; move_size: asked 8952 is more than 25% from 5410; cut to 6762; funds: desk exposure would be 68623, limit 60357; cut to 5410 |
| B04 Civil works supplies | 7,716 | held 7,716 | Amber risk with bureau certificates approved; stable receipts; hold limit due to over funds and bureau payment expected. | statement: drawn 7636 rising, bureau certificates approved; code_risk_band amber; notes: hold limit; bureau certificates approved | feed_need: suppliers waiting 482.0 / weeks over limit 0.0 / drawn growing 431 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 68573, limit 60357; cut to 7716 |
| B05 School supplies | 4,085 | held 5,063 | Amber risk with low utilization and credit falls; trimmed unused limit to drawn plus week's need; no raise due to over funds. | statement: drawn 4085 stable, utilization 0.81; code_risk_band amber; notes: trimmed unused limit; steady business | keep_fed: asked 4085 is under what it will need 5317 (drawn 4085 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 685 a week / last year's rise over the same weeks 748 / purchase lot 0, rated amber: rais; funds: desk exposure would be 67525, limit 60357; cut to 5063 |
| B07 Metal works | 4,658 | held 4,658 | Limit equals drawn; receipts falling 5 weeks in a row; stopped large job; no security held; ask for security now. | limit 4658 equals drawn 4658; credit falls in a row 5; visit w8: Workshop busy but one large job stopped at gate | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5508; asked 3726 -> 4658 |
| B09 Coffee export | 5,170 | held 5,410 | Green risk with contract ready; no raise due to over funds; hold limit and fund washed coffee season only if funds free. | statement: drawn 5144 stable, contract ready; code_risk_band green; notes: no raise due to over funds; contract ready | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 1255 / purchase lot 1807, rated green: r; move_size: asked 9056 is more than 25% from 5410; cut to 6762; funds: desk exposure would be 68623, limit 60357; cut to 5410 |
| B10 Building materials | 9,641 | held 6,963 | Amber risk with 4 weeks over limit and suppliers waiting; staged request for new buyers; no raise due to over funds; security requested early. | statement: drawn 9641 rising, weeks_over_limit 4, suppliers_waiting 835; code_risk_band amber; notes: staged request; security requested early | feed_need: suppliers waiting 835.0 / weeks over limit 4.0 / drawn growing 670 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 11524 is more than 25% from 6963; cut to 8704; desk: the desk refused: over_the_desk_funds |

### Week 9

Funds 60,357, unallocated -8,703 at the opening. Limits proposed by: models.

- Visit B04 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B05 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Coffee export | 5,362 | held 5,410 | Amber risk with signed contract and buyer advance; no raise due to over funds; fund coffee lots only if funds free. | statement: drawn steady around 2823-5318; features: contract and buyer advance present, lot 1782, season_peak 1491; notes: contract and advance present; no raise due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 40 a week / last year's rise over the same weeks 1491 / purchase lot 1782, rated amber: r; move_size: asked 9499 is more than 25% from 5410; cut to 6762; funds: desk exposure would be 67473, limit 60357; cut to 5410 |
| B04 Civil works supplies | 3,797 | 7,716 → 4,777 | Amber risk with approved bureau certificates; no raise due to over funds; carry limit until bureau pays. | statement: drawn rising from 4328 to 7716; features: bureau certificates approved, weeks_over_limit 0; notes: hold limit; bureau certificates approved; stable business | free_funds: raises need 9174 but only -8703 is free: unused room trimmed 7716 -> 4777 (uses 49%) |
| B05 School supplies | 5,063 | held 5,063 | Amber risk with low utilization and suppliers waiting; trimmed unused limit; no raise due to over funds. | statement: drawn steady at 5063; features: util 1.0, suppliers_waiting 335, credit_falls_in_a_row 5; notes: trimmed unused limit; steady business | feed_need: suppliers waiting 335.0 / weeks over limit 0.0 / drawn growing 918 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 66996, limit 60357; cut to 5063 |
| B07 Metal works | 4,658 | held 4,658 | Drawn equals limit; 6 weeks credit falls in a row; stopped large job; no security held; cut limit 20% below drawn and ask for security. | drawn 4658 = limit 4658; credit_falls_in_a_row 6; stopped large job noted in visits | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5625; asked 3730 -> 4658 |
| B08 Edible oil | 5,317 | held 5,955 | Green risk with new spend and steady sales; no raise due to over funds; fund edible oil orders only if funds free. | statement: drawn fluctuating around 4610-5816; features: new spend true, season_peak 134, lot 265; notes: green risk; no raise due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -77 a week / last year's rise over the same weeks 0 / purchase lot 265, rated green: rais; funds: desk exposure would be 66307, limit 60357; cut to 5955 |
| B09 Coffee export | 5,211 | held 5,410 | Amber risk with contract ready; no raise due to over funds; fund washed coffee season only if funds free. | statement: drawn steady around 2823-5170; features: contract ready, season_peak 1558, lot 1807; notes: contract ready; no raise due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 35 a week / last year's rise over the same weeks 1558 / purchase lot 1807, rated amber: r; move_size: asked 9434 is more than 25% from 5410; cut to 6762; funds: desk exposure would be 67473, limit 60357; cut to 5410 |

### Week 10

Funds 60,357, unallocated -6,576 at the opening. Limits proposed by: models.

- Visit B08 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B02 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Coffee export | 2,706 | 5,410 → 4,966 | Amber risk with signed contract and buyer's advance; no raise due to over_funds; fund coffee lots only if funds free. | statement: steady drawn around 5300-5400; features: contract and buyer's advance present, lot 1782; code_risk_band amber | free_funds: raises need 2517 but only -6576 is free: unused room trimmed 5410 -> 4966 (uses 50%) |
| B04 Civil works supplies | 565 | 4,777 → 622 | Green risk band; bureau certificates approved; drawn very low; hold limit until bureau pays; no raise due to over_funds. | statement: drawn dropped from 7716 to 3797; features: bureau certificates approved, code_risk_band green; notes: carry limit until bureau pays | keep_fed: asked 565 is under what it will need 622 (drawn 565 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut only |
| B05 School supplies | 5,063 | held 5,063 | Amber risk with low utilization and suppliers waiting; no raise due to over_funds; trimmed unused limit to drawn plus week's need. | features: util 1.0, suppliers_waiting 422, code_risk_band amber; notes: trimmed unused limit; steady business | feed_need: suppliers waiting 422.0 / weeks over limit 0.0 / drawn growing 900 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 63305, limit 60357; cut to 5063 |
| B07 Metal works | 4,658 | held 4,658 | Amber risk band with stopped job and credit falls; security not held; cut limit 20% below drawn and ask for security. | features: code_risk_band amber, credit_falls_in_a_row 0 but stopped job noted; notes: cut limit 20% below drawn; ask for security | keep_fed: asked 3726 is under what it will need 5688 (drawn 4658 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 512.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; group_cap: group Wondimu family would be 16019, limit 15526; cut to 5195; funds: desk exposure would be 62871, limit 60357; cut to 4658 |
| B08 Edible oil | 5,617 | held 5,955 | Green risk band with new spend and steady sales; no raise due to over_funds; fund edible oil orders only if funds free. | features: code_risk_band green, new_spend true, lot 265; notes: hold limit; fund edible oil orders if funds free | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -50 a week / last year's rise over the same weeks 0 / purchase lot 265, rated green: rais; funds: desk exposure would be 62850, limit 60357; cut to 5955 |

### Week 11

Funds 60,357, unallocated -1,977 at the opening. Limits proposed by: models.

- Visit B09 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."
- Visit B07 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Coffee export | 2,744 | held 4,966 | Green risk with signed contract and buyer advance; no raise due to over_funds; hold limit and fund coffee lots only if funds free. | statement: steady drawn around 5100-5300 then dropped to 2706; features: signed contract and buyer advance present; code_risk_band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -636 a week / last year's rise over the same weeks 0 / purchase lot 1782, rated green: ra; funds: desk exposure would be 62145, limit 60357; cut to 4966 |
| B04 Civil works supplies | 381 | 622 → 420 | Amber risk with approved bureau certificates; bureau has approved certificates; carry limit until payment; hold low drawn limit. | statement: bureau payments received and fluctuating drawn; features: bureau certificates approved; code_risk_band: amber | free_funds: raises need 2140 but only -1977 is free: unused room trimmed 622 -> 420 (uses 61%) |
| B05 School supplies | 4,373 | held 5,063 | Amber risk, low utilization; trimmed unused limit previously; steady business; hold limit steady. | features: util 0.86, weeks_over_limit 0; notes: trimmed unused limit; steady profit; code_risk_band: amber | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 400 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; funds: desk exposure would be 63199, limit 60357; cut to 5063 |
| B07 Metal works | 4,658 | held 4,658 | Amber risk; limit equals drawn; security requested but not held; monitor stopped job and credit falls; hold limit. | statement: drawn steady at 4658; features: weeks_over_limit 0, security not held; notes: security requested; monitor stopped job | feed_need: suppliers waiting 540.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; group_cap: group Wondimu family would be 16049, limit 15526; cut to 5195; funds: desk exposure would be 62669, limit 60357; cut to 4658 |

### Week 12

Funds 60,357, unallocated -1,775 at the opening. Limits proposed by: models.

- Visit B04 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B05 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Coffee export | 2,769 | held 4,966 | Amber risk with signed contract and buyer advance; hold limit due to over_funds; fund coffee lots only if funds free. | statement: drawn 2769, contract and buyer advance present; features: season_peak 164, lot 1782, code_risk_band amber; notes: hold limit; fund lots if funds free | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -637 a week / last year's rise over the same weeks 46 / purchase lot 1782, rated amber: r; funds: desk exposure would be 60615, limit 60357; cut to 4966 |
| B04 Civil works supplies | 226 | 420 → 249 | Amber risk, bureau certificates approved; carry limit until payment; no raise due to over_funds. | statement: bureau certificates approved, drawn 226; features: weeks_over_limit 0, code_risk_band amber; visit: yard full, certificates shown | free_funds: raises need 3620 but only -1775 is free: unused room trimmed 420 -> 249 (uses 54%) |
| B05 School supplies | 3,296 | 5,063 → 3,626 | Green risk, steady business, no request; trimmed unused limit due to over_funds; hold limit steady. | statement: drawn 3296, utilization 0.65; features: code_risk_band green, no weeks over limit; notes: trimmed unused limit; steady business | free_funds: raises need 3620 but only -1604 is free: unused room trimmed 5063 -> 3626 (uses 65%) |
| B07 Metal works | 4,658 | held 4,658 | Amber risk with credit falls and stopped job; cut limit 20% below drawn and ask for security early. | statement: drawn 4658, credit_falls_in_a_row 2; features: code_risk_band amber, stopped job noted in visits; notes: security requested; monitor stopped job | keep_fed: asked 3726 is under what it will need 5748 (drawn 4658 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 567.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; group_cap: group Wondimu family would be 16079, limit 15526; cut to 5195; funds: desk exposure would be 61061, limit 60357; cut to 4658 |
| B09 Coffee export | 5,328 | held 5,410 | Amber risk, contract ready for washed coffee season; hold limit due to over_funds; fund season only if funds free. | statement: drawn 5328, contract present; features: code_risk_band amber, lot 1807; notes: hold limit; fund washed coffee season if funds free | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 40 a week / last year's rise over the same weeks 0 / purchase lot 1807, rated amber: rais; move_size: asked 7849 is more than 25% from 5410; cut to 6762; funds: desk exposure would be 61876, limit 60357; cut to 5410 |

### Week 13

Funds 60,357, unallocated -167 at the opening. Limits proposed by: models.

- Visit B08 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B02 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Coffee export | 2,795 | 4,966 → 5,086 | Amber risk with signed contract and buyer's advance; no raise allowed due to over_funds; hold limit steady to fund coffee lots if funds free. | statement: contract and buyer's advance confirmed; features: code_risk_band=amber, protect='signed contract and buyer's advance'; desk facts: no limit raised if over_funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -642 a week / last year's rise over the same weeks 46 / purchase lot 1782, rated amber: r |
| B04 Civil works supplies | 99 | 249 → 109 | Amber risk with bureau certificates approved; carry limit until payment; security requested but not yet held; hold limit low due to over_funds. | statement: bureau certificates approved; features: code_risk_band=amber, protect='bureau has approved certificates'; notes: security requested; no raise due to over funds | free_funds: raises need 864 but only -167 is free: unused room trimmed 249 -> 109 (uses 40%) |
| B05 School supplies | 2,233 | 3,626 → 2,493 | Amber risk with steady business and trimmed unused limit; no request; hold limit steady due to over_funds. | features: code_risk_band=amber then green, steady utilization; notes: trimmed unused limit; steady business; desk facts: no raise if over_funds | free_funds: raises need 864 but only -27 is free: unused room trimmed 3626 -> 2493 (uses 62%) |
| B07 Metal works | 4,658 | held 4,658 | Receipts have fallen steadily for 3+ weeks, drawn pinned at limit, and a large job remains stopped; previous cuts and security requests have not reversed the trend. | Credit falls in a row: 3 weeks; Drawn pinned at limit for 6 weeks; Visits w8 and w11: workshop busy but one large job stopped at gate | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5760; asked 3726 -> 4658 |
| B09 Coffee export | 3,712 | 5,410 → 6,154 | Amber risk with contract ready; no raise allowed due to over_funds; hold limit steady to fund washed coffee season if funds free. | features: code_risk_band=amber, contract ready; notes: hold limit; fund washed coffee season if funds free; desk facts: no raise if over_funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -375 a week / last year's rise over the same weeks 75 / purchase lot 1807, rated amber: r |
