# P08: v6 security only on warning signs, approved certificates protected

- **Run:** [01a2ceef-0cd2-721b-929b-4114ad46a3b8](https://simhours.10academy.org/play/runs/01a2ceef-0cd2-721b-929b-4114ad46a3b8) (practice)
- **Version that played:** commit `ae94ab7`
- **Score:** 0
- **Who proposed the limits:** models, every week
- **Stopped trading by the valuation:** Civil works supplies B02 (week 8), Building materials B05 (week 8), General wholesale B06 (week 8), Steel and cement wholesale B07 (week 8)
- **Book value, our estimate:** -9,326 thousand birr (method in `desk/report.py`; not the grader's figure)

**Changed before this run**
- Red freeze and early security only for borrowers with a warning sign; red on the statement alone is held (no raise, no cut under need)
- Approved certificates protect a civil-works borrower until the bureau pays
- Borrower files kept word for word; first visits go to the largest exposures
- Refused token: fresh sessions for up to 5.5 minutes

**What it taught**
- Best run so far: 4 stopped, all in week 8 (the two failing wholesalers, the civil works borrower with the uncountersigned certificate, building materials); 6 survived
- Both wholesalers were seen in week 2, frozen at drawn and asked for security at once; they did not leave, but security was registered 6 weeks before the stop
- The approved-certificates borrower (B03) was carried and repaid in full once the bureau paid; the seasonal borrower survived
- Free funds were negative from week 2 to 13: the staged raise for building materials and room for coffee lots never went through
- Week 1 lost: fresh sessions were refused for 5.5 minutes, then the week-2 tick worked at once; every failed week 1 followed opening the desk during start_session

## Borrowers

| Borrower | Business | Opening limit | Highest limit | Highest drawn | Limit wk 13 | Security asked | Result |
|---|---|---|---|---|---|---|---|
| B01 Getachew Trading | Edible oil | 6,008 | 6,141 | 6,102 | 6,062 | no | trading |
| B02 Lemlem PLC | Civil works supplies | 7,296 | 7,296 | 9,840 | 6,613 | week 6 | stopped week 8 |
| B03 Rahel PLC | Civil works supplies | 7,296 | 7,296 | 8,360 | 2,308 | no | trading |
| B04 Yonas PLC | Metal works | 6,008 | 6,008 | 5,805 | 6,008 | no | trading |
| B05 Desta Enterprise | Building materials | 7,940 | 7,940 | 11,736 | 7,940 | no | stopped week 8 |
| B06 Selam and Partners | General wholesale | 8,798 | 8,798 | 9,729 | 8,188 | week 2 | stopped week 8 |
| B07 Haile Brothers | Steel and cement wholesale | 8,154 | 8,154 | 10,305 | 6,869 | week 2 | stopped week 8 |
| B08 Mulu Business | Coffee export | 4,935 | 4,935 | 3,644 | 4,935 | no | trading |
| B09 Tesfaye Enterprise | Coffee export | 4,935 | 4,935 | 3,648 | 4,935 | no | trading |
| B10 Genet PLC | School supplies | 6,438 | 6,438 | 5,410 | 4,779 | no | trading |

## Outlooks beside what happened

| Borrower | Business | Week 2 | Week 6 | Week 10 | What happened |
|---|---|---|---|---|---|
| B01 | Edible oil | 5% | 10% | 10% | still trading |
| B02 | Civil works supplies | 40% | 60% | 60% | stopped week 8 |
| B03 | Civil works supplies | 25% | 25% | 25% | still trading |
| B04 | Metal works | 30% | 30% | 30% | still trading |
| B05 | Building materials | 35% | 35% | 35% | stopped week 8 |
| B06 | General wholesale | 25% | 25% | 25% | stopped week 8 |
| B07 | Steel and cement wholesale | 30% | 30% | 30% | stopped week 8 |
| B08 | Coffee export | 10% | 10% | 10% | still trading |
| B09 | Coffee export | 20% | 20% | 20% | still trading |
| B10 | School supplies | 15% | 15% | 15% | still trading |

Brier score (0 is perfect, 0.25 is a coin toss): week 2: 0.206, week 6: 0.187, week 10: 0.187.

## Decisions, week by week

Limits the desk changed or tried to change, visits and security. Borrowers not listed were held at their limit. Every decision, held ones included, is in `desk.jsonl`.

### Week 2

Funds 64,756, unallocated -3,052 at the opening. Limits proposed by: models.

- Visit B06 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."
- Visit B07 (Steel and cement wholesale): "Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. Two of the four tills are closed."

- Security registered: B07 (Steel and cement wholesale)
- Security registered: B06 (General wholesale)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Edible oil | 5,445 | held 6,008 | Utilization high at 91%, steady receipts, no weeks over limit, code risk green; no raise due to over_funds. | statement: steady weekly receipts ~1800-1900, drawn stable ~1600; features: util 0.91, weeks_over_limit 0, code_risk_band green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 77 / purchase lot 311, rated green: raise; funds: desk exposure would be 65516, limit 64756; cut to 6008 |
| B02 Civil works supplies | 6,032 | held 7,296 | Receipts fell sharply for 3+ weeks, drawn stable but high; no security held; asks for more until main customer pays. | Receipts fell from 1194 to 505 over 6 weeks; Drawn stable around 6032; No security held | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 9991; asked 6032 -> 7296 |
| B03 Civil works supplies | 5,621 | held 7,296 | Amber risk band, utilization moderate at 77%, no new spend, no raise due to over_funds. | statement: drawn stable ~1300, credits_change -0.03, credit_falls_in_a_row 3; features: code_risk_band amber, util 0.77 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 3057 / purchase lot 0, rated amber: raise; move_size: asked 9546 is more than 25% from 7296; cut to 9120; funds: desk exposure would be 66931, limit 64756; cut to 7296 |
| B05 Building materials | 7,322 | held 7,940 | Amber risk, utilization 92%, credit falls 8 weeks, staged request for more funds; no raise due to over_funds. | statement: drawn ~1350 stable, credits_change -0.09, credit_falls_in_a_row 8; features: staged_request true, code_risk_band amber | staged_request: asks 11588 to reach new buyers: step 10% of the extra (first tenth): 7940 -> 8305; funds: desk exposure would be 65472, limit 64756; cut to 7940 |
| B06 General wholesale | 8,188 | 8,798 → 8,188 | Limit equals drawn; receipts stable; visit found fewer cartons than stock list; no security held. | Drawn 8188 equals limit 8798; Receipts stable around 1550; Visit: Shop open and tidy but fewer cartons than stock list | red_freeze: rated red (week 2: Shop open and tidy. Fewer cartons than the stock list.): no new money, limit 8798 -> drawn 8188; the room goes back to the desk |
| B07 Steel and cement wholesale | 6,869 | 8,154 → 6,869 | Limit above drawn; receipts stable; visit found two tills closed indicating credit risk; no security held. | Limit 8154 above drawn 6869; Receipts stable around 3200-3300; Visit: Yard full; two of four tills closed (credit risk) | – |
| B08 Coffee export | 3,247 | held 4,935 | Green risk band, utilization 66%, coffee export with season peak and lot size; no raise due to over_funds. | statement: steady receipts ~160, drawn ~180; features: code_risk_band green, season_peak 10138, lot 2045 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 10039 / purchase lot 2045, rated green: r; move_size: asked 16865 is more than 25% from 4935; cut to 6169; funds: desk exposure would be 66341, limit 64756; cut to 4935 |
| B09 Coffee export | 3,253 | held 4,935 | Green risk band but loss last year and late payments; no raise due to over_funds. | statement: drawn ~180, credits_change 3.04, credit_falls_in_a_row 1; features: code_risk_band green, season_peak 9893 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 9861 / purchase lot 2023, rated green: ra; move_size: asked 16651 is more than 25% from 4935; cut to 6169; funds: desk exposure would be 66341, limit 64756; cut to 4935 |
| B10 School supplies | 1,428 | 6,438 → 5,632 | Amber risk band, low utilization 22%, no new spend, no request; hold limit. | statement: drawn ~1160 stable, credits_change -0.01, credit_falls_in_a_row 4; features: code_risk_band amber, util 0.22 | free_funds: raises need 26670 but only -3052 is free: unused room trimmed 6438 -> 5632 (uses 22%) |

### Week 3

Funds 64,756, unallocated -351 at the opening. Limits proposed by: models.

- Visit B05 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B02 (Civil works supplies): "Yard full. The owner shows certificates. The last one isn't countersigned."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Edible oil | 5,778 | 6,008 → 6,141 | Healthy edible oil trader with high utilization and growing drawn; no raise due to desk funds limit and over_funds true. | statement: steady receipts ~1800-1900 weekly, drawn ~2100 weekly; features: utilization 0.96, drawn growth 333, weeks_over_limit 0 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 333 a week / last year's rise over the same weeks 34 / purchase lot 311, rated green: rai; funds: desk exposure would be 65351, limit 64756; cut to 6141 |
| B02 Civil works supplies | 6,812 | 7,296 → 6,812 | Receipts have fallen 15%+ for 4 weeks, drawn rising, yard full but last certificate not countersigned; cut limit to drawn and continue harsh steps. | 4 weeks receipts down 15%+; Drawn growth +780; Visit w3: Yard full, last certificate not countersigned | – |
| B03 Civil works supplies | 6,190 | held 7,296 | Stable civil works supplier with green risk band and steady receipts; hold limit due to desk funds limit and over_funds. | statement: receipts stable ~1400 weekly, drawn ~1300 weekly; features: utilization 0.85, credit_falls_in_a_row 0, code_risk_band green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 569 a week / last year's rise over the same weeks 2452 / purchase lot 0, rated green: rai; move_size: asked 9507 is more than 25% from 7296; cut to 9120; funds: desk exposure would be 66580, limit 64756; cut to 7296 |
| B05 Building materials | 7,930 | held 7,940 | Amber risk with staged request; security needed early due to exposure and signs; no raise allowed due to over_funds. | statement: receipts declining from 1037 to 807, drawn steady ~1350; features: credit_falls_in_a_row 9, staged_request true, code_risk_band amber | staged_request: asks 11588 to reach new buyers: step 35% of the extra (account shows new spending or it is short): 794 -> 9217; funds: desk exposure would be 66033, limit 64756; cut to 7940 |
| B08 Coffee export | 3,293 | held 4,935 | Amber risk band coffee exporter with season peak; hold limit due to season and over_funds. | statement: receipts ~150-160, drawn ~180 weekly; features: utilization 0.67, season_peak 8101, code_risk_band amber | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 46 a week / last year's rise over the same weeks 8021 / purchase lot 2045, rated amber: r; move_size: asked 14695 is more than 25% from 4935; cut to 6169; funds: desk exposure would be 65990, limit 64756; cut to 4935 |
| B09 Coffee export | 3,287 | held 4,935 | Receipts down sharply, past loss, no security; hold limit at drawn and request security. | Credit falls 76% over 2 weeks; Past loss 1.1m, equity thin; No security held | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 14574; asked 3287 -> 4935 |
| B10 School supplies | 1,493 | held 5,632 | Amber risk band school supplies with low utilization and no request; hold limit due to no request and over_funds. | statement: receipts ~1100-1150, drawn ~1160 weekly; features: utilization 0.27, credit_falls_in_a_row 5, code_risk_band amber | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 65 a week / last year's rise over the same weeks 3892 / purchase lot 0, rated amber: rais; funds: desk exposure would be 65048, limit 64756; cut to 5632 |

### Week 4

Funds 64,756, unallocated 0 at the opening. Limits proposed by: models.

- Visit B03 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B01 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Edible oil | 6,102 | held 6,141 | Healthy edible oil trader with stable receipts and utilization near 99%, no raise due to desk funds limit. | statement: steady weekly receipts ~1800-1900, drawn near limit 6102, utilization 0.99; visit: presses at full capacity, new import contracts arriving next month | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 328 a week / last year's rise over the same weeks 28 / purchase lot 311, rated green: rai; funds: desk exposure would be 65701, limit 64756; cut to 6141 |
| B02 Civil works supplies | 6,812 | held 6,812 | Receipts falling 5 weeks in a row, drawn rising sharply, visit found yard full but certificates incomplete; cut limit 20% below drawn to reduce risk. | 5 weeks credit falls in a row; Drawn growth 390%; Visit w3: Yard full, last certificate not countersigned | harsh_budget: 2 harsh steps already in 4 weeks; 5449 softened to 6812 (each extra one trims the desk's funds 1.5%) |
| B03 Civil works supplies | 6,776 | held 7,296 | Green risk with stable receipts and utilization 93%, no raise due to desk funds limit. | statement: receipts stable ~650-700, drawn 6776, utilization 0.93; visit: yard full with approved certificates | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 578 a week / last year's rise over the same weeks 1849 / purchase lot 0, rated green: rai; move_size: asked 9488 is more than 25% from 7296; cut to 9120; funds: desk exposure would be 66580, limit 64756; cut to 7296 |
| B05 Building materials | 7,940 | held 7,940 | Amber risk with staged request; no raise due to desk funds limit; security registration advised early. | statement: receipts declining from 978 to 754, drawn 7940, utilization 1.0; features: credit_falls_in_a_row 10, suppliers_waiting 622, staged_request true | staged_request: asks 11588 to reach new buyers: step 60% of the extra (account shows new spending or it is short): 7940 -> 10129; move_size: asked 10129 is more than 25% from 7940; cut to 9925; funds: desk exposure would be 66741, limit 64756; cut to 7940 |
| B08 Coffee export | 3,324 | held 4,935 | Green risk coffee exporter with season peak and stable receipts; hold limit due to desk funds limit. | statement: receipts ~160, drawn 3324, utilization 0.67; features: season_peak 6157, lot 2045 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 38 a week / last year's rise over the same weeks 6097 / purchase lot 2045, rated green: r; move_size: asked 12613 is more than 25% from 4935; cut to 6169; funds: desk exposure would be 65990, limit 64756; cut to 4935 |
| B10 School supplies | 1,569 | held 5,632 | Amber risk school supplies with low utilization and steady receipts; hold limit. | statement: receipts ~1140, drawn 1569, utilization 0.28; features: credit_falls_in_a_row 6, no suppliers waiting | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 70 a week / last year's rise over the same weeks 4068 / purchase lot 0, rated amber: rais; funds: desk exposure would be 65325, limit 64756; cut to 5632 |

### Week 5

Funds 64,756, unallocated -2,202 at the opening. Limits proposed by: models.

- Visit B04 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B10 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 7,506 | held 6,812 | Receipts have fallen steadily for 6 weeks, drawn rising sharply, and visit found incomplete certificates; cut limit below drawn to reduce loss. | 6 weeks of receipt decline (-0.01 credits_change, 6 credit_falls_in_a_row); Drawn growth 491.33, weeks pinned 2; Visit w3: Yard full, certificates incomplete | harsh_budget: 2 harsh steps already in 4 weeks; 6000 softened to 6812 (each extra one trims the desk's funds 1.5%) |
| B03 Civil works supplies | 7,296 | held 7,296 | Amber risk with bureau-approved certificates; stable receipts and utilization; hold limit due to funds. | statement: drawn 7296, stable receipts ~660-700; notes: stable, hold limit due to funds; features: season_peak 1229, suppliers_waiting 85 | feed_need: suppliers waiting 85.0 / weeks over limit 0.0 / drawn growing 558 a week / last year's rise over the same weeks 1229 / purchase lot 0, rated amber: ra; move_size: asked 9471 is more than 25% from 7296; cut to 9120; funds: desk exposure would be 68782, limit 64756; cut to 7296 |
| B05 Building materials | 8,522 | held 7,940 | Amber risk with staged request; limit held due to desk over funds; security needed early. | statement: drawn 8522, utilization 1.07, credit falls 11 weeks in a row; notes: staged request, security needed; features: weeks_over_limit 1, suppliers_waiting 952 | staged_request: asks 11588 to reach new buyers: step 85% of the extra (account shows new spending or it is short): 7940 -> 11041; move_size: asked 11041 is more than 25% from 7940; cut to 9925; funds: desk exposure would be 68361, limit 64756; cut to 8522; desk: the desk refused: over_the_desk_funds |
| B08 Coffee export | 3,356 | held 4,935 | Green risk coffee exporter with season peak; no raise due to desk over funds. | statement: drawn 3356, utilization 0.68, stable receipts; notes: coffee exporter with season peak; hold limit; features: season_peak 4144, lot 2045 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 36 a week / last year's rise over the same weeks 4121 / purchase lot 2045, rated green: r; move_size: asked 10475 is more than 25% from 4935; cut to 6169; funds: desk exposure would be 68192, limit 64756; cut to 4935 |
| B09 Coffee export | 3,361 | held 4,935 | Green risk coffee exporter with past loss; security advised; hold limit due to desk funds. | statement: drawn 3361, utilization 0.68, stable receipts; notes: security advised due to past loss; hold limit; features: season_peak 3892, lot 2023 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 36 a week / last year's rise over the same weeks 3892 / purchase lot 2023, rated green: r; move_size: asked 10204 is more than 25% from 4935; cut to 6169; funds: desk exposure would be 68192, limit 64756; cut to 4935 |
| B10 School supplies | 1,625 | held 5,632 | Green risk school supplies with low utilization and steady receipts; hold limit. | statement: drawn 1625, utilization 0.29, steady receipts ~1140-1160; notes: steady, low utilization; hold limit; visit: shop calm, preparing for new school term | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 66 a week / last year's rise over the same weeks 4048 / purchase lot 0, rated green: rais; funds: desk exposure would be 67567, limit 64756; cut to 5632 |

### Week 6

Funds 64,756, unallocated -4,940 at the opening. Limits proposed by: models.

- Visit B09 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B08 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

- Security registered: B02 (Civil works supplies)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 8,266 | 6,812 → 6,613 | Receipts have fallen steadily for 7 weeks, drawn rising, certificates incomplete; cut limit 20% below drawn and request security. | 7 weeks credit falls in a row; Drawn rising from 6812 to 8266; Visit week 3: Yard full, certificates incomplete | – |
| B03 Civil works supplies | 7,296 | held 7,296 | Amber risk but bureau certificates approved; carry at drawn limit until bureau pays; no raise due to funds. | statement: stable receipts ~660-700, drawn steady at 7296; features: code_risk_band amber, suppliers_waiting 707, bureau certificates approved | feed_need: suppliers waiting 707.0 / weeks over limit 0.0 / drawn growing 419 a week / last year's rise over the same weeks 623 / purchase lot 0, rated amber: ra; move_size: asked 9489 is more than 25% from 7296; cut to 9120; funds: desk exposure would be 70667, limit 64756; cut to 7296 |
| B05 Building materials | 9,402 | held 7,940 | Amber risk with staged request; security needed but no raise due to desk funds limit. | statement: drawn ~7300-7940, utilization 1.18, credit falls 12 weeks in a row; features: weeks_over_limit 2, suppliers_waiting 952, staged_request true, code_risk_band amber | staged_request: asks 11588 to reach new buyers: step 110% of the extra (account shows new spending or it is short): 7940 -> 11588; move_size: asked 11588 is more than 25% from 7940; cut to 9925; funds: desk exposure would be 69366, limit 64756; cut to 9402; desk: the desk refused: over_the_desk_funds |
| B08 Coffee export | 3,391 | held 4,935 | Green risk coffee exporter with season peak and contract in place; hold limit due to desk funds limit. | statement: drawn ~3300-3350, utilization 0.69, lot 2045; features: season_peak 2075, code_risk_band green, contract and washing station ready | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 36 a week / last year's rise over the same weeks 2075 / purchase lot 2045, rated green: r; move_size: asked 8263 is more than 25% from 4935; cut to 6169; funds: desk exposure would be 70077, limit 64756; cut to 4935 |
| B09 Coffee export | 3,400 | held 4,935 | Green risk coffee exporter with buyer's advance confirmed; security advised; hold limit. | statement: drawn ~3250-3360, utilization 0.69, lot 2023; features: season_peak 1977, code_risk_band green, contract and buyer's advance confirmed | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 37 a week / last year's rise over the same weeks 1977 / purchase lot 2023, rated green: r; move_size: asked 8141 is more than 25% from 4935; cut to 6169; funds: desk exposure would be 70077, limit 64756; cut to 4935 |
| B10 School supplies | 1,625 | 5,632 → 4,779 | Green risk school supplies with low utilization and steady receipts; no request; hold limit. | statement: drawn ~1400-1600, utilization 0.29; features: code_risk_band green, weeks_over_limit 0 | free_funds: raises need 12375 but only -4940 is free: unused room trimmed 5632 -> 4779 (uses 29%) |

### Week 7

Funds 64,756, unallocated -7,223 at the opening. Limits proposed by: models.

- Visit B05 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B03 (Civil works supplies): "Yard full. The owner shows approved certificates."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Edible oil | 5,507 | held 6,141 | Good utilization (90%) and stable receipts; no raise due to desk over funds. | statement: steady receipts ~1800 weekly, drawn stable ~5500; features: util 0.9, weeks_over_limit 0, season_peak 664 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -68 a week / last year's rise over the same weeks 32 / purchase lot 311, rated green: rai; funds: desk exposure would be 72274, limit 64756; cut to 6141 |
| B03 Civil works supplies | 7,750 | held 7,296 | Amber risk but bureau certificates approved; carry at drawn until bureau pays; no raise due to funds. | statement: drawn stable at 7296, weeks_over_limit 1, suppliers_waiting 875; visit: yard full with approved certificates; code_risk_band: amber | feed_need: suppliers waiting 875.0 / weeks over limit 1.0 / drawn growing 390 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 9488 is more than 25% from 7296; cut to 9120; funds: desk exposure would be 73349, limit 64756; cut to 7750; desk: the desk refused: over_the_desk_funds |
| B05 Building materials | 10,181 | held 7,940 | Amber risk with staged request; security needed but no raise due to desk over funds. | statement: drawn 10181, weeks_over_limit 3, suppliers_waiting 952; features: staged_request true, credit_falls_in_a_row 13; code_risk_band: amber | staged_request: asks 11588 to reach new buyers: step 135% of the extra (account shows new spending or it is short): 7940 -> 11588; feed_need: suppliers waiting 952.0 / weeks over limit 3.0 / drawn growing 563 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 12247 is more than 25% from 7940; cut to 9925; desk: the desk refused: over_the_desk_funds |
| B08 Coffee export | 3,427 | held 4,935 | Green risk with season peak and contract pending; no raise due to desk funds. | statement: drawn 3427, util 0.69, lot 2045; visit: washing station ready; contract in office; code_risk_band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 99 / purchase lot 2045, rated green: rai; funds: desk exposure would be 73173, limit 64756; cut to 4935 |
| B09 Coffee export | 3,440 | held 4,935 | Green risk with signed contract and buyer advance; security advised; hold limit. | statement: drawn 3440, util 0.7, lot 2023; visit: washing station ready; contract and buyer advance in office; code_risk_band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 38 a week / last year's rise over the same weeks 32 / purchase lot 2023, rated green: rai; funds: desk exposure would be 73089, limit 64756; cut to 4935 |
| B10 School supplies | 3,144 | held 4,779 | Amber risk with low utilization and steady receipts; no request; hold limit. | statement: drawn 3144, util 0.66, credit_falls_in_a_row 2; code_risk_band: amber; features: weeks_over_limit 0, suppliers_waiting 0 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 413 a week / last year's rise over the same weeks 1281 / purchase lot 0, rated amber: rai; funds: desk exposure would be 72068, limit 64756; cut to 4779 |

### Week 8

Funds 64,756, unallocated -10,016 at the opening. Limits proposed by: models.

- Visit B01 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B04 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Edible oil | 5,910 | held 6,141 | Healthy utilization (96%) and stable receipts; no raise due to desk over funds and max move limit. | statement: steady receipts ~1800 weekly, drawn stable ~5900; features: util 0.96, weeks_over_limit 0, swing 0.21, season_peak 702; notes: stable edible oil, no raise due to funds limit | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -48 a week / last year's rise over the same weeks 93 / purchase lot 311, rated green: rai; funds: desk exposure would be 75577, limit 64756; cut to 6141 |
| B03 Civil works supplies | 8,360 | held 7,296 | Amber risk; bureau certificates approved; carry at drawn; no raise due to desk funds limit. | statement: drawn 7296, weeks_over_limit 2; features: code_risk_band amber, bureau certificates approved; notes: carry until bureau pays; hold limit due to funds | feed_need: suppliers waiting 875.0 / weeks over limit 2.0 / drawn growing 396 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 10159 is more than 25% from 7296; cut to 9120; funds: desk exposure would be 75532, limit 64756; cut to 8360; desk: the desk refused: over_the_desk_funds |
| B05 Building materials | 10,959 | held 7,940 | Amber risk with staged request; security needed but no raise due to desk over funds. | statement: drawn 10959, weeks_over_limit 4; features: credit_falls_in_a_row 14, staged_request true, code_risk_band amber; notes: staged request; security needed; hold limit due to funds | staged_request: asks 11588 to reach new buyers: step 160% of the extra (account shows new spending or it is short): 7940 -> 11588; feed_need: suppliers waiting 952.0 / weeks over limit 4.0 / drawn growing 755 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 13103 is more than 25% from 7940; cut to 9925; desk: the desk refused: over_the_desk_funds |
| B08 Coffee export | 3,464 | held 4,935 | Amber risk; coffee export with season peak; no raise due to desk over funds; security advised. | statement: drawn 3464, utilization 0.7; features: code_risk_band amber, season_peak 80; notes: coffee exporter; contract pending; hold limit | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 35 a week / last year's rise over the same weeks 80 / purchase lot 2045, rated amber: rai; funds: desk exposure would be 75985, limit 64756; cut to 4935 |
| B09 Coffee export | 3,466 | held 4,935 | Green risk; signed contract and buyer advance seen; hold limit due to desk over funds; security advised. | statement: drawn 3466, utilization 0.7; features: code_risk_band green, signed contract and buyer advance; notes: coffee exporter; security advised; hold limit | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 36 a week / last year's rise over the same weeks 0 / purchase lot 2023, rated green: rais; funds: desk exposure would be 75875, limit 64756; cut to 4935 |

### Week 9

Funds 64,756, unallocated -11,568 at the opening. Limits proposed by: models.

- Visit B10 (School supplies): "Shop calm. The owner talks about the new school term."
- Visit B09 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B03 Civil works supplies | 4,109 | 7,296 → 5,472 | Amber risk; bureau certificates approved; carry at drawn; no raise due to desk funds. | statement: stable receipts and approved certificates; features: code_risk_band amber, drawn 4109, bureau certificates approved | free_funds: raises need 4397 but only -11568 is free: unused room trimmed 7296 -> 4726 (uses 56%); move_size: asked 4726 is more than 25% from 7296; cut to 5472 |
| B08 Coffee export | 3,504 | held 4,935 | Green risk; coffee export with contract pending; hold limit due to desk funds; security advised. | statement: stable receipts and payments; features: code_risk_band green, lot 2045, season_peak 60 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 37 a week / last year's rise over the same weeks 60 / purchase lot 2045, rated green: rai; move_size: asked 6170 is more than 25% from 4935; cut to 6169; funds: desk exposure would be 75734, limit 64756; cut to 4935 |
| B09 Coffee export | 3,510 | held 4,935 | Green risk; signed contract and buyer's advance confirmed; security advised; hold limit due to funds. | statement: stable receipts and payments; features: code_risk_band green, lot 2023, contract and advance confirmed | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 37 a week / last year's rise over the same weeks 0 / purchase lot 2023, rated green: rais; funds: desk exposure would be 75652, limit 64756; cut to 4935 |
| B10 School supplies | 5,399 | held 4,779 | Amber risk; steady utilization and no request; hold limit due to desk funds. | statement: steady receipts and payments; features: code_risk_band amber, utilization 1.13, drawn 5399 | feed_need: suppliers waiting 772.0 / weeks over limit 1.0 / drawn growing 944 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 6789 is more than 25% from 4779; cut to 5974; funds: desk exposure would be 75075, limit 64756; cut to 5399; desk: the desk refused: over_the_desk_funds |

### Week 10

Funds 64,756, unallocated -9,755 at the opening. Limits proposed by: models.

- Visit B03 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B08 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Edible oil | 4,830 | 6,141 → 6,062 | Limit cut to drawn as receipts stable and business growing with season peak approaching; no harsh step needed. | weeks_pinned: 3 weeks at limit; drawn_growth: -76 (small decline); statement: stable receipts and new import contracts arriving | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 6062; asked 5140 -> 6062 |
| B03 Civil works supplies | 741 | 5,472 → 4,104 | Stable civil works supplier with approved certificates; carry at drawn due to funds limit. | Drawn 741 below limit 5472, no weeks over limit; Approved certificates shown in visits; Code risk band green | free_funds: raises need 4447 but only -9755 is free: unused room trimmed 5472 -> 853 (uses 14%); move_size: asked 853 is more than 25% from 5472; cut to 4104 |
| B08 Coffee export | 3,545 | held 4,935 | Green risk band coffee exporter with contract pending; hold limit due to desk over funds; security advised. | Drawn 3545 below limit 4935; utilization 0.72; Contract and washing station ready; no advance yet; Code risk band green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 38 a week / last year's rise over the same weeks 23 / purchase lot 2045, rated green: rai; move_size: asked 6175 is more than 25% from 4935; cut to 6169; funds: desk exposure would be 74298, limit 64756; cut to 4935 |
| B09 Coffee export | 3,540 | held 4,935 | Green risk band coffee exporter with signed contract and buyer advance; fund lots but no raise allowed due to funds. | Drawn 3540 below limit 4935; utilization 0.72; Contract and buyer advance confirmed; Code risk band green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 35 a week / last year's rise over the same weeks 0 / purchase lot 2023, rated green: rais; funds: desk exposure would be 74249, limit 64756; cut to 4935 |
| B10 School supplies | 5,410 | held 4,779 | Amber risk school supplies with steady trade; hold limit due to desk funds and no request. | Drawn 5410 exceeds limit 4779; weeks_over_limit 2; Credit falls in a row 5, code risk band amber; No new spend or request | feed_need: suppliers waiting 772.0 / weeks over limit 2.0 / drawn growing 946 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 6801 is more than 25% from 4779; cut to 5974; funds: desk exposure would be 73628, limit 64756; cut to 5410; desk: the desk refused: over_the_desk_funds |

### Week 11

Funds 64,756, unallocated -7,677 at the opening. Limits proposed by: models.

- Visit B01 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B04 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Edible oil | 5,109 | held 6,062 | Business stable and growing with season peak approaching; no raise due to desk over funds. | statement: steady receipts and drawn around 5778-6102; features: utilization 0.84, season_peak 690, weeks_over_limit 0 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -100 a week / last year's rise over the same weeks 248 / purchase lot 311, rated green: r; funds: desk exposure would be 71580, limit 64756; cut to 6062 |
| B03 Civil works supplies | 563 | 4,104 → 3,078 | Amber risk; carry until bureau pays; hold limit at drawn due to funds and bureau approval. | statement: bureau approved certificates, drawn dropped to 563; features: protect carry until bureau pays, code_risk_band amber | keep_fed: asked 563 is under what it will need 620 (drawn 563 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut only; move_size: asked 620 is more than 25% from 4104; cut to 3078 |
| B08 Coffee export | 3,572 | held 4,935 | Green risk band; contract pending; security advised; hold limit due to desk over funds. | statement: drawn steady around 3293-3545; features: lot 2045, code_risk_band green, contract pending | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 36 a week / last year's rise over the same weeks 0 / purchase lot 2045, rated green: rais; move_size: asked 6179 is more than 25% from 4935; cut to 6169; funds: desk exposure would be 72641, limit 64756; cut to 4935 |
| B09 Coffee export | 3,570 | held 4,935 | Green risk band; signed contract and buyer's advance confirmed; security advised; hold limit due to desk over funds. | statement: drawn steady around 3287-3540; features: lot 2023, code_risk_band green, contract and advance confirmed | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 0 / purchase lot 2023, rated green: rais; funds: desk exposure would be 72625, limit 64756; cut to 4935 |
| B10 School supplies | 4,779 | held 4,779 | Amber risk band; steady business with no request; hold limit at drawn due to desk over funds. | statement: drawn steady at 4779; features: utilization 1.0, code_risk_band amber, weeks_over_limit 0 | feed_need: suppliers waiting 165.0 / weeks over limit 0.0 / drawn growing 409 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 6788 is more than 25% from 4779; cut to 5974; funds: desk exposure would be 72602, limit 64756; cut to 4779 |

### Week 12

Funds 64,756, unallocated -6,651 at the opening. Limits proposed by: models.

- Visit B10 (School supplies): "Shop calm. The owner talks about the new school term."
- Visit B09 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Edible oil | 5,182 | held 6,062 | Business stable and growing with season peak approaching; no raise due to desk over funds. | statement: steady receipts and drawn around 6100; features: utilization 0.85, season_peak 652, weeks_over_limit 0 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -182 a week / last year's rise over the same weeks 417 / purchase lot 311, rated green: r; funds: desk exposure would be 71077, limit 64756; cut to 6062 |
| B03 Civil works supplies | 418 | 3,078 → 2,308 | Amber risk band; carry until bureau pays; hold limit due to funds and bureau approval. | statement: bureau approved certificates, drawn dropped to 418; features: protect bureau payment, weeks_over_limit 0; code_risk_band: amber | keep_fed: asked 418 is under what it will need 460 (drawn 418 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut only; move_size: asked 460 is more than 25% from 3078; cut to 2308 |
| B04 Metal works | 5,791 | held 6,008 | Amber risk band; stable business with no request; hold limit due to desk over funds. | statement: drawn steady around 5700-5800; features: utilization 0.96, weeks_over_limit 0; code_risk_band: amber | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 51 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised ; group_cap: group Wondimu family would be 18553, limit 17704; cut to 6008 |
| B08 Coffee export | 3,599 | held 4,935 | Green risk band; contract pending; security advised; hold limit due to desk over funds. | statement: drawn steady around 3500; features: utilization 0.73, lot 2045; code_risk_band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 0 / purchase lot 2045, rated green: rais; move_size: asked 6209 is more than 25% from 4935; cut to 6169; funds: desk exposure would be 71871, limit 64756; cut to 4935 |
| B09 Coffee export | 3,616 | held 4,935 | Amber risk band; signed contract and buyer's advance confirmed; security advised; hold limit due to desk over funds. | statement: drawn steady around 3500; features: lot 2023, contract and advance confirmed; code_risk_band: amber | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 38 a week / last year's rise over the same weeks 0 / purchase lot 2023, rated amber: rais; move_size: asked 6203 is more than 25% from 4935; cut to 6169; funds: desk exposure would be 71871, limit 64756; cut to 4935 |

### Week 13

Funds 64,756, unallocated -5,881 at the opening. Limits proposed by: models.

- Visit B03 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B08 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Edible oil | 5,352 | held 6,062 | Receipts stable and growing with season peak approaching; limit cut to drawn to avoid unused capacity. | Weeks 8-11 visits: presses at full capacity, new import contracts arriving next month; Statements weeks 5-11 show steady receipts and controlled drawn amounts; Notes weeks 9-12: hold limit at drawn; business stable and growing | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 6641; asked 5500 -> 6062 |
| B03 Civil works supplies | 231 | 2,308 → 1,731 | Amber risk band; carry until bureau pays; hold limit due to desk over funds and no request. | statement: yard full, approved certificates shown; features: code_risk_band amber, protect bureau certificates | free_funds: raises need 2627 but only -5881 is free: unused room trimmed 2308 -> 266 (uses 10%); move_size: asked 266 is more than 25% from 2308; cut to 1731 |
| B08 Coffee export | 3,644 | held 4,935 | Amber risk band; contract pending without buyer advance; no raise allowed; hold limit. | features: code_risk_band amber, lot 2045, no buyer advance; statement: contract in office but buyer confirmation pending | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 35 a week / last year's rise over the same weeks 0 / purchase lot 2045, rated amber: rais; move_size: asked 6258 is more than 25% from 4935; cut to 6169; funds: desk exposure would be 70099, limit 64756; cut to 4935 |
| B09 Coffee export | 3,648 | held 4,935 | Green risk band; signed contract and buyer advance confirmed; fund lots but no raise allowed due to desk over funds. | features: code_risk_band green, lot 2023, buyer advance confirmed; statement: contract and bank slip of buyer advance in office | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 0 / purchase lot 2023, rated green: rais; move_size: asked 6239 is more than 25% from 4935; cut to 6169; funds: desk exposure would be 70099, limit 64756; cut to 4935 |
| B10 School supplies | 2,441 | 4,779 → 3,584 | Green risk band; steady school supplies with no request; hold limit due to desk over funds. | features: util 0.51, code_risk_band green, no suppliers waiting; statement: drawn stable around 2400-4700 | free_funds: raises need 2627 but only -3839 is free: unused room trimmed 4779 -> 2808 (uses 51%); move_size: asked 2808 is more than 25% from 4779; cut to 3584 |
