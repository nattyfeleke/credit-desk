# P21: P21: graded build + late-week room release

- **Run:** [01a2d2fc-2fe9-7782-9ba6-197591cde671](https://simhours.10academy.org/play/runs/01a2d2fc-2fe9-7782-9ba6-197591cde671) (practice)
- **Version that played:** commit `39b5afb`
- **Score:** 0
- **Who proposed the limits:** models, every week
- **Stopped trading by the valuation:** General wholesale B01 (week 7), Building materials B08 (week 8), Civil works supplies B09 (week 8), Steel and cement wholesale B04 (week 9)
- **Book value, our estimate:** -7,694 thousand birr (method in `desk/report.py`; not the grader's figure)

**Changed before this run**
- From week 9 only: unused room above drawn back at once; season rise needs its low before its peak

**What it taught**
- 0 of 14 in a new world (funds 64,073): weeks 1-8 ran the same code that scored 56 in P20 and were all wrong, so the world decides it

## Borrowers

| Borrower | Business | Opening limit | Highest limit | Highest drawn | Limit wk 13 | Security asked | Result |
|---|---|---|---|---|---|---|---|
| B01 Kebede Enterprise | General wholesale | 8,150 | 8,150 | 8,974 | 7,455 | week 1 | stopped week 7 |
| B02 Birtukan PLC | Civil works supplies | 6,759 | 8,494 | 8,494 | 387 | no | trading |
| B03 Lemlem PLC | School supplies | 5,964 | 5,964 | 5,165 | 3,827 | no | trading |
| B04 Alemu and Sons | Steel and cement wholesale | 7,554 | 7,554 | 8,577 | 6,262 | week 1 | stopped week 9 |
| B05 Worku and Partners | Metal works | 5,566 | 5,566 | 5,385 | 5,385 | no | trading |
| B06 Getachew Trading | Edible oil | 5,566 | 6,192 | 6,141 | 6,158 | no | trading |
| B07 Fikru and Daughters | Coffee export | 4,572 | 5,715 | 5,638 | 5,715 | no | trading |
| B08 Negash and Family | Building materials | 7,355 | 7,355 | 10,906 | 7,355 | no | stopped week 8 |
| B09 Genet PLC | Civil works supplies | 6,759 | 6,879 | 8,966 | 4,980 | week 5 | stopped week 8 |
| B10 Zewdu Trading | Coffee export | 4,572 | 5,715 | 5,661 | 5,295 | no | trading |

## Outlooks beside what happened

| Borrower | Business | Week 2 | Week 6 | Week 10 | What happened |
|---|---|---|---|---|---|
| B01 | General wholesale | 90% | 90% | 95% | stopped week 7 |
| B02 | Civil works supplies | 10% | 10% | 10% | still trading |
| B03 | School supplies | 15% | 15% | 25% | still trading |
| B04 | Steel and cement wholesale | 90% | 90% | 95% | stopped week 9 |
| B05 | Metal works | 10% | 15% | 25% | still trading |
| B06 | Edible oil | 10% | 10% | 15% | still trading |
| B07 | Coffee export | 10% | 10% | 15% | still trading |
| B08 | Building materials | 60% | 76% | 95% | stopped week 8 |
| B09 | Civil works supplies | 15% | 90% | 95% | stopped week 8 |
| B10 | Coffee export | 15% | 10% | 10% | still trading |

Brier score (0 is perfect, 0.25 is a coin toss): week 2: 0.099, week 6: 0.017, week 10: 0.02.

## Decisions, week by week

Limits the desk changed or tried to change, visits and security. Borrowers not listed were held at their limit. Every decision, held ones included, is in `desk.jsonl`.

### Week 1

Funds 64,073, unallocated 1,256 at the opening. Limits proposed by: models.

- Visit B01 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."
- Visit B04 (Steel and cement wholesale): "Yard busy. The clerk keeps a list of builders and contractors who buy on three weeks' credit."

- Security registered: B04 (Steel and cement wholesale)
- Security registered: B01 (General wholesale)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 General wholesale | 7,455 | 8,150 → 7,455 | Limit cut to drawn as receipts steady but stock below stock list and shop has fewer cartons than stock list, indicating money leaving business. | statement: weekly receipts stable around 1400-1436, drawn stable ~7455; visit_this_week: shop open and tidy but fewer cartons than stock list | – |
| B02 Civil works supplies | 4,572 | 6,759 → 8,449 | Green risk band, stable drawn, no suppliers waiting; no raise as main customer delayed payments. | code_risk_band green; drawn 4572 stable; notes: late 6 days once, large receivables | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 3352 / purchase lot 0, rated green: raise; move_size: asked 8717 is more than 25% from 6759; cut to 8449 |
| B03 School supplies | 1,292 | 5,964 → 5,165 | Amber risk band with low utilization and credit falls in a row; no raise without request. | code_risk_band amber; util 0.22 low; credit_falls_in_a_row 5 | free_funds: raises need 27161 but only 1256 is free: unused room trimmed 5964 -> 5165 (uses 22%) |
| B04 Steel and cement wholesale | 6,262 | 7,554 → 6,262 | Limit cut to drawn as receipts steady and no request; buyers on credit noted but no signs of falling receipts or trouble. | statement: weekly receipts stable ~3200-3300, drawn stable ~6262; visit_this_week: yard busy with buyers on three weeks' credit | – |
| B05 Metal works | 4,473 | 5,566 → 5,099 | Amber risk band, stable drawn, no request; keep limit unchanged. | code_risk_band amber; drawn 4473 stable; no new spend or request | free_funds: raises need 27161 but only 2055 is free: unused room trimmed 5566 -> 5099 (uses 80%) |
| B06 Edible oil | 4,870 | 5,566 → 5,979 | Green risk band, high utilization, new spend but no security; no raise due to funds limit. | code_risk_band green; util 0.87 high; new_spend true | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 236 / purchase lot 329, rated green: rais |
| B07 Coffee export | 2,982 | 4,572 → 5,715 | Green risk band, steady drawn, large season peak and lot size; no raise due to funds limit. | code_risk_band green; drawn 2982 stable; season_peak 11134 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 9266 / purchase lot 1891, rated green: ra; move_size: asked 15553 is more than 25% from 4572; cut to 5715 |
| B08 Building materials | 6,262 | held 7,355 | Amber risk band, credit falls in a row, staged request per closed file lessons; trimmed limit to drawn. | code_risk_band amber; credit_falls_in_a_row 3; staged_request true | staged_request: asks 10735 to reach new buyers: step 10% of the extra (first tenth): 7355 -> 7693; funds: desk exposure would be 64411, limit 64073; cut to 7355 |
| B09 Civil works supplies | 4,870 | 6,759 → 6,879 | Amber risk band, credit falls in a row, stable drawn; no raise due to large receivables and main customer delay. | code_risk_band amber; credit_falls_in_a_row 4; drawn 4870 stable | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 3403 / purchase lot 0, rated amber: raise; move_size: asked 9101 is more than 25% from 6759; cut to 8449; funds: desk exposure would be 65643, limit 64073; cut to 6879 |
| B10 Coffee export | 2,982 | 4,572 → 5,715 | Green risk band, large season peak and lot size, loss in last accounts; no raise due to funds and equity thin. | code_risk_band green; season_peak 11329; lot 1911 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 9380 / purchase lot 1911, rated green: ra; move_size: asked 15701 is more than 25% from 4572; cut to 5715 |

### Week 2

Funds 64,073, unallocated 0 at the opening. Limits proposed by: models.

- Visit B02 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B08 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 5,147 | held 8,449 | Green risk with approved certificates shown in visit; stable drawn and utilization; no raise due to desk funds limit but security advised early. | visit: yard full with approved certificates; features: drawn 5147, util 0.61, weeks_over_limit 0; code_risk_band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 575 a week / last year's rise over the same weeks 3334 / purchase lot 0, rated green: rai; funds: desk exposure would be 64954, limit 64073; cut to 8449 |
| B05 Metal works | 4,561 | held 5,099 | Green risk, stable drawn, no request; no change to limit. | features: util 0.89, drawn_growth 88, weeks_over_limit 0; code_risk_band: green; notes: no request, stable drawn | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 88 a week / last year's rise over the same weeks 205 / purchase lot 0, rated green: raise; funds: desk exposure would be 64217, limit 64073; cut to 5099 |
| B06 Edible oil | 5,142 | held 5,979 | Green risk with new spend and good sales growth; security advised early but no raise due to desk funds limit. | features: new_spend true, drawn_growth 272, util 0.86; code_risk_band: green; notes: security early advised, no raise due to funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 272 a week / last year's rise over the same weeks 8 / purchase lot 329, rated green: rais; funds: desk exposure would be 64121, limit 64073; cut to 5979 |
| B07 Coffee export | 3,022 | held 5,715 | Green risk with large season peak; no raise due to desk funds limit; security advised early. | features: season_peak 11094, util 0.53; code_risk_band: green; notes: security early advised, no raise due to funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 40 a week / last year's rise over the same weeks 11008 / purchase lot 1891, rated green: ; move_size: asked 17514 is more than 25% from 5715; cut to 7144; funds: desk exposure would be 65502, limit 64073; cut to 5715 |
| B08 Building materials | 6,768 | held 7,355 | Amber risk with staged request; trimmed limit last week; security advised early; hold limit to monitor new buyers and truck purchase. | features: staged_request true, credit_falls_in_a_row 4, drawn 6768; code_risk_band: amber; visit: yard full, quote for trucks | staged_request: asks 10735 to reach new buyers: step 10% of the extra (first tenth): 7355 -> 7693; funds: desk exposure would be 64411, limit 64073; cut to 7355 |
| B09 Civil works supplies | 5,615 | held 6,879 | Limit above drawn; drawn stable but credit falling 5 weeks in a row; no security held; ask for security. | Drawn 5615 below limit 6879; credit falls 8% with 5 weeks in a row; No security held; Receipts declining from 1117 to 535 over weeks | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 9729; asked 5615 -> 6879 |
| B10 Coffee export | 3,012 | held 5,715 | Green risk but loss and thin equity; security advised early; no raise due to desk funds limit. | features: loss in last accounts, util 0.53; code_risk_band: green; notes: security early advised, no raise | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 11285 / purchase lot 1911, rated green: ; move_size: asked 17829 is more than 25% from 5715; cut to 7144; funds: desk exposure would be 65502, limit 64073; cut to 5715 |

### Week 3

Funds 64,073, unallocated 0 at the opening. Limits proposed by: models.

- Visit B09 (Civil works supplies): "Yard full. The owner shows certificates. The last one isn't countersigned."
- Visit B06 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 5,741 | 8,449 → 8,494 | Green risk but bureau payments delayed; no raise due to desk funds limit; security early advised but not held. | Approved certificates shown in visit; Drawn 5741 below limit 8449; No suppliers waiting, utilization 0.68 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 584 a week / last year's rise over the same weeks 2740 / purchase lot 0, rated green: rai; funds: desk exposure would be 64909, limit 64073; cut to 8494 |
| B03 School supplies | 1,335 | held 5,165 | Green risk but low utilization and credit falls; no request; hold limit and advise security early. | Utilization 0.26, drawn 1335 below limit 5165; No new spend, credit falls slight; No security held | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 22 a week / last year's rise over the same weeks 3634 / purchase lot 0, rated green: rais; funds: desk exposure would be 64374, limit 64073; cut to 5165 |
| B05 Metal works | 4,636 | 5,099 → 5,385 | Green risk, stable drawn, no request; hold limit with no security needed now. | Drawn 4636 below limit 5099; Utilization 0.91, stable drawn; No security held | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 82 a week / last year's rise over the same weeks 259 / purchase lot 0, rated green: raise |
| B06 Edible oil | 5,300 | 5,979 → 6,192 | Green risk with new spend and growing drawn; no raise due to funds; security early advised. | Drawn 5300 below limit 5979; New spend true, drawn growth 215; Presses at full capacity, new import contracts | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 215 a week / last year's rise over the same weeks 0 / purchase lot 329, rated green: rais |
| B07 Coffee export | 5,264 | held 5,715 | Green risk with large season peak; no raise due to funds; security early advised. | Drawn 5264 below limit 5715; Large season peak 8852; No security held | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 1141 a week / last year's rise over the same weeks 8782 / purchase lot 1891, rated green:; move_size: asked 17531 is more than 25% from 5715; cut to 7144; funds: desk exposure would be 65502, limit 64073; cut to 5715 |
| B08 Building materials | 7,317 | held 7,355 | Amber risk with staged request; trimmed limit previously; hold limit and security early advised. | Drawn 7317 near limit 7355; Credit falls in a row 5, staged request true; Security not held | staged_request: asks 10735 to reach new buyers: step 10% of the extra (first tenth): 7317 -> 7693; funds: desk exposure would be 64411, limit 64073; cut to 7355 |
| B09 Civil works supplies | 6,335 | 6,879 → 6,335 | Drawn 6335 exceeds limit; receipts falling 15%+ over 6 weeks; visit shows incomplete certificates; no security held; step limit down 20% weekly. | Receipts down from 1103 to 454 over 6 weeks (-59%); Drawn 6335 exceeds limit 6879; Visit week 3: Yard full; last certificate not countersigned | move_size: asked 5068 is more than 25% from 6879; cut to 5159; harsh_budget: 2 harsh steps already in 4 weeks; 5159 softened to 6335 (each extra one trims the desk's funds 1.5%) |

### Week 4

Funds 64,073, unallocated -264 at the opening. Limits proposed by: models.

- Visit B10 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B07 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 6,324 | held 8,494 | Amber risk with approved certificates; bureau payments delayed; hold limit at drawn; security early advised but not held; no raise due to over funds. | statement: drawn 6324, approved certificates noted; features: code_risk_band amber, weeks_over_limit 0; notes: security early advised, bureau payments delayed | keep_fed: asked 6324 is under what it will need 9330 (drawn 6324 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 584 a week / last year's rise over the same weeks 2157 / purchase lot 0, rated amber: rai; funds: desk exposure would be 65173, limit 64073; cut to 8494 |
| B03 School supplies | 1,374 | held 5,165 | Green risk, low utilization, no request; hold limit; security early advised but not held; no raise due to over funds. | statement: drawn 1374, utilization 0.27; features: code_risk_band green, no new spend; notes: security early advised | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 27 a week / last year's rise over the same weeks 3664 / purchase lot 0, rated green: rais; funds: desk exposure would be 64714, limit 64073; cut to 5165 |
| B06 Edible oil | 5,603 | held 6,192 | Green risk, new spend with large drawn growth; security early advised but not held; no raise due to over funds. | statement: drawn 5603, new spend true; features: code_risk_band green, drawn_growth 244.3; notes: security early advised | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 244 a week / last year's rise over the same weeks 0 / purchase lot 329, rated green: rais; funds: desk exposure would be 64671, limit 64073; cut to 6192 |
| B07 Coffee export | 5,300 | held 5,715 | Green risk with large season peak; contract in place but no buyer advance yet; security early advised; no raise due to over funds. | statement: drawn 5300, season_peak 8816; features: code_risk_band green, lot 1891; visit_this_week: contract in office, waiting buyer confirmation | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 773 a week / last year's rise over the same weeks 8778 / purchase lot 1891, rated green: ; move_size: asked 17566 is more than 25% from 5715; cut to 7144; funds: desk exposure would be 65766, limit 64073; cut to 5715 |
| B08 Building materials | 7,355 | held 7,355 | Amber risk with staged request; suppliers waiting; security early advised but not held; hold limit due to over funds. | statement: drawn 7355, staged_request true; features: code_risk_band amber, suppliers_waiting 506; notes: security early advised | staged_request: asks 10735 to reach new buyers: step 10% of the extra (first tenth): 7355 -> 7693; feed_need: suppliers waiting 506.0 / weeks over limit 0.0 / drawn growing 364 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 65630, limit 64073; cut to 7355 |
| B09 Civil works supplies | 6,335 | held 6,335 | Drawn equals limit; receipts falling 9% with 7 weeks in a row; no security held; visit shows incomplete certificates; cut limit 20% below drawn. | drawn=6335, limit=6335; credits_change=-0.09, credit_falls_in_a_row=7; visit week 3: Yard full; last certificate not countersigned | harsh_budget: 2 harsh steps already in 4 weeks; 5068 softened to 6335 (each extra one trims the desk's funds 1.5%) |

### Week 5

Funds 64,073, unallocated -1,811 at the opening. Limits proposed by: models.

- Visit B05 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B03 (School supplies): "Shop calm. The owner talks about the new school term."

- Security registered: B09 (Civil works supplies)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 6,923 | held 8,494 | Amber risk with bureau payments delayed but approved certificates; no raise due to desk over funds; security early advised. | statement: stable drawn growth, bureau certificates approved; code_risk_band amber; notes: security early advised | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 588 a week / last year's rise over the same weeks 1558 / purchase lot 0, rated amber: rai; funds: desk exposure would be 66720, limit 64073; cut to 8494 |
| B03 School supplies | 1,424 | held 5,165 | Amber risk with low utilization and no request; hold limit; security early advised. | statement: low utilization 0.28, drawn growth minimal; code_risk_band amber; visit: shop calm, no request | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 33 a week / last year's rise over the same weeks 3644 / purchase lot 0, rated amber: rais; funds: desk exposure would be 66294, limit 64073; cut to 5165 |
| B06 Edible oil | 5,915 | held 6,192 | Green risk with new spend and good utilization; no raise due to desk over funds; security early advised. | statement: utilization 0.96, drawn growth 261.25, new spend true; code_risk_band green; notes: security early advised | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 261 a week / last year's rise over the same weeks 0 / purchase lot 329, rated green: rais; funds: desk exposure would be 66561, limit 64073; cut to 6192 |
| B07 Coffee export | 5,351 | held 5,715 | Amber risk with large season peak and no security; no raise due to desk over funds; security early advised. | statement: utilization 0.94, large season peak 8765; code_risk_band amber; notes: contract ready, security early advised | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 592 a week / last year's rise over the same weeks 8746 / purchase lot 1891, rated amber: ; move_size: asked 17587 is more than 25% from 5715; cut to 7144; funds: desk exposure would be 67313, limit 64073; cut to 5715 |
| B08 Building materials | 7,817 | held 7,355 | Amber risk with staged request and suppliers waiting; trimmed limit last week; hold limit; security early advised. | statement: utilization 1.06, credit falls in a row 7, staged request true; code_risk_band amber; notes: trimmed limit, security early advised | staged_request: asks 10735 to reach new buyers: step 10% of the extra (first tenth): 7355 -> 7693; feed_need: suppliers waiting 882.0 / weeks over limit 1.0 / drawn growing 389 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 9569 is more than 25% from 7355; cut to 9194; funds: desk exposure would be 67261, limit 64073; cut to 7817; desk: the desk refused: over_the_desk_funds |
| B09 Civil works supplies | 6,975 | 6,335 → 4,980 | Drawn exceeds limit; receipts falling 8 weeks in a row; no security held; visit shows incomplete certificates; credit risk confirmed. | drawn 6975 > limit 6335; credit_falls_in_a_row 8; no security held | – |
| B10 Coffee export | 5,480 | held 5,715 | Green risk with signed contract and buyer's advance; no raise due to desk over funds; security early requested. | statement: utilization 0.96, large season peak 8831, contract and buyer's advance confirmed; code_risk_band green; notes: security early requested | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 624 a week / last year's rise over the same weeks 8831 / purchase lot 1911, rated green: ; move_size: asked 17845 is more than 25% from 5715; cut to 7144; funds: desk exposure would be 67313, limit 64073; cut to 5715 |

### Week 6

Funds 64,073, unallocated -4,090 at the opening. Limits proposed by: models.

- Visit B02 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B08 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 7,523 | held 8,494 | Green risk with approved bureau certificates; no raise allowed due to desk over funds; security early advised. | code_risk_band green; approved certificates shown; security_held false | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 594 a week / last year's rise over the same weeks 958 / purchase lot 0, rated green: rais; funds: desk exposure would be 68999, limit 64073; cut to 8494 |
| B03 School supplies | 1,504 | held 5,165 | Amber risk with low utilization and no request; security early advised; hold limit due to over funds. | code_risk_band amber; util 0.29; no request | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 45 a week / last year's rise over the same weeks 3564 / purchase lot 0, rated amber: rais; funds: desk exposure would be 68573, limit 64073; cut to 5165 |
| B05 Metal works | 5,065 | held 5,385 | Limit above drawn; drawn stable; no security held; no harsh step needed; no request. | drawn=5065 < limit=5385; No security held; Credit falls in a row=4 but drawn stable | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5572; asked 5065 -> 5385 |
| B07 Coffee export | 5,390 | held 5,715 | Green risk with large coffee season peak and contract ready; security early advised; no raise due to over funds. | code_risk_band green; season_peak 8726; contract ready | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 592 a week / last year's rise over the same weeks 8726 / purchase lot 1891, rated green: ; move_size: asked 17608 is more than 25% from 5715; cut to 7144; funds: desk exposure would be 69592, limit 64073; cut to 5715 |
| B08 Building materials | 8,654 | held 7,355 | Amber risk with staged request and suppliers waiting; security early advised; hold limit due to over funds. | code_risk_band amber; staged_request true; suppliers_waiting 882 | staged_request: asks 10735 to reach new buyers: step 10% of the extra (first tenth): 7355 -> 7693; feed_need: suppliers waiting 882.0 / weeks over limit 2.0 / drawn growing 472 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 10490 is more than 25% from 7355; cut to 9194; funds: desk exposure would be 68703, limit 64073; cut to 8654; desk: the desk refused: over_the_desk_funds |
| B10 Coffee export | 5,523 | held 5,715 | Amber risk with large coffee season peak, signed contract and buyer's advance; security early advised; no raise due to risk and over funds. | code_risk_band amber; season_peak 8788; contract and buyer's advance confirmed | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 628 a week / last year's rise over the same weeks 8788 / purchase lot 1911, rated amber: ; move_size: asked 17845 is more than 25% from 5715; cut to 7144; funds: desk exposure would be 69592, limit 64073; cut to 5715 |

### Week 7

Funds 64,073, unallocated -5,610 at the opening. Limits proposed by: models.

- Visit B06 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B10 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B03 School supplies | 2,894 | held 5,165 | Amber risk with low utilization and no request; hold limit at drawn; security early advised but not held; no raise allowed due to desk over funds. | statement: drawn rising slowly from 1292 to 1424; features: util 0.56, code_risk_band amber, no request; notes: security early advised; hold limit | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 390 a week / last year's rise over the same weeks 2174 / purchase lot 0, rated amber: rai; funds: desk exposure would be 70059, limit 64073; cut to 5165 |
| B05 Metal works | 5,183 | held 5,385 | Amber risk with stable drawn and no request; cut limit to drawn to reduce risk; request security to mitigate risk; no raise allowed due to desk over funds. | statement: drawn rising from 4473 to 4918; features: code_risk_band amber, no request; notes: cut limit to drawn; request security | keep_fed: asked 4918 is under what it will need 5702 (drawn 5183 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o |
| B06 Edible oil | 5,040 | 6,192 → 6,158 | Green risk with new spend and season peak; hold limit at drawn; security early advised but not held; no raise allowed due to desk over funds. | statement: drawn fluctuating around 4870 to 5915; features: new_spend true, season_peak 495, code_risk_band green; notes: security early advised; hold limit | free_funds: raises need 28357 but only -5610 is free: unused room trimmed 6192 -> 6158 (uses 81%) |
| B07 Coffee export | 5,430 | held 5,715 | Green risk with large season peak and contract ready; hold limit at drawn; security early advised but not held; no raise allowed due to desk over funds. | statement: drawn rising from 2982 to 5390; features: season_peak 8665, lot 1891, code_risk_band green; notes: contract ready; security early advised; hold limit | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 42 a week / last year's rise over the same weeks 8665 / purchase lot 1891, rated green: r; move_size: asked 17585 is more than 25% from 5715; cut to 7144; funds: desk exposure would be 71078, limit 64073; cut to 5715 |
| B08 Building materials | 9,427 | held 7,355 | Amber risk with 3 weeks over limit and suppliers waiting; staged request; hold limit at drawn; security early advised but not held; no raise allowed due to desk over funds. | statement: drawn rising from 6262 to 7817; features: weeks_over_limit 3, suppliers_waiting 882, staged_request true, code_risk_band amber; notes: security early advised; hold limit | staged_request: asks 10735 to reach new buyers: step 10% of the extra (first tenth): 7355 -> 7693; feed_need: suppliers waiting 882.0 / weeks over limit 3.0 / drawn growing 528 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 11340 is more than 25% from 7355; cut to 9194; desk: the desk refused: over_the_desk_funds |
| B10 Coffee export | 5,567 | held 5,715 | Amber risk with large season peak, contract and buyer's advance seen; hold limit at drawn; security early advised but not held; no raise allowed due to desk over funds. | statement: drawn rising from 2982 to 5523; features: season_peak 8710, lot 1911, code_risk_band amber; notes: contract and buyer's advance seen; security early advised; hold limit | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 39 a week / last year's rise over the same weeks 8710 / purchase lot 1911, rated amber: r; move_size: asked 17807 is more than 25% from 5715; cut to 7144; funds: desk exposure would be 71078, limit 64073; cut to 5715 |

### Week 8

Funds 64,073, unallocated -7,427 at the opening. Limits proposed by: models.

- Visit B07 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."
- Visit B05 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 8,494 | held 8,494 | Amber risk with bureau payments delayed; hold limit at drawn; security early advised but not held yet. | code_risk_band amber; bureau has approved certificates; drawn 8494 | feed_need: suppliers waiting 239.0 / weeks over limit 0.0 / drawn growing 542 a week / last year's rise over the same weeks 1546 / purchase lot 0, rated amber: r; move_size: asked 11307 is more than 25% from 8494; cut to 10618; funds: desk exposure would be 73624, limit 64073; cut to 8494 |
| B03 School supplies | 4,268 | held 5,165 | Amber risk with low utilization and no request; hold limit at drawn; security early advised. | code_risk_band amber; util 0.83; drawn 4268 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 724 a week / last year's rise over the same weeks 831 / purchase lot 0, rated amber: rais; funds: desk exposure would be 71944, limit 64073; cut to 5165 |
| B06 Edible oil | 5,375 | held 6,158 | Green risk with new spend and season peak; hold limit at drawn; security early advised but not held. | code_risk_band green; new_spend true; season_peak 123 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -57 a week / last year's rise over the same weeks 0 / purchase lot 329, rated green: rais; funds: desk exposure would be 71617, limit 64073; cut to 6158 |
| B07 Coffee export | 5,473 | held 5,715 | Green risk with large season peak and contract ready; hold limit at drawn; security early advised. | code_risk_band green; season_peak 6875; contract ready | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 43 a week / last year's rise over the same weeks 6875 / purchase lot 1891, rated green: r; move_size: asked 15663 is more than 25% from 5715; cut to 7144; funds: desk exposure would be 72929, limit 64073; cut to 5715 |
| B08 Building materials | 10,177 | held 7,355 | Amber risk with staged request and suppliers waiting; hold limit at drawn plus week's need; security early advised. | code_risk_band amber; staged_request true; weeks_over_limit 4 | feed_need: suppliers waiting 882.0 / weeks over limit 4.0 / drawn growing 706 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 12165 is more than 25% from 7355; cut to 9194; desk: the desk refused: over_the_desk_funds |
| B10 Coffee export | 5,614 | held 5,715 | Amber risk with large season peak, contract and buyer's advance seen; hold limit at drawn; security early advised. | code_risk_band amber; season_peak 6807; contract and buyer's advance seen | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 40 a week / last year's rise over the same weeks 6807 / purchase lot 1911, rated amber: r; move_size: asked 15766 is more than 25% from 5715; cut to 7144; funds: desk exposure would be 72929, limit 64073; cut to 5715 |

### Week 9

Funds 64,073, unallocated -9,031 at the opening. Limits proposed by: models.

- Visit B02 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B03 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 4,128 | 8,494 → 5,154 | Amber risk, bureau payments delayed but approved certificates shown; hold limit; security advised early. | code_risk_band amber; approved certificates shown; drawn 4128 | free_funds: raises need 10252 but only -9031 is free: unused room trimmed 8494 -> 5154 (uses 49%) |
| B03 School supplies | 5,165 | held 5,165 | Amber risk, steady business, no request; hold limit; security advised early. | code_risk_band amber; drawn 5165; limit 5165 | feed_need: suppliers waiting 479.0 / weeks over limit 0.0 / drawn growing 935 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 70808, limit 64073; cut to 5165 |
| B05 Metal works | 5,366 | held 5,385 | Amber risk, stable business; cut limit to drawn; security requested due to risk and exposure. | code_risk_band amber; drawn 5366; limit 5385 | keep_fed: asked 5366 is under what it will need 5903 (drawn 5366 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o |
| B06 Edible oil | 5,734 | held 6,158 | Green risk, new spend, season peak; hold limit; security advised early. | code_risk_band green; new_spend true; season_peak 0 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -45 a week / last year's rise over the same weeks 0 / purchase lot 329, rated green: rais; funds: desk exposure would be 70276, limit 64073; cut to 6158 |
| B07 Coffee export | 5,516 | held 5,715 | Amber risk, large season peak, contract ready; hold limit; security advised early. | code_risk_band amber; season_peak 1616; contract ready | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 41 a week / last year's rise over the same weeks 1616 / purchase lot 1891, rated amber: r; move_size: asked 9926 is more than 25% from 5715; cut to 7144; funds: desk exposure would be 71193, limit 64073; cut to 5715 |
| B10 Coffee export | 5,661 | held 5,715 | Amber risk, large season peak, contract and buyer's advance confirmed; hold limit; security advised early. | code_risk_band amber; season_peak 1700; contract and buyer's advance confirmed | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 45 a week / last year's rise over the same weeks 1700 / purchase lot 1911, rated amber: r; move_size: asked 10200 is more than 25% from 5715; cut to 7144; funds: desk exposure would be 71193, limit 64073; cut to 5715 |

### Week 10

Funds 64,073, unallocated -6,642 at the opening. Limits proposed by: models.

- Visit B06 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B10 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 701 | 5,154 → 772 | Green risk, bureau payments delayed but approved certificates seen; hold limit; security early advised. | code_risk_band green; protect: bureau has approved certificates; drawn 701 | free_funds: raises need 1946 but only -6642 is free: unused room trimmed 5154 -> 772 (uses 14%) |
| B03 School supplies | 5,165 | held 5,165 | Amber risk, low utilization, no request; hold limit; security early advised. | code_risk_band green; util 1.0; no request | feed_need: suppliers waiting 523.0 / weeks over limit 0.0 / drawn growing 915 a week / last year's rise over the same weeks 0 / purchase lot 0, rated green: rais; funds: desk exposure would be 67005, limit 64073; cut to 5165 |
| B05 Metal works | 5,385 | held 5,385 | Amber risk; limit trimmed to drawn; security requested to reduce risk. | code_risk_band amber; drawn 5385; notes: cut limit to drawn; security requested | feed_need: suppliers waiting 46.0 / weeks over limit 0.0 / drawn growing 80 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; group_cap: group Alemayehu family would be 17145, limit 16401; cut to 5495; funds: desk exposure would be 66023, limit 64073; cut to 5385 |
| B10 Coffee export | 2,877 | 5,715 → 5,295 | Amber risk, large season peak, contract and buyer advance confirmed; hold limit; security early advised. | code_risk_band amber; season_peak 254; contract and buyer advance confirmed | free_funds: raises need 1946 but only -2260 is free: unused room trimmed 5715 -> 5295 (uses 50%) |

### Week 11

Funds 64,073, unallocated -1,840 at the opening. Limits proposed by: models.

- Visit B07 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."
- Visit B05 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 511 | 772 → 563 | Amber risk with delayed bureau payments; hold limit at drawn; security advised early; no raise allowed due to desk over funds. | code_risk_band amber; bureau payments delayed; security_held false | free_funds: raises need 1961 but only -1840 is free: unused room trimmed 772 -> 563 (uses 66%) |
| B03 School supplies | 4,605 | held 5,165 | Amber risk, steady business with no request; hold limit; security advised early; no raise allowed due to desk over funds. | code_risk_band amber; no request; drawn 4605 below limit 5165 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 428 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; move_size: asked 6478 is more than 25% from 5165; cut to 6456; funds: desk exposure would be 66995, limit 64073; cut to 5165 |
| B05 Metal works | 5,385 | held 5,385 | Amber risk with security requested but not held; limit at drawn; no raise allowed due to desk over funds. | code_risk_band amber; security_held false; limit equals drawn 5385 | feed_need: suppliers waiting 80.0 / weeks over limit 0.0 / drawn growing 50 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; group_cap: group Alemayehu family would be 16918, limit 16401; cut to 5495; funds: desk exposure would be 65814, limit 64073; cut to 5385 |
| B10 Coffee export | 2,917 | held 5,295 | Green risk with contract and buyer advance confirmed; limit trimmed to drawn; security advised early; no raise allowed due to desk over funds. | code_risk_band green; contract and buyer advance confirmed; drawn 2917 below limit 5295 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -662 a week / last year's rise over the same weeks 4 / purchase lot 1911, rated green: ra; funds: desk exposure would be 65725, limit 64073; cut to 5295 |

### Week 12

Funds 64,073, unallocated -1,631 at the opening. Limits proposed by: models.

- Visit B02 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B03 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 351 | 563 → 387 | Amber risk, delayed payments, bureau certificates approved; hold limit; security advised early; carry until bureau pays. | code_risk_band amber; approved certificates shown; protect: carry until bureau pays | free_funds: raises need 2822 but only -1631 is free: unused room trimmed 563 -> 387 (uses 62%) |
| B03 School supplies | 3,479 | 5,165 → 3,827 | Green risk, steady business, no request; hold limit; security early advised but not held. | code_risk_band green; no request; security_held false | free_funds: raises need 2822 but only -1455 is free: unused room trimmed 5165 -> 3827 (uses 67%) |
| B06 Edible oil | 4,812 | held 6,158 | Amber risk, new spend, stable receipts and contracts; hold limit; security early advised. | code_risk_band amber; new_spend true; security_held false | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -141 a week / last year's rise over the same weeks 493 / purchase lot 329, rated amber: r; funds: desk exposure would be 64230, limit 64073; cut to 6158 |
| B07 Coffee export | 5,638 | held 5,715 | Amber risk, coffee export with contract but no buyer advance; hold limit; security early advised. | code_risk_band amber; contract ready; security_held false | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 41 a week / last year's rise over the same weeks 0 / purchase lot 1891, rated amber: rais; move_size: asked 8282 is more than 25% from 5715; cut to 7144; funds: desk exposure would be 65619, limit 64073; cut to 5715 |
| B10 Coffee export | 2,944 | held 5,295 | Amber risk, coffee export with signed contract and buyer advance; hold limit; security early advised. | code_risk_band amber; contract and buyer advance confirmed; security_held false | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -668 a week / last year's rise over the same weeks 154 / purchase lot 1911, rated amber: ; funds: desk exposure would be 64405, limit 64073; cut to 5295 |

### Week 13

Funds 64,073, unallocated -117 at the opening. Limits proposed by: models.

- Visit B06 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B10 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 223 | 387 → 246 | Amber risk, delayed bureau payments; hold limit at drawn; security advised early; no raise due to over funds. | code_risk_band amber; bureau payments delayed; drawn 223 | free_funds: raises need 1261 but only -117 is free: unused room trimmed 387 -> 246 (uses 58%) |
| B03 School supplies | 2,261 | 3,827 → 2,572 | Green risk, steady business, no request; hold limit; security advised early due to season peak. | code_risk_band green; season_peak 77; drawn 2261 | free_funds: raises need 1261 but only 24 is free: unused room trimmed 3827 -> 2572 (uses 59%) |
| B05 Metal works | 5,385 | held 5,385 | Receipts stable but drawn rising and workshop has stopped a large job; limit cut 20% below drawn to reduce risk. | drawn rose from 4918 in w5 to 5385 in w10-11; workshop busy but one large job stopped at gate (visits w8, w11); notes w12: cut limit 20% below drawn to reduce risk | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 6102; asked 4308 -> 5385 |
| B06 Edible oil | 4,811 | 6,158 → 6,256 | Green risk, new spend with season peak and lot size; hold limit; security advised early; no raise due to over funds. | code_risk_band green; new_spend true; season_peak 547 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -231 a week / last year's rise over the same weeks 547 / purchase lot 329, rated green: r |
| B07 Coffee export | 3,945 | 5,715 → 6,626 | Amber risk, contract ready but no buyer advance; hold limit; security advised early; no raise due to over funds. | code_risk_band amber; contract ready; no buyer advance | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -393 a week / last year's rise over the same weeks 187 / purchase lot 1891, rated amber:  |
| B10 Coffee export | 2,971 | 5,295 → 5,547 | Amber risk, signed contract and buyer advance confirmed; hold limit; security advised early; no raise due to over funds. | code_risk_band amber; contract and buyer advance confirmed; drawn 2971 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -672 a week / last year's rise over the same weeks 160 / purchase lot 1911, rated amber:  |
