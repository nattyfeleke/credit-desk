# P12: P12: unused room moves to need

- **Run:** [01a2d058-2567-71d2-b633-60553199f072](https://simhours.10academy.org/play/runs/01a2d058-2567-71d2-b633-60553199f072) (practice)
- **Version that played:** commit `d4e821e`
- **Score:** 0
- **Who proposed the limits:** models, every week
- **Stopped trading by the valuation:** Building materials B02 (week 8), Civil works supplies B03 (week 8), General wholesale B05 (week 8), Steel and cement wholesale B08 (week 9)
- **Book value, our estimate:** -8,799 thousand birr (method in `desk/report.py`; not the grader's figure)

**Changed before this run**
- Over its funds, unused room trimmed from records-only red and <85%-use borrowers

**What it taught**
- 0 of 14: the model raised seven borrowers in week 2 on steady receipts, two with warning signs seen that week; the desk was out of funds from week 2
- P11 (49) made almost no moves in weeks 1-2: early restraint was right

## Borrowers

| Borrower | Business | Opening limit | Highest limit | Highest drawn | Limit wk 13 | Security asked | Result |
|---|---|---|---|---|---|---|---|
| B01 Zewdu Trading | Coffee export | 5,009 | 6,261 | 6,210 | 6,261 | no | trading |
| B02 Yonas PLC | Building materials | 8,058 | 8,240 | 12,205 | 8,240 | no | stopped week 8 |
| B03 Worku and Partners | Civil works supplies | 7,405 | 7,405 | 10,062 | 6,760 | week 6 | stopped week 8 |
| B04 Alemu and Sons | Coffee export | 5,009 | 5,009 | 3,683 | 5,009 | no | trading |
| B05 Selam and Partners | General wholesale | 8,929 | 8,929 | 9,934 | 8,311 | week 2 | stopped week 8 |
| B06 Genet PLC | Civil works supplies | 7,405 | 9,256 | 9,256 | 2,928 | no | trading |
| B07 Fikru and Daughters | School supplies | 6,534 | 6,534 | 5,517 | 4,101 | no | trading |
| B08 Mulu Business | Steel and cement wholesale | 8,276 | 8,276 | 9,037 | 6,655 | week 2 | stopped week 9 |
| B09 Lemlem PLC | Metal works | 6,098 | 6,098 | 5,516 | 5,516 | no | trading |
| B10 Kebede Enterprise | Edible oil | 6,098 | 7,000 | 6,899 | 7,000 | no | trading |

## Outlooks beside what happened

| Borrower | Business | Week 2 | Week 6 | Week 10 | What happened |
|---|---|---|---|---|---|
| B01 | Coffee export | 5% | 5% | 15% | still trading |
| B02 | Building materials | 60% | 76% | 95% | stopped week 8 |
| B03 | Civil works supplies | 15% | 90% | 95% | stopped week 8 |
| B04 | Coffee export | 15% | 10% | 10% | still trading |
| B05 | General wholesale | 90% | 90% | 95% | stopped week 8 |
| B06 | Civil works supplies | 5% | 5% | 5% | still trading |
| B07 | School supplies | 15% | 15% | 76% | still trading |
| B08 | Steel and cement wholesale | 90% | 90% | 95% | stopped week 9 |
| B09 | Metal works | 15% | 15% | 25% | still trading |
| B10 | Edible oil | 5% | 5% | 5% | still trading |

Brier score (0 is perfect, 0.25 is a coin toss): week 2: 0.098, week 6: 0.015, week 10: 0.069.

## Decisions, week by week

Limits the desk changed or tried to change, visits and security. Borrowers not listed were held at their limit. Every decision, held ones included, is in `desk.jsonl`.

### Week 2

Funds 69,509, unallocated 688 at the opening. Limits proposed by: models.

- Visit B05 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."
- Visit B08 (Steel and cement wholesale): "Yard busy. The clerk keeps a list of builders and contractors who buy on three weeks' credit."

- Security registered: B08 (Steel and cement wholesale)
- Security registered: B05 (General wholesale)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,295 | 5,009 → 6,261 | Receipts steady, utilization good at 66%, and lot size fits under new limit; raise within 25% max move. | statement: steady receipts ~160-168k weekly, drawn stable ~185-190k; features: util 0.66, lot 2055, weeks_over_limit 0 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 10074 / purchase lot 2055, rated green: r; move_size: asked 16967 is more than 25% from 5009; cut to 6261 |
| B02 Building materials | 7,434 | 8,058 → 8,240 | Main customer slowing, credit falls 3 weeks in a row, amber risk band; hold limit to drawn, no raise. | statement: main customer Mulu Business -566 weekly; features: credit_falls_in_a_row 3, util 0.92, code_risk_band amber | staged_request: asks 11761 to reach new buyers: step 10% of the extra (first tenth): 8058 -> 8428; funds: desk exposure would be 69697, limit 69509; cut to 8240 |
| B03 Civil works supplies | 6,152 | held 7,405 | Receipts have fallen steadily for 5 weeks with credit falling 8%, and the borrower asks for more until its main customer pays. Limit cut to drawn to avoid excess exposure. | credit_falls_in_a_row: 5 weeks; statement: receipts down from 1199 to 507 over 6 weeks; file notes: asks for more until main customer pays | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 10177; asked 6152 -> 7405 |
| B04 Coffee export | 3,300 | held 5,009 | Loss of 1.1m in last accounts, late 11 days, red flags despite green band; hold limit, no raise. | file: loss 1.1m, late 11 days; features: credit_falls_in_a_row 1, util 0.66, code_risk_band green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 10093 / purchase lot 2080, rated green: r; move_size: asked 17021 is more than 25% from 5009; cut to 6261; funds: desk exposure would be 70761, limit 69509; cut to 5009 |
| B05 General wholesale | 8,311 | 8,929 → 8,311 | Receipts stable with no credit falls; however, fewer cartons than stock list and no security held. Hold limit at drawn but request security. | credit_falls_in_a_row: 0; visit_this_week: shop open and tidy but fewer cartons than stock list; security_held: false | red_freeze: rated red (week 2: Shop open and tidy. Fewer cartons than the stock list.): no new money, limit 8500 -> drawn 8311; the room goes back to the desk |
| B06 Civil works supplies | 5,640 | 7,405 → 9,256 | Green risk band, steady receipts, utilization 76%, no credit falls; raise limit to max 25% for season rise. | statement: steady receipts ~1400 in, 1300 out; features: util 0.76, season_rise 3095, code_risk_band green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 3095 / purchase lot 0, rated green: raise; move_size: asked 9609 is more than 25% from 7405; cut to 9256 |
| B07 School supplies | 1,448 | 6,534 → 5,856 | Low utilization 22%, no request, credit falls 5 weeks; trim unused part to drawn plus week's need. | features: util 0.22, credit_falls_in_a_row 5, drawn 1448; statement: steady but low drawn | free_funds: raises need 27446 but only 688 is free: unused room trimmed 6534 -> 5856 (uses 22%) |
| B08 Steel and cement wholesale | 6,655 | 8,276 → 6,655 | Receipts stable with minor credit fall only 1 week; no request and steady profit. Hold limit at drawn. | credit_falls_in_a_row: 1; visit_this_week: yard busy with credit buyers; security_held: false | red_freeze: rated red (week 2: Yard busy. The clerk keeps a list of builders and contractors who buy on three wee): no new money, limit 8276 -> drawn 6655; the ro |
| B09 Metal works | 5,014 | 6,098 → 5,516 | Amber risk band, credit falls 5 weeks, no request; hold limit, no raise. | features: credit_falls_in_a_row 5, code_risk_band amber; statement: steady receipts ~1400 in, 1470 out | free_funds: raises need 27446 but only 1366 is free: unused room trimmed 6098 -> 5516 (uses 82%) |
| B10 Edible oil | 5,671 | 6,098 → 7,000 | Green risk band, utilization 93%, sales up 60%, lot size 311 fits; raise limit within 25% max move. | statement: steady receipts ~1850-1930 in, ~2100 out; features: util 0.93, lot 311, code_risk_band green | – |

### Week 3

Funds 69,509, unallocated 0 at the opening. Limits proposed by: models.

- Visit B06 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B02 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 5,807 | held 6,261 | Amber risk with steady receipts and high utilization; raise limit cautiously for washed coffee season within 25% max move. | statement: steady local by-product sales around 160 weekly; features: utilization 0.93, drawn growth 2512, season_peak 8108, lot 2055 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 2512 a week / last year's rise over the same weeks 8044 / purchase lot 2055, rated amber:; move_size: asked 17497 is more than 25% from 6261; cut to 7826; funds: desk exposure would be 71074, limit 69509; cut to 6261 |
| B02 Building materials | 8,240 | held 8,240 | Amber risk with main customer slowdown; hold limit at drawn and register security early. | statement: steady drawn at 8240, credits_change -0.07, credit_falls_in_a_row 4; visit: yard full with list of small builders and truck quote | staged_request: asks 11761 to reach new buyers: step 29% of the extra (account shows new spending or it is short): 8240 -> 9166; funds: desk exposure would be 70435, limit 69509; cut to 8240 |
| B03 Civil works supplies | 6,943 | held 7,405 | Receipts have fallen steadily for 6 weeks and drawn is near limit; no security held and main customer delayed payments. | 6 weeks of falling receipts (-15%+), drawn 6943 close to limit 7405; File notes: Late 4 days once, large receivables, asks for more until main customer pays; Statement shows steady decline in receipts and reliance on Mulu Business (-707 weekly) | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 10379; asked 6943 -> 7405 |
| B06 Civil works supplies | 6,261 | held 9,256 | Green risk with steady trade and approved certificates; raise limit cautiously for season peak within 25% max move. | statement: drawn 6261, utilization 0.68, credits_change 0.07; visit: yard full with approved certificates | funds: desk exposure would be 70253, limit 69509; cut to 9256 |
| B07 School supplies | 1,514 | held 5,856 | Amber risk with low utilization and no new spend; trim unused limit to near drawn plus week's need. | statement: drawn 1514, utilization 0.26, credits_change -0.01; features: season_peak 4064 | keep_fed: asked 3000 is under what it will need 6136 (drawn 1514 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 66 a week / last year's rise over the same weeks 4064 / purchase lot 0, rated amber: rais; funds: desk exposure would be 69789, limit 69509; cut to 5856 |
| B10 Edible oil | 5,850 | held 7,000 | Green risk with fast sales growth; raise limit cautiously within 25% max move to fund orders. | statement: drawn 5850, utilization 0.84, credits_change 0.04; features: new_spend true, season_peak 1034 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 179 a week / last year's rise over the same weeks 207 / purchase lot 311, rated green: ra; funds: desk exposure would be 69877, limit 69509; cut to 7000 |

### Week 4

Funds 69,509, unallocated 0 at the opening. Limits proposed by: models.

- Visit B03 (Civil works supplies): "Yard full. The owner shows certificates. The last one isn't countersigned."
- Visit B10 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 5,848 | held 6,261 | Steady coffee exporter with strong receipts and utilization; raise limit cautiously for washed coffee season within 25% max move. | statement: steady receipts 156-168k weekly, utilization 0.93, drawn growth 1276.5; notes: steady coffee exporter; cautious raise for season; features: lot 2055, season_peak 6155 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 1276 a week / last year's rise over the same weeks 6110 / purchase lot 2055, rated green:; move_size: asked 15415 is more than 25% from 6261; cut to 7826; funds: desk exposure would be 71074, limit 69509; cut to 6261 |
| B02 Building materials | 8,240 | held 8,240 | Main customer slowdown and suppliers waiting; hold limit and register security early to protect exposure. | statement: drawn stable at 8240, suppliers_waiting 644; notes: hold limit; register security due to customer risk; features: credit_falls_in_a_row 5, code_risk_band amber | staged_request: asks 11761 to reach new buyers: step 29% of the extra (account shows new spending or it is short): 8240 -> 9166; feed_need: suppliers waiting 644.0 / weeks over limit 0.0 / drawn growing 403 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 71042, limit 69509; cut to 8240 |
| B03 Civil works supplies | 7,405 | held 7,405 | Receipts have fallen steadily for 7 weeks with a 15%+ drop; drawn is rising sharply; visit found yard full but last certificate not countersigned, indicating trouble. | 7 weeks of credit falls in a row; Drawn growth 626.5; Visit week 4: Yard full, last certificate not countersigned | harsh_budget: 2 harsh steps already in 4 weeks; 6152 softened to 7405 (each extra one trims the desk's funds 1.5%) |
| B06 Civil works supplies | 6,854 | held 9,256 | Civil works supplier with steady trade and approved certificates; raise limit cautiously for season peak. | statement: drawn 6854, utilization 0.74, approved certificates shown; notes: green risk; cautious raise for season; features: season_peak 1871, code_risk_band amber | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 607 a week / last year's rise over the same weeks 1871 / purchase lot 0, rated amber: rai; funds: desk exposure would be 69851, limit 69509; cut to 9256 |
| B07 School supplies | 1,557 | held 5,856 | Low utilization and no new spend; trim unused limit to near drawn plus a week's need. | statement: drawn 1557, utilization 0.27; notes: trim unused limit due to low utilization; features: season_peak 4152 | keep_fed: asked 2000 is under what it will need 6280 (drawn 1557 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 54 a week / last year's rise over the same weeks 4152 / purchase lot 0, rated green: rais; funds: desk exposure would be 69933, limit 69509; cut to 5856 |
| B10 Edible oil | 6,174 | held 7,000 | Growing edible oil importer with strong sales and new contracts; raise limit cautiously within 25% max move. | statement: drawn 6174, utilization 0.88, sales up 60%; notes: raise cautiously for growing edible oil importer; features: lot 311, season_peak 1016 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 252 a week / last year's rise over the same weeks 246 / purchase lot 311, rated green: ra; funds: desk exposure would be 69914, limit 69509; cut to 7000 |

### Week 5

Funds 69,509, unallocated -1,167 at the opening. Limits proposed by: models.

- Visit B01 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."
- Visit B07 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 5,889 | held 6,261 | Steady coffee exporter with strong receipts and utilization; raise limit cautiously for washed coffee season within 25% max move. | statement: steady receipts around 160-170k weekly, drawn rising to 5848k; features: utilization 0.94, drawn growth 865k, season_peak 4147k; visit: washing station ready, contract in office | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 865 a week / last year's rise over the same weeks 4124 / purchase lot 2055, rated green: ; move_size: asked 13275 is more than 25% from 6261; cut to 7826; funds: desk exposure would be 72241, limit 69509; cut to 6261 |
| B02 Building materials | 8,842 | held 8,240 | Amber risk with main customer slowdown; hold limit at drawn and register security early due to customer risk and suppliers waiting. | statement: drawn at 8240k, receipts declining, credits_change -27%, weeks_over_limit 1; features: suppliers_waiting 966k, credit_falls_in_a_row 6; notes: repeated advice to hold limit and register security | staged_request: asks 11761 to reach new buyers: step 29% of the extra (account shows new spending or it is short): 8240 -> 9166; feed_need: suppliers waiting 966.0 / weeks over limit 1.0 / drawn growing 469 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 10789 is more than 25% from 8240; cut to 10300; funds: desk exposure would be 72134, limit 69509; cut to 8842; desk: the desk refused: over_the_desk_funds |
| B03 Civil works supplies | 7,650 | held 7,405 | Receipts have fallen steadily for 8 weeks, drawn rising, and visit found incomplete certificates; cut limit 20% below drawn to reduce risk. | Receipts down from 607 to 500 over 8 weeks; Drawn rose from 6152 to 7405; Visit week 4: Yard full, last certificate not countersigned | harsh_budget: 2 harsh steps already in 4 weeks; 6120 softened to 7405 (each extra one trims the desk's funds 1.5%) |
| B04 Coffee export | 3,409 | held 5,009 | Amber risk with losses and thin equity; hold limit at drawn and register security early to mitigate risk during weak coffee season. | statement: drawn at 3372k, receipts low and declining, credit_falls_in_a_row 2; features: utilization 0.68, losses reported in last accounts; notes: repeated advice to hold limit and register security | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 36 a week / last year's rise over the same weeks 4108 / purchase lot 2080, rated amber: r; move_size: asked 10557 is more than 25% from 5009; cut to 6261; funds: desk exposure would be 71928, limit 69509; cut to 5009 |
| B06 Civil works supplies | 7,466 | held 9,256 | Amber risk with approved bureau certificates; raise limit cautiously for season peak supported by certificates. | statement: drawn at 6854k rising, steady receipts; features: season_peak 1243k, bureau certificates approved; notes: cautious raise advised for season peak | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 609 a week / last year's rise over the same weeks 1243 / purchase lot 0, rated amber: rai; funds: desk exposure would be 71000, limit 69509; cut to 9256 |
| B07 School supplies | 1,613 | held 5,856 | Green risk but very low utilization and no new spend; trim unused limit to near drawn plus week's need. | features: utilization 0.28, drawn 1613k, season_peak 4133k; statement: steady receipts around 1150-1200k; notes: repeated advice to trim unused limit | keep_fed: asked 2000 is under what it will need 6321 (drawn 1613 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 55 a week / last year's rise over the same weeks 4133 / purchase lot 0, rated green: rais; funds: desk exposure would be 71141, limit 69509; cut to 5856 |
| B10 Edible oil | 6,522 | held 7,000 | Green risk with growing sales and new contracts; raise limit cautiously within 25% max move. | statement: drawn at 5850k rising, receipts growing; features: utilization 0.93, new spend true, season_peak 1041k; visit: presses at full capacity, new import contracts | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 284 a week / last year's rise over the same weeks 324 / purchase lot 311, rated green: ra; funds: desk exposure would be 71549, limit 69509; cut to 7000 |

### Week 6

Funds 69,509, unallocated -3,657 at the opening. Limits proposed by: models.

- Visit B09 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B04 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

- Security registered: B03 (Civil works supplies)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 5,933 | held 6,261 | Steady coffee exporter with strong receipts and contract ready; cautious raise for washed coffee season within 25% max move. | statement: steady receipts 156-168k weekly, drawn rising to 5889k; notes: steady receipts and contract ready for washed coffee season; features: utilization 0.95, lot 2055, season_peak 2067 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 660 a week / last year's rise over the same weeks 2067 / purchase lot 2055, rated green: ; move_size: asked 11061 is more than 25% from 6261; cut to 7826; funds: desk exposure would be 73785, limit 69509; cut to 6261 |
| B02 Building materials | 9,764 | held 8,240 | Amber risk with main customer slowdown and suppliers waiting; hold limit and register security early. | statement: drawn steady at 8240, weeks_over_limit 2, suppliers_waiting 966; notes: hold limit; register security early due to main customer risk; features: credit_falls_in_a_row 7, drawn_only_up true | staged_request: asks 11761 to reach new buyers: step 29% of the extra (account shows new spending or it is short): 8240 -> 9166; feed_need: suppliers waiting 966.0 / weeks over limit 2.0 / drawn growing 582 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 11804 is more than 25% from 8240; cut to 10300; funds: desk exposure would be 72756, limit 69509; cut to 9764; desk: the desk refused: over_the_desk_funds |
| B03 Civil works supplies | 8,450 | 7,405 → 6,760 | Drawn exceeds limit; receipts have fallen steadily for 9 weeks with a 15%+ drop; visit found yard full but certificates incomplete; cut limit 20% below drawn to reduce risk and request security. | drawn 8450 > limit 7405; credit_falls_in_a_row 9; receipts down from 603 to 498 over weeks | – |
| B04 Coffee export | 3,449 | held 5,009 | Green risk but weak financials and losses; hold limit at drawn and register security early. | statement: drawn steady around 3400, utilization 0.69; notes: hold limit at drawn; register security due to weak financials and losses; visit: washing station ready with contract and buyer's advance | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 37 a week / last year's rise over the same weeks 2003 / purchase lot 2080, rated green: r; move_size: asked 8286 is more than 25% from 5009; cut to 6261; funds: desk exposure would be 73472, limit 69509; cut to 5009 |
| B06 Civil works supplies | 8,097 | held 9,256 | Amber risk with approved bureau certificates; cautious raise for season peak supported by certificates. | statement: drawn rising to 7466, utilization 0.87; notes: cautious raise for season peak; bureau certificates support carry; features: credit_falls_in_a_row 4, drawn_only_up true | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 614 a week / last year's rise over the same weeks 630 / purchase lot 0, rated amber: rais; funds: desk exposure would be 72564, limit 69509; cut to 9256 |
| B07 School supplies | 1,612 | 5,856 → 4,910 | Amber risk with low utilization and no new spend; trim unused limit to drawn plus week's need. | statement: drawn steady around 1500, utilization 0.28; notes: trim unused limit due to low utilization and no new spend; features: weeks_over_limit 0, suppliers_waiting 0 | keep_fed: asked 1612 is under what it will need 4910 (drawn 1612 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o |
| B10 Edible oil | 6,747 | held 7,000 | Green risk with growing sales and new contracts; cautious raise within 25% max move. | statement: drawn rising to 6174, utilization 0.96; notes: cautious raise for growing edible oil importer with new contracts; features: new_spend true, season_peak 974, lot 311 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 269 a week / last year's rise over the same weeks 315 / purchase lot 311, rated green: ra; funds: desk exposure would be 73331, limit 69509; cut to 7000 |

### Week 7

Funds 69,509, unallocated -4,748 at the opening. Limits proposed by: models.

- Visit B06 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B02 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 5,977 | held 6,261 | Steady coffee exporter with green risk band; no raise due to desk over funds but keep limit for season peak and contract readiness. | statement: steady receipts and drawn growth 42.5%; notes: cautious raise for washed coffee season; contract ready; features: util 0.95, lot 2055, season_peak 82 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 42 a week / last year's rise over the same weeks 82 / purchase lot 2055, rated green: rai; move_size: asked 8926 is more than 25% from 6261; cut to 7826; funds: desk exposure would be 75822, limit 69509; cut to 6261 |
| B02 Building materials | 10,591 | held 8,240 | Amber risk with main customer slowing and suppliers waiting; hold limit and register security early due to customer risk and over limit weeks. | statement: drawn 8240-8842, weeks_over_limit 3; notes: hold limit; register security early due to main customer risk and suppliers waiting; features: util 1.29, suppliers_waiting 966 | staged_request: asks 11761 to reach new buyers: step 29% of the extra (account shows new spending or it is short): 8240 -> 9166; feed_need: suppliers waiting 966.0 / weeks over limit 3.0 / drawn growing 588 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 12713 is more than 25% from 8240; cut to 10300; desk: the desk refused: over_the_desk_funds |
| B04 Coffee export | 3,490 | held 5,009 | Green risk but weak financials and losses; hold limit at drawn and register security early to mitigate risk during weak coffee season. | statement: steady receipts, drawn growth 38.5%; notes: hold limit at drawn; register security due to weak financials and losses; features: util 0.7, lot 2080, season_peak 32 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 38 a week / last year's rise over the same weeks 32 / purchase lot 2080, rated green: rai; funds: desk exposure would be 75411, limit 69509; cut to 5009 |
| B07 School supplies | 3,140 | held 4,910 | Amber risk with low utilization and no new spend; trim unused limit early to reduce unused exposure. | features: util 0.64, no new spend, drawn growth 406.5; notes: trim unused limit due to low utilization and no new spend; weeks_over_limit: 0 | keep_fed: asked 4300 is under what it will need 5002 (drawn 3140 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 406 a week / last year's rise over the same weeks 1407 / purchase lot 0, rated amber: rai; funds: desk exposure would be 74349, limit 69509; cut to 4910 |
| B09 Metal works | 5,516 | held 5,516 | Amber risk with stable receipts and no request; hold limit steady with no raise. | statement: stable receipts, drawn growth 93; notes: hold limit steady; stable receipts and no request; features: util 1.0 | feed_need: suppliers waiting 67.0 / weeks over limit 0.0 / drawn growing 93 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; funds: desk exposure would be 74883, limit 69509; cut to 5516 |

### Week 8

Funds 69,509, unallocated -6,488 at the opening. Limits proposed by: models.

- Visit B10 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B01 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 6,022 | held 6,261 | Steady coffee exporter with a contract ready and receipts stable; no raise due to desk over funds but keep room for season peak. | Statement: steady drawn around 5900-6000 with receipts stable (w0-w7).; Visit: washing station ready, contract in office, buyer confirmation awaited.; Features: utilization 0.96, drawn growth 43.5%, season peak 64, weeks_over_limit 0. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 44 a week / last year's rise over the same weeks 64 / purchase lot 2055, rated amber: rai; move_size: asked 8956 is more than 25% from 6261; cut to 7826; funds: desk exposure would be 77562, limit 69509; cut to 6261 |
| B02 Building materials | 11,415 | held 8,240 | Amber risk with main customer slowing and suppliers waiting; hold limit to avoid pushing over limit and register security early. | Statement: drawn rising from 8240 to 10591, weeks_over_limit 4, suppliers_waiting 966.; File notes: asks for staged funding to reach new buyers; main customer risk noted.; Features: utilization 1.39, credit falls in a row 9, weeks_pinned 5. | staged_request: asks 11761 to reach new buyers: step 29% of the extra (account shows new spending or it is short): 8842 -> 9166; feed_need: suppliers waiting 966.0 / weeks over limit 4.0 / drawn growing 794 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 13620 is more than 25% from 8240; cut to 10300; desk: the desk refused: over_the_desk_funds |
| B04 Coffee export | 3,516 | held 5,009 | Green risk with signed contract and buyer advance; hold limit at drawn due to weak financials and losses; register security early. | Statement: drawn steady around 3300-3500, utilization 0.7.; Visit: contract and buyer's advance confirmed.; File notes: loss of 1.1m, equity thin. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 36 a week / last year's rise over the same weeks 0 / purchase lot 2080, rated green: rais; funds: desk exposure would be 77144, limit 69509; cut to 5009 |
| B06 Civil works supplies | 9,256 | held 9,256 | Green risk with approved bureau certificates; hold limit at drawn due to over funds; carry until bureau pays. | Statement: drawn rising from 5640 to 8729, utilization 1.0.; Visits: approved certificates shown.; File notes: late once, profit flat. | feed_need: suppliers waiting 124.0 / weeks over limit 0.0 / drawn growing 600 a week / last year's rise over the same weeks 0 / purchase lot 0, rated green: rais; funds: desk exposure would be 77059, limit 69509; cut to 9256 |
| B10 Edible oil | 5,915 | held 7,000 | Green risk with growing edible oil imports and new contracts; no raise due to over funds; keep room for season peak. | Statement: drawn rising from 5671 to 6747, utilization 0.84.; Visits: presses at full capacity; new import contracts on desk.; Features: season peak 827, new spend true. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -65 a week / last year's rise over the same weeks 218 / purchase lot 311, rated green: ra; funds: desk exposure would be 76086, limit 69509; cut to 7000 |

### Week 9

Funds 69,509, unallocated -8,934 at the opening. Limits proposed by: models.

- Visit B07 (School supplies): "Shop calm. The owner talks about the new school term."
- Visit B09 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 6,071 | held 6,261 | Steady receipts and contract ready for washed coffee season; no raise due to over funds but keep room for season peak. | statement: steady receipts w1-w8, drawn rising from 5807 to 6022; features: utilization 0.97, drawn growth 45.5%, season_peak 45; notes: cautious raise blocked by over funds; season peak room preserved | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 46 a week / last year's rise over the same weeks 45 / purchase lot 2055, rated amber: rai; move_size: asked 8989 is more than 25% from 6261; cut to 7826; funds: desk exposure would be 77694, limit 69509; cut to 6261 |
| B04 Coffee export | 3,559 | held 5,009 | Weak financials and losses; green risk but security needed early; hold limit at drawn; no raise due to over funds. | statement: drawn stable around 3300-3516, utilization 0.71; features: season_peak 0, credit_falls_in_a_row 1; notes: hold limit; security needed due to weak financials | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 38 a week / last year's rise over the same weeks 0 / purchase lot 2080, rated green: rais; funds: desk exposure would be 77323, limit 69509; cut to 5009 |
| B06 Civil works supplies | 4,239 | 9,256 → 6,942 | Approved bureau certificates support carry; green risk; hold limit; no raise due to over funds. | statement: drawn rising from 5640 to 9256, utilization 0.46; features: credit_falls_in_a_row 0, bureau certificates approved; notes: hold limit; bureau certificates support carry; no raise due to over funds | free_funds: raises need 6691 but only -8934 is free: unused room trimmed 9256 -> 4663 (uses 46%); move_size: asked 4663 is more than 25% from 9256; cut to 6942 |
| B07 School supplies | 5,417 | held 4,910 | Low utilization and no new spend; trimmed unused limit; amber risk; no raise. | features: utilization 1.1 but low utilization trend, weeks_over_limit 1; notes: trimmed unused limit due to low utilization and no new spend | feed_need: suppliers waiting 784.0 / weeks over limit 1.0 / drawn growing 951 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 6822 is more than 25% from 4910; cut to 6138; funds: desk exposure would be 76850, limit 69509; cut to 5417; desk: the desk refused: over_the_desk_funds |
| B08 Steel and cement wholesale | 7,783 | held 6,655 | Limit below drawn would push borrower over limit; receipts stable and security held; hold limit at drawn. | drawn 7783 above limit 6655, weeks_over_limit 4; security held; receipts stable, no credit falls in a row | no_raise_on_red: asked 7119 but the statement/visit band is red; held at 6655 |
| B10 Edible oil | 6,167 | held 7,000 | Growing edible oil importer with new contracts; green risk; no raise due to over funds; keep room for season peak. | statement: drawn stable at 5510-6747, utilization 0.88; features: season_peak 770, new_spend true; notes: hold limit; no raise due to over funds; season peak room preserved | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -89 a week / last year's rise over the same weeks 242 / purchase lot 311, rated green: ra; funds: desk exposure would be 76522, limit 69509; cut to 7000 |

### Week 10

Funds 69,509, unallocated -7,974 at the opening. Limits proposed by: models.

- Visit B06 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B04 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 6,121 | held 6,261 | Steady coffee exporter with contract and season peak room; no raise due to desk over funds. | statement: steady receipts w2-w9, drawn rising from 3295 to 6071; features: utilization 0.98, season_peak 23, weeks_over_limit 0; notes: cautious raise blocked by over funds, amber risk | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 47 a week / last year's rise over the same weeks 23 / purchase lot 2055, rated amber: rai; move_size: asked 9019 is more than 25% from 6261; cut to 7826; funds: desk exposure would be 77312, limit 69509; cut to 6261 |
| B04 Coffee export | 3,588 | held 5,009 | Green risk coffee exporter with contract and buyer advance; hold limit and register security early due to weak financials. | statement: steady drawn 3300-3559, utilization 0.72; features: lot 2080, season_peak 0, weeks_over_limit 0; visit: contract and buyer advance confirmed | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 35 a week / last year's rise over the same weeks 0 / purchase lot 2080, rated green: rais; funds: desk exposure would be 76973, limit 69509; cut to 5009 |
| B06 Civil works supplies | 862 | 6,942 → 5,206 | Green risk with approved bureau certificates; hold limit; no raise due to desk over funds. | statement: drawn fluctuates, bureau certificates approved; features: utilization 0.12, weeks_over_limit 0; visit: approved certificates shown | free_funds: raises need 6710 but only -7974 is free: unused room trimmed 6942 -> 949 (uses 12%); move_size: asked 949 is more than 25% from 6942; cut to 5206 |
| B07 School supplies | 5,517 | held 4,910 | Amber risk with low utilization and no new spend; trimmed unused limit to reduce risk. | statement: drawn rising from 1448 to 5517, weeks_over_limit 2; features: utilization 1.12, credits_change -0.01; notes: trimmed unused limit due to low utilization and no new spend | feed_need: suppliers waiting 784.0 / weeks over limit 2.0 / drawn growing 976 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 6932 is more than 25% from 4910; cut to 6138; funds: desk exposure would be 76368, limit 69509; cut to 5517; desk: the desk refused: over_the_desk_funds |
| B10 Edible oil | 6,503 | held 7,000 | Green risk edible oil importer with growing sales and new contracts; hold limit due to desk over funds. | statement: drawn 5671-6522, utilization 0.93; features: season_peak 717, lot 311; notes: hold limit; no raise due to over funds; season peak room preserved | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -61 a week / last year's rise over the same weeks 189 / purchase lot 311, rated green: ra; funds: desk exposure would be 76451, limit 69509; cut to 7000 |

### Week 11

Funds 69,509, unallocated -5,631 at the opening. Limits proposed by: models.

- Visit B10 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B01 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 6,157 | held 6,261 | Steady coffee exporter with high utilization and no weeks over limit; no raise due to over funds but keep room for season peak. | statement: steady drawn growth from 5807 to 6121 over weeks; features: util 0.98, weeks_over_limit 0, drawn_only_up true; visit: washing station ready, contract in office, buyer confirmation pending | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 45 a week / last year's rise over the same weeks 0 / purchase lot 2055, rated amber: rais; move_size: asked 9034 is more than 25% from 6261; cut to 7826; funds: desk exposure would be 75403, limit 69509; cut to 6261 |
| B04 Coffee export | 3,618 | held 5,009 | Green risk with signed contract and buyer advance; steady receipts; no raise due to over funds; security needed early due to weak financials. | statement: drawn steady around 3336 to 3588; visit: contract and buyer advance confirmed; features: util 0.72, weeks_over_limit 0 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 0 / purchase lot 2080, rated green: rais; move_size: asked 6268 is more than 25% from 5009; cut to 6261; funds: desk exposure would be 75090, limit 69509; cut to 5009 |
| B06 Civil works supplies | 689 | 5,206 → 3,904 | Amber risk with bureau-approved certificates; low utilization; hold limit due to over funds; no raise. | statement: drawn dropped from 9256 to 862 recently; features: util 0.13, bureau certificates approved; notes: hold limit; bureau certificates support carry | free_funds: raises need 7103 but only -5631 is free: unused room trimmed 5206 -> 758 (uses 13%); move_size: asked 758 is more than 25% from 5206; cut to 3904 |
| B07 School supplies | 4,910 | held 4,910 | Amber risk with steady utilization and no new spend; trimmed unused limit due to low utilization; no raise. | statement: drawn increased from 1514 to 5417 steadily; features: util 1.0, weeks_over_limit 0; notes: trimmed unused limit due to low utilization | feed_need: suppliers waiting 95.0 / weeks over limit 0.0 / drawn growing 442 a week / last year's rise over the same weeks 0 / purchase lot 0, rated green: raise; move_size: asked 6966 is more than 25% from 4910; cut to 6138; funds: desk exposure would be 75066, limit 69509; cut to 4910 |
| B09 Metal works | 5,516 | held 5,516 | Amber risk with falling receipts and stopped job; no security held; hold limit steady and ask for security early. | statement: drawn steady at 5144 to 5516; features: weeks_over_limit 0, suppliers_waiting 421; notes: ask for security due to ongoing trouble | feed_need: suppliers waiting 421.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; group_cap: group Desta family would be 18736, limit 17968; cut to 5763; funds: desk exposure would be 74085, limit 69509; cut to 5516 |

### Week 12

Funds 69,509, unallocated -4,329 at the opening. Limits proposed by: models.

- Visit B07 (School supplies): "Shop calm. The owner talks about the new school term."
- Visit B09 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 6,210 | held 6,261 | Steady coffee exporter with strong utilization and receipts growth; no raise due to desk over funds and amber risk band. | Statement: steady drawn growth from 5848 to 6157 over weeks; Features: utilization 0.99, drawn growth 47%, weeks over limit 0; Notes: amber risk; season peak room preserved; no raise due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 47 a week / last year's rise over the same weeks 0 / purchase lot 2055, rated amber: rais; move_size: asked 9092 is more than 25% from 6261; cut to 7826; funds: desk exposure would be 73618, limit 69509; cut to 6261 |
| B04 Coffee export | 3,650 | held 5,009 | Green risk with signed contract and buyer advance; hold limit steady and ask for security early due to weak financials. | Statement: steady drawn growth from 3372 to 3618; Features: green risk band, lot 2080, contract and buyer advance confirmed; Notes: hold limit; security needed early; contract and buyer advance present | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 0 / purchase lot 2080, rated green: rais; move_size: asked 6304 is more than 25% from 5009; cut to 6261; funds: desk exposure would be 73305, limit 69509; cut to 5009 |
| B06 Civil works supplies | 505 | 3,904 → 2,928 | Amber risk with approved bureau certificates; hold limit steady; no raise due to over funds. | Statement: drawn declined from 6854 to 689; Features: amber risk band, bureau certificates approved; Notes: hold limit; bureau certificates support carry; no raise due to over funds | free_funds: raises need 5170 but only -4329 is free: unused room trimmed 3904 -> 556 (uses 13%); move_size: asked 556 is more than 25% from 3904; cut to 2928 |
| B07 School supplies | 3,728 | 4,910 → 4,101 | Amber risk with low utilization and no new spend; trimmed unused limit; no raise. | Features: utilization 0.76, drawn 3728, limit 4910; Notes: trimmed unused limit due to low utilization and no new spend | keep_fed: asked 4000 is under what it will need 4101 (drawn 3728 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o |
| B09 Metal works | 5,516 | held 5,516 | Amber risk with falling receipts and stopped job; hold limit steady and ask for security early. | Statement: drawn steady at 5516; Features: amber risk band, suppliers waiting 447; Notes: ask for security early; hold limit steady | feed_need: suppliers waiting 447.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; group_cap: group Desta family would be 18765, limit 17968; cut to 5763; funds: desk exposure would be 72300, limit 69509; cut to 5516 |

### Week 13

Funds 69,509, unallocated -2,544 at the opening. Limits proposed by: models.

- Visit B06 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B04 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 4,341 | held 6,261 | Amber risk with steady receipts and no over-limit weeks; no raise due to desk over funds and season peak room preserved. | statement: steady coffee export receipts w5-w12, drawn rising slightly; features: util 0.69, weeks_over_limit 0, drawn_only_up true; notes: amber risk; no raise due to over funds; season peak room preserved | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -432 a week / last year's rise over the same weeks 0 / purchase lot 2055, rated amber: ra; funds: desk exposure would be 71071, limit 69509; cut to 6261 |
| B04 Coffee export | 3,683 | held 5,009 | Green risk with signed contract and buyer advance; steady receipts; no raise due to over funds; security needed early. | statement: steady receipts w5-w12, drawn rising slightly; features: lot 2080, contract and buyer advance confirmed; notes: green risk; contract and buyer advance; hold limit; security needed early | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 31 a week / last year's rise over the same weeks 0 / purchase lot 2080, rated green: rais; move_size: asked 6340 is more than 25% from 5009; cut to 6261; funds: desk exposure would be 71548, limit 69509; cut to 5009 |
| B06 Civil works supplies | 353 | 2,928 → 2,196 | Amber risk with bureau-approved certificates; low utilization; hold limit; no raise due to over funds. | statement: bureau payments seen w8-w12, drawn declining; features: util 0.12, bureau certificates approved; notes: amber risk; bureau certificates; hold limit; no raise due to over funds | free_funds: raises need 5702 but only -2544 is free: unused room trimmed 2928 -> 389 (uses 12%); move_size: asked 389 is more than 25% from 2928; cut to 2196 |
| B07 School supplies | 2,490 | 4,101 → 3,076 | Amber risk with steady business; trimmed unused limit due to over funds; no raise. | statement: steady receipts w5-w12, drawn declining; features: util 0.61, weeks_over_limit 0; notes: amber risk; trimmed unused limit; no raise | free_funds: raises need 5702 but only -5 is free: unused room trimmed 4101 -> 2739 (uses 61%); move_size: asked 2739 is more than 25% from 4101; cut to 3076 |
| B09 Metal works | 5,516 | held 5,516 | Amber risk with falling receipts and stopped job; no security held; hold limit and ask for security early. | statement: drawn stable at 5516, some jobs stopped; features: credit_falls_in_a_row 2, suppliers_waiting 456; notes: amber risk; hold limit; ask for security early | feed_need: suppliers waiting 456.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; group_cap: group Desta family would be 18775, limit 17968; cut to 5763; funds: desk exposure would be 70543, limit 69509; cut to 5516 |
| B10 Edible oil | 6,899 | held 7,000 | Amber risk with strong season peak and steady business; no raise due to over funds; hold limit to preserve season room. | statement: drawn rising w5-w12, strong season peak; features: season_peak 609, lot 311; notes: amber risk; stable business; hold limit; season peak room preserved | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 183 a week / last year's rise over the same weeks 287 / purchase lot 311, rated amber: ra; move_size: asked 9542 is more than 25% from 7000; cut to 8750; funds: desk exposure would be 72046, limit 69509; cut to 7000 |
