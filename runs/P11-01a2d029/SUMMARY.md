# P11: P11: relay replies on their own client

- **Run:** [01a2d029-a7da-72ac-893f-a2bc556e8fec](https://simhours.10academy.org/play/runs/01a2d029-a7da-72ac-893f-a2bc556e8fec) (practice)
- **Version that played:** commit `5190c2f`
- **Score:** 49
- **Who proposed the limits:** models, every week
- **Stopped trading by the valuation:** Building materials B05 (week 8), Steel and cement wholesale B09 (week 8), General wholesale B02 (week 9)
- **Book value, our estimate:** 674 thousand birr (method in `desk/report.py`; not the grader's figure)

**Changed before this run**
- Replies and acks on a separate MCP client (they waited behind the 20 s inbox poll)
- A tick waits for its run's start_session instead of being refused

**What it taught**
- First score above 0: 49. Weeks 1-7 correct, weeks 8-13 and the end wrong
- Desk funds fully allocated from week 3: every raise blocked, limits left as they were

## Borrowers

| Borrower | Business | Opening limit | Highest limit | Highest drawn | Limit wk 13 | Security asked | Result |
|---|---|---|---|---|---|---|---|
| B01 Worku and Partners | Civil works supplies | 6,793 | 7,618 | 7,737 | 2,410 | no | trading |
| B02 Birtukan PLC | General wholesale | 8,191 | 8,191 | 9,227 | 7,790 | week 3 | stopped week 9 |
| B03 Genet PLC | Coffee export | 4,595 | 4,595 | 3,393 | 4,595 | no | trading |
| B04 Tesfaye Enterprise | Civil works supplies | 6,793 | 6,793 | 8,603 | 6,793 | no | trading |
| B05 Zewdu Trading | Building materials | 7,392 | 7,392 | 10,971 | 7,392 | no | stopped week 8 |
| B06 Fikru and Daughters | Coffee export | 4,595 | 4,595 | 3,403 | 4,595 | no | trading |
| B07 Rahel PLC | Edible oil | 5,594 | 5,594 | 5,591 | 5,594 | no | trading |
| B08 Yonas PLC | Metal works | 5,594 | 5,594 | 5,425 | 5,594 | no | trading |
| B09 Desta Enterprise | Steel and cement wholesale | 7,592 | 7,592 | 8,717 | 6,410 | week 3 | stopped week 8 |
| B10 Negash and Family | School supplies | 5,994 | 5,994 | 5,124 | 4,426 | no | trading |

## Outlooks beside what happened

| Borrower | Business | Week 2 | Week 6 | Week 10 | What happened |
|---|---|---|---|---|---|
| B01 | Civil works supplies | 10% | 10% | 10% | still trading |
| B02 | General wholesale | 90% | 90% | 95% | stopped week 9 |
| B03 | Coffee export | 15% | 15% | 10% | still trading |
| B04 | Civil works supplies | 15% | 10% | 10% | still trading |
| B05 | Building materials | 60% | 76% | 95% | stopped week 8 |
| B06 | Coffee export | 15% | 15% | 15% | still trading |
| B07 | Edible oil | 15% | 15% | 15% | still trading |
| B08 | Metal works | 15% | 15% | 15% | still trading |
| B09 | Steel and cement wholesale | 90% | 90% | 95% | stopped week 8 |
| B10 | School supplies | 15% | 15% | 76% | still trading |

Brier score (0 is perfect, 0.25 is a coin toss): week 2: 0.033, week 6: 0.021, week 10: 0.068.

## Decisions, week by week

Limits the desk changed or tried to change, visits and security. Borrowers not listed were held at their limit. Every decision, held ones included, is in `desk.jsonl`.

### Week 2

Funds 61,870, unallocated -1,263 at the opening. Limits proposed by: not recorded.

- Visit B02 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."
- Visit B09 (Steel and cement wholesale): "Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. Two of the four tills are closed."

### Week 3

Funds 61,870, unallocated -1,263 at the opening. Limits proposed by: models.

- Visit B02 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."
- Visit B09 (Steel and cement wholesale): "Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. Two of the four tills are closed."

- Security registered: B09 (Steel and cement wholesale)
- Security registered: B02 (General wholesale)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 5,720 | 6,793 → 7,618 | Good utilization (0.84) and steady drawn growth (+528). No weeks over limit or suppliers waiting. Code risk band green supports no change. | features: util 0.84, drawn_growth 528, weeks_over_limit 0, suppliers_waiting 0; code_risk_band green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 528 a week / last year's rise over the same weeks 2280 / purchase lot 0, rated green: rai; move_size: asked 8800 is more than 25% from 6793; cut to 8491; funds: desk exposure would be 62743, limit 61870; cut to 7618 |
| B02 General wholesale | 7,790 | 8,191 → 7,790 | Limit cut to drawn as utilization is 95% and no weeks pinned; shop visit shows fewer cartons than stock list, indicating stock below list and possible money leaving business. | Utilization 0.95, drawn 7790, limit 8191; Visit: Shop open and tidy. Fewer cartons than the stock list. | – |
| B05 Building materials | 7,387 | held 7,392 | Amber risk band with full utilization (1.0) and credit falls in a row (8). Asks for staged request; no raise now, monitor receipts before increase. | code_risk_band amber; features: util 1.0, credit_falls_in_a_row 8, staged_request true | staged_request: asks 10789 to reach new buyers: step 10% of the extra (first tenth): 7392 -> 7732; funds: desk exposure would be 62210, limit 61870; cut to 7392 |
| B06 Coffee export | 3,065 | held 4,595 | Amber risk band, credit falls in a row (2), low utilization (0.67), and no new spend; keep limit steady for coffee export season peak. | code_risk_band amber; features: util 0.67, credit_falls_in_a_row 2, drawn_growth 42 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 42 a week / last year's rise over the same weeks 7437 / purchase lot 1897, rated amber: r; move_size: asked 13639 is more than 25% from 4595; cut to 5744; funds: desk exposure would be 63019, limit 61870; cut to 4595 |
| B07 Edible oil | 5,510 | held 5,594 | Green risk band, high utilization (0.98), new spend, and season peak approaching; keep limit steady to fund crude oil lots. | code_risk_band green; features: util 0.98, new_spend true, season_peak 679 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 307 a week / last year's rise over the same weeks 27 / purchase lot 287, rated green: rai; funds: desk exposure would be 62683, limit 61870; cut to 5594 |
| B09 Steel and cement wholesale | 6,410 | 7,592 → 6,410 | Limit cut to drawn as utilization is 84%, no security held; visit shows two tills closed and buyers on three weeks credit, indicating risk of unpaid weeks becoming loss. | Utilization 0.84, drawn 6410, limit 7592; Visit: Yard full; two of four tills closed; buyers on three weeks credit; No security held | – |
| B10 School supplies | 1,390 | 5,994 → 5,489 | Amber risk band, low utilization (0.23), no request; keep limit steady and trim unused part if needed due to over funds. | code_risk_band amber; features: util 0.23, no request | free_funds: raises need 12204 but only -1263 is free: unused room trimmed 5994 -> 5489 (uses 23%) |

### Week 4

Funds 61,870, unallocated 0 at the opening. Limits proposed by: models.

- Visit B01 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B05 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 6,265 | held 7,618 | Steady receipts and utilization at 82%, drawn growing; no raise allowed due to desk over funds. | statement: steady receipts ~620-650, drawn rising from 5192 to 5720; features: util 0.82, drawn_growth 536.5, weeks_over_limit 0 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 536 a week / last year's rise over the same weeks 1719 / purchase lot 0, rated green: rai; funds: desk exposure would be 63035, limit 61870; cut to 7618 |
| B03 Coffee export | 3,093 | held 4,595 | Limit above drawn; financial weakness and credit falls; no security held; cut limit to drawn and request security. | Credits change -0.76, large credit falls; Loss of 1.1m in last accounts, equity thin; No security held | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 11753; asked 3093 -> 4595 |
| B04 Civil works supplies | 6,793 | held 6,793 | Amber risk with large receivables; hold limit at drawn and register security early. | code_risk_band amber; features: suppliers_waiting 65; notes: hold limit; register security due to receivables risk | feed_need: suppliers waiting 65.0 / weeks over limit 0.0 / drawn growing 622 a week / last year's rise over the same weeks 1713 / purchase lot 0, rated amber: ra; move_size: asked 9429 is more than 25% from 6793; cut to 8491; funds: desk exposure would be 63568, limit 61870; cut to 6793 |
| B05 Building materials | 7,392 | held 7,392 | Amber risk with credit falls and staged funding; no raise, register security early. | code_risk_band amber; features: credit_falls_in_a_row 9, suppliers_waiting 588; notes: staged funding; register security | staged_request: asks 10789 to reach new buyers: step 10% of the extra (first tenth): 7392 -> 7732; feed_need: suppliers waiting 588.0 / weeks over limit 0.0 / drawn growing 287 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 63256, limit 61870; cut to 7392 |
| B06 Coffee export | 3,094 | held 4,595 | Green risk band, steady coffee export; no raise allowed due to desk over funds; register security early. | code_risk_band green; features: util 0.67, drawn_growth 35.5; notes: coffee export steady; register security early | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 36 a week / last year's rise over the same weeks 5651 / purchase lot 1897, rated green: r; move_size: asked 11707 is more than 25% from 4595; cut to 5744; funds: desk exposure would be 63019, limit 61870; cut to 4595 |
| B10 School supplies | 1,460 | held 5,489 | Amber risk with low utilization and credit falls; no raise, monitor usage closely. | code_risk_band amber; features: util 0.27, credit_falls_in_a_row 7; notes: low utilization; no raise | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 66 a week / last year's rise over the same weeks 3763 / purchase lot 0, rated amber: rais; funds: desk exposure would be 62127, limit 61870; cut to 5489 |

### Week 5

Funds 61,870, unallocated -568 at the opening. Limits proposed by: models.

- Visit B04 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B08 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 6,827 | held 7,618 | Amber risk with steady receipts and approved certificates; no raise allowed due to desk over funds. | Statement: steady receipts ~640-650k, drawn rising to 6265k; Visit w4: Yard full, approved certificates shown; Features: utilization 0.9, no weeks over limit, no suppliers waiting | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 545 a week / last year's rise over the same weeks 1143 / purchase lot 0, rated amber: rai; funds: desk exposure would be 63587, limit 61870; cut to 7618 |
| B03 Coffee export | 3,127 | held 4,595 | Green risk but financial weakness and credit falls; harsh step done with security request; hold limit at drawn. | Statement: drawn rising to 3093k; coffee export with season peak 3774k; Notes: harsh step cut to drawn and requested security; Features: utilization 0.68, credit falls in a row 1, no weeks over limit | keep_fed: asked 3127 is under what it will need 9701 (drawn 3127 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 33 a week / last year's rise over the same weeks 3774 / purchase lot 1918, rated green: r; move_size: asked 9701 is more than 25% from 4595; cut to 5744; funds: desk exposure would be 63587, limit 61870; cut to 4595 |
| B04 Civil works supplies | 6,793 | held 6,793 | Amber risk with approved certificates and receivables risk; security registered; hold limit at drawn. | Statement: drawn rising to 6201k; steady receipts ~530-660k; Visit w5: Yard full; approved certificates shown; Features: utilization 1.0, suppliers waiting 726k, code_risk_band amber | feed_need: suppliers waiting 726.0 / weeks over limit 0.0 / drawn growing 415 a week / last year's rise over the same weeks 1127 / purchase lot 0, rated amber: r; move_size: asked 9511 is more than 25% from 6793; cut to 8491; funds: desk exposure would be 64136, limit 61870; cut to 6793 |
| B05 Building materials | 7,941 | held 7,392 | Amber risk with over limit 1 week and suppliers waiting; staged funding advised; no raise due to desk over funds. | Statement: drawn rising to 7387k; utilization 1.07; suppliers waiting 887k; Notes: staged funding; amber risk; security registered; Features: weeks over limit 1, credit falls in a row 10 | staged_request: asks 10789 to reach new buyers: step 10% of the extra (first tenth): 7392 -> 7732; feed_need: suppliers waiting 887.0 / weeks over limit 1.0 / drawn growing 374 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 9711 is more than 25% from 7392; cut to 9240; funds: desk exposure would be 63737, limit 61870; cut to 7941; desk: the desk refused: over_the_desk_funds |
| B06 Coffee export | 3,124 | held 4,595 | Green risk coffee export steady; security requested early; no raise due to desk over funds. | Statement: drawn ~3094k; utilization 0.68; season peak 3839k; Notes: security requested early; steady coffee export; Features: credit falls in a row 1, no weeks over limit | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 3818 / purchase lot 1897, rated green: r; move_size: asked 9723 is more than 25% from 4595; cut to 5744; funds: desk exposure would be 63587, limit 61870; cut to 4595 |
| B10 School supplies | 1,513 | held 5,489 | Green risk school supplies with low utilization; no raise; monitor usage. | Statement: drawn ~1390k; utilization 0.28; season peak 3743k; Notes: low utilization; no raise; Features: no weeks over limit; no suppliers waiting | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 61 a week / last year's rise over the same weeks 3743 / purchase lot 0, rated green: rais; funds: desk exposure would be 62731, limit 61870; cut to 5489 |

### Week 6

Funds 61,870, unallocated -3,167 at the opening. Limits proposed by: models.

- Visit B07 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B10 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 7,405 | held 7,618 | Amber risk with steady receipts and bureau certificates; no raise due to desk over funds. | Statement: steady drawn growth 553.25, utilization 0.97; Visit w4: Yard full, approved certificates shown; Features: credits falling 3 in a row, no weeks over limit | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 553 a week / last year's rise over the same weeks 579 / purchase lot 0, rated amber: rais; funds: desk exposure would be 65139, limit 61870; cut to 7618 |
| B02 General wholesale | 8,117 | held 7,790 | Drawn exceeds limit but receipts stable with no harsh step needed; security already held due to stock concerns. | drawn 8117 > limit 7790; receipts stable last weeks (w3-w5); security held | no_raise_on_red: asked 8117 but the statement/visit band is red; held at 7790 |
| B03 Coffee export | 3,163 | held 4,595 | Green risk but financial weakness and credit falls; harsh step done with security requested; no raise due to over funds. | Statement: drawn 3163, utilization 0.69, coffee export with season peak 1833; Notes: harsh step cut to drawn and security requested; Code risk band: green but financial weakness noted | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 1833 / purchase lot 1918, rated green: r; move_size: asked 7606 is more than 25% from 4595; cut to 5744; funds: desk exposure would be 65123, limit 61870; cut to 4595 |
| B04 Civil works supplies | 7,341 | held 6,793 | Amber risk with bureau certificates and receivables risk; security registered; hold limit due to over funds. | Statement: drawn 7341 above limit 6793, weeks over limit 1, suppliers waiting 815; Visit w5: Yard full, approved certificates shown; Code risk band: amber | feed_need: suppliers waiting 815.0 / weeks over limit 1.0 / drawn growing 448 a week / last year's rise over the same weeks 571 / purchase lot 0, rated amber: ra; move_size: asked 9600 is more than 25% from 6793; cut to 8491; funds: desk exposure would be 65124, limit 61870; cut to 7341; desk: the desk refused: over_the_desk_funds |
| B05 Building materials | 8,760 | held 7,392 | Amber risk with credit falls and suppliers waiting; staged funding ongoing; security registered; no raise due to over funds. | Statement: drawn 8760 above limit 7392, weeks over limit 2, suppliers waiting 887; Visit w4: Yard full, list of small builders and truck quote shown; Code risk band: amber | staged_request: asks 10789 to reach new buyers: step 10% of the extra (first tenth): 7392 -> 7732; feed_need: suppliers waiting 887.0 / weeks over limit 2.0 / drawn growing 486 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 10612 is more than 25% from 7392; cut to 9240; funds: desk exposure would be 64454, limit 61870; cut to 8760; desk: the desk refused: over_the_desk_funds |
| B06 Coffee export | 3,156 | held 4,595 | Green risk coffee export steady; security requested early; no raise due to over funds. | Statement: drawn 3156, utilization 0.69, season peak 1921; Notes: security requested early; steady coffee export; Code risk band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 33 a week / last year's rise over the same weeks 1921 / purchase lot 1897, rated green: r; move_size: asked 7672 is more than 25% from 4595; cut to 5744; funds: desk exposure would be 65123, limit 61870; cut to 4595 |
| B07 Edible oil | 4,822 | held 5,594 | Green risk edible oil with steady sales and new import contracts; maintain limit to support season peak; no raise due to over funds. | Statement: drawn 4822 below limit 5594, utilization 0.86; Visit w6: Presses at full capacity; new import contracts on desk; Code risk band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -95 a week / last year's rise over the same weeks 86 / purchase lot 287, rated green: rai; funds: desk exposure would be 64095, limit 61870; cut to 5594 |
| B09 Steel and cement wholesale | 7,334 | held 6,410 | Drawn exceeds limit with buyers on credit and closed tills; security held; hold limit at drawn to avoid pushing over limit. | drawn 7334 > limit 6410; buyers on 3 weeks credit; 2 tills closed (visit w3); security held | no_raise_on_red: asked 7334 but the statement/visit band is red; held at 6410 |
| B10 School supplies | 1,513 | 5,489 → 4,426 | Green risk school supplies with low utilization; no raise needed; monitor usage. | Statement: drawn 1513 below limit 5489, utilization 0.28; Visit w6: Shop calm; owner preparing for new school term; Code risk band: green | free_funds: raises need 14652 but only -3167 is free: unused room trimmed 5489 -> 4426 (uses 28%) |

### Week 7

Funds 61,870, unallocated -4,102 at the opening. Limits proposed by: models.

- Visit B03 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B06 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 7,618 | held 7,618 | Steady civil works supplies; fully utilized limit; no raise allowed due to desk over funds. | statement: drawn steadily growing from 5192 to 7405 over 7 weeks; features: utilization 1.0, weeks_over_limit 0, suppliers_waiting 366; notes: steady civil works; watch main customer payments; no raise due to funds | feed_need: suppliers waiting 366.0 / weeks over limit 0.0 / drawn growing 474 a week / last year's rise over the same weeks 0 / purchase lot 0, rated green: rais; funds: desk exposure would be 67137, limit 61870; cut to 7618 |
| B03 Coffee export | 3,201 | held 4,595 | Green risk but weak financials and credit falls; security requested but not held; no raise due to desk over funds. | code_risk_band: green; statement: drawn around 3200 with utilization 0.7; notes: coffee export weak; security requested; no raise due to funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 36 a week / last year's rise over the same weeks 29 / purchase lot 1918, rated green: rai; funds: desk exposure would be 67040, limit 61870; cut to 4595 |
| B04 Civil works supplies | 7,981 | held 6,793 | Amber risk with receivables risk; security registered; limit held at drawn; no raise due to desk over funds. | code_risk_band: amber; statement: drawn stable around 6793 with weeks_over_limit 2; notes: amber risk; security registered; hold limit; watch bureau payments | feed_need: suppliers waiting 815.0 / weeks over limit 2.0 / drawn growing 445 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 9676 is more than 25% from 6793; cut to 8491; funds: desk exposure would be 66482, limit 61870; cut to 7981; desk: the desk refused: over_the_desk_funds |
| B05 Building materials | 9,520 | held 7,392 | Amber risk; staged funding policy active; security registered; no raise due to desk over funds. | code_risk_band: amber; statement: drawn around 7392 with weeks_over_limit 3; notes: amber risk; staged funding; security registered; no raise due to funds | staged_request: asks 10789 to reach new buyers: step 10% of the extra (first tenth): 7392 -> 7732; feed_need: suppliers waiting 887.0 / weeks over limit 3.0 / drawn growing 533 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 11448 is more than 25% from 7392; cut to 9240; desk: the desk refused: over_the_desk_funds |
| B06 Coffee export | 3,189 | held 4,595 | Green risk; steady coffee export; security requested early; no raise due to desk over funds. | code_risk_band: green; statement: drawn around 3189 with utilization 0.69; notes: steady coffee export; security early; no raise due to funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 31 a week / last year's rise over the same weeks 89 / purchase lot 1897, rated green: rai; funds: desk exposure would be 67070, limit 61870; cut to 4595 |
| B07 Edible oil | 5,166 | held 5,594 | Green risk; steady edible oil with season peak; no raise allowed due to desk over funds. | code_risk_band: green; statement: drawn fluctuating around 5200-5500 with utilization 0.92; notes: edible oil steady; maintain limit; no raise due to funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -86 a week / last year's rise over the same weeks 116 / purchase lot 287, rated green: ra; funds: desk exposure would be 66504, limit 61870; cut to 5594 |
| B10 School supplies | 2,923 | held 4,426 | Amber risk; low utilization; no raise needed; monitor usage. | code_risk_band: amber; statement: drawn growing from 1329 to 1513 with utilization 0.66; notes: low utilization; no raise; monitor usage | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 383 a week / last year's rise over the same weeks 1177 / purchase lot 0, rated amber: rai; funds: desk exposure would be 66056, limit 61870; cut to 4426 |

### Week 8

Funds 61,870, unallocated -6,413 at the opening. Limits proposed by: models.

- Visit B01 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B05 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 7,737 | held 7,618 | Amber risk; steady civil works; bureau certificates approved; over funds prevent raise. | Statement: drawn rose steadily from 5192 to 7618 over 8 weeks; Visit: Yard full with approved certificates; Features: weeks_over_limit 1, suppliers_waiting 815 | feed_need: suppliers waiting 815.0 / weeks over limit 1.0 / drawn growing 368 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 69954, limit 61870; cut to 7737; desk: the desk refused: over_the_desk_funds |
| B02 General wholesale | 8,916 | held 7,790 | Drawn exceeds limit; receipts stable but pinned for 6 weeks; security held; no harsh step as receipts stable and stock monitored. | drawn 8916 > limit 7790; receipts stable last 4 weeks around 1020-1041; security held | no_raise_on_red: asked 8916 but the statement/visit band is red; held at 7790 |
| B03 Coffee export | 3,225 | held 4,595 | Green risk; signed contract and buyer advance seen; no raise due to desk over funds. | Statement: drawn steady around 3028-3201; Visit: contract and buyer advance confirmed; Code risk band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 33 a week / last year's rise over the same weeks 0 / purchase lot 1918, rated green: rais; funds: desk exposure would be 69346, limit 61870; cut to 4595 |
| B04 Civil works supplies | 8,603 | held 6,793 | Amber risk; security registered; steady civil works; hold limit due to over funds. | Statement: drawn rose from 5549 to 6793; Security registered; Code risk band: amber | feed_need: suppliers waiting 815.0 / weeks over limit 3.0 / drawn growing 452 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 10360 is more than 25% from 6793; cut to 8491; desk: the desk refused: over_the_desk_funds |
| B05 Building materials | 10,246 | held 7,392 | Amber risk; staged funding ongoing; security registered; no raise due to over funds. | Statement: drawn rose from 6818 to 7392; Security registered; Code risk band: amber | staged_request: asks 10789 to reach new buyers: step 10% of the extra (first tenth): 7392 -> 7732; feed_need: suppliers waiting 887.0 / weeks over limit 4.0 / drawn growing 714 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 12247 is more than 25% from 7392; cut to 9240; desk: the desk refused: over_the_desk_funds |
| B06 Coffee export | 3,223 | held 4,595 | Amber risk; security requested early; steady coffee export; no raise due to over funds. | Statement: drawn steady around 3023-3189; Security requested but not held; Code risk band: amber | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 72 / purchase lot 1897, rated amber: rai; funds: desk exposure would be 69400, limit 61870; cut to 4595 |
| B09 Steel and cement wholesale | 7,977 | held 6,410 | Drawn exceeds limit; receipts stable but buyer credit risk rising; security held; no harsh step as receipts stable and buyer credit risk monitored. | drawn 7977 > limit 6410; weeks over limit 4; security held | no_raise_on_red: asked 7977 but the statement/visit band is red; held at 6410 |

### Week 9

Funds 61,870, unallocated -7,280 at the opening. Limits proposed by: models.

- Visit B04 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B08 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 3,801 | 7,618 → 5,714 | Steady civil works with bureau-approved certificates; no raise due to desk over funds. | Statement: steady drawn growth to 7618; Visits: yard full, approved certificates shown; Features: drawn_only_up true, weeks_over_limit 0 | free_funds: raises need 6793 but only -7280 is free: unused room trimmed 7618 -> 4372 (uses 50%); move_size: asked 4372 is more than 25% from 7618; cut to 5714 |
| B03 Coffee export | 3,265 | held 4,595 | Green risk band, contract and buyer advance seen; fund coffee lots only; no raise due to over funds. | Code risk band: green; Statement: steady drawn around 3200; Visit: contract and buyer advance confirmed | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 0 / purchase lot 1918, rated green: rais; funds: desk exposure would be 68353, limit 61870; cut to 4595 |
| B04 Civil works supplies | 7,350 | held 6,793 | Amber risk with security registered; drawn above limit with suppliers waiting; hold limit due to over funds. | Code risk band: amber; Security registered; Features: weeks_over_limit 4, suppliers_waiting 815 | feed_need: suppliers waiting 815.0 / weeks over limit 4.0 / drawn growing 139 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 9442 is more than 25% from 6793; cut to 8491; funds: desk exposure would be 68387, limit 61870; cut to 7350; desk: the desk refused: over_the_desk_funds |
| B06 Coffee export | 3,260 | held 4,595 | Green risk band; steady coffee export with security requested early; no raise due to over funds. | Code risk band: green; Security requested early; Features: drawn steady around 3200 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 55 / purchase lot 1897, rated green: rai; funds: desk exposure would be 68385, limit 61870; cut to 4595 |
| B10 School supplies | 5,030 | held 4,426 | Amber risk; drawn above limit with suppliers waiting; low utilization; no raise due to over funds. | Code risk band: amber; Drawn 5030 above limit 4426; Features: weeks_over_limit 1, suppliers_waiting 719 | feed_need: suppliers waiting 719.0 / weeks over limit 1.0 / drawn growing 879 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 6324 is more than 25% from 4426; cut to 5532; funds: desk exposure would be 67748, limit 61870; cut to 5030; desk: the desk refused: over_the_desk_funds |

### Week 10

Funds 61,870, unallocated -5,054 at the opening. Limits proposed by: models.

- Visit B07 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B10 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 680 | 5,714 → 4,286 | Steady civil works supplies with bureau-approved certificates; no raise due to desk over funds. | Statement: steady receipts and bureau payments approved; Visits: yard full, certificates shown; Features: utilization 0.12, weeks over limit 0, code risk green | free_funds: raises need 5476 but only -5054 is free: unused room trimmed 5714 -> 782 (uses 12%); move_size: asked 782 is more than 25% from 5714; cut to 4286 |
| B03 Coffee export | 3,292 | held 4,595 | Coffee export with signed contract and buyer advance; fund coffee lots only; no raise due to over funds. | Statement: steady receipts, drawn growth positive; File: contract and buyer advance confirmed; Features: utilization 0.72, code risk green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 0 / purchase lot 1918, rated green: rais; funds: desk exposure would be 66633, limit 61870; cut to 4595 |
| B04 Civil works supplies | 6,793 | held 6,793 | Civil works supplies with bureau-approved certificates and security registered; hold limit due to desk over funds. | Statement: steady receipts, bureau payments approved; Visits: yard full, certificates shown; Features: utilization 1.0, code risk green, security registered | feed_need: suppliers waiting 468.0 / weeks over limit 0.0 / drawn growing -137 a week / last year's rise over the same weeks 0 / purchase lot 0, rated green: rai; funds: desk exposure would be 66691, limit 61870; cut to 6793 |
| B06 Coffee export | 3,297 | held 4,595 | Steady coffee export with security requested early; no raise due to desk over funds. | Statement: steady receipts, drawn growth positive; Features: utilization 0.72, code risk green; Notes: security requested early | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 35 a week / last year's rise over the same weeks 21 / purchase lot 1897, rated green: rai; funds: desk exposure would be 66638, limit 61870; cut to 4595 |
| B10 School supplies | 5,124 | held 4,426 | Amber risk school supplies with low utilization; no raise due to desk over funds; monitor usage. | Statement: utilization 1.16, weeks over limit 2, suppliers waiting 719; Visits: shop calm, new school term; Features: code risk amber | feed_need: suppliers waiting 719.0 / weeks over limit 2.0 / drawn growing 903 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 6428 is more than 25% from 4426; cut to 5532; funds: desk exposure would be 65904, limit 61870; cut to 5124; desk: the desk refused: over_the_desk_funds |

### Week 11

Funds 61,870, unallocated -2,928 at the opening. Limits proposed by: models.

- Visit B03 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B06 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 517 | 4,286 → 3,214 | Amber risk; steady civil works with approved certificates; no raise due to desk over funds. | Statement weeks 3-10 show steady receipts from Regional Roads Bureau and stable drawn amounts.; Visits w4 and w8 confirm yard full and approved certificates.; Features show low utilization (0.12) and no weeks over limit. | free_funds: raises need 5632 but only -2928 is free: unused room trimmed 4286 -> 595 (uses 12%); move_size: asked 595 is more than 25% from 4286; cut to 3214 |
| B03 Coffee export | 3,320 | held 4,595 | Green risk; signed contract and buyer advance seen; fund coffee lots only; no raise due to over funds. | Statement weeks 3-10 show steady drawn and receipts.; Visit w7 and w11 confirm washing station ready and contract with buyer advance.; Features show utilization 0.72 and no weeks over limit. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 0 / purchase lot 1918, rated green: rais; move_size: asked 5762 is more than 25% from 4595; cut to 5744; funds: desk exposure would be 64875, limit 61870; cut to 4595 |
| B04 Civil works supplies | 6,793 | held 6,793 | Amber risk; approved certificates shown; security registered; no raise due to desk over funds. | Statement weeks 3-9 show steady receipts from Federal Housing Agency and stable drawn.; Visits w5 and w9 confirm yard full and approved certificates.; Features show utilization 1.0 and suppliers waiting 494. | feed_need: suppliers waiting 494.0 / weeks over limit 0.0 / drawn growing -297 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rai; funds: desk exposure would be 64949, limit 61870; cut to 6793 |
| B06 Coffee export | 3,321 | held 4,595 | Green risk; contract in office; security requested early; no raise due to desk over funds. | Statement weeks 3-10 show steady drawn and receipts.; Visits w7 and w11 confirm washing station ready and contract present.; Features show utilization 0.72 and no weeks over limit. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 33 a week / last year's rise over the same weeks 0 / purchase lot 1897, rated green: rais; funds: desk exposure would be 64871, limit 61870; cut to 4595 |
| B07 Edible oil | 4,671 | held 5,594 | Green risk; steady edible oil trade; security requested as harsh step to protect bank; no raise due to over funds. | Statement weeks 3-9 show steady receipts and drawn near limit.; Visits w6 and w10 confirm presses at full capacity and new import contracts.; Features show utilization 0.84 and season peak 601. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -124 a week / last year's rise over the same weeks 233 / purchase lot 287, rated green: r; funds: desk exposure would be 63843, limit 61870; cut to 5594 |
| B10 School supplies | 4,426 | held 4,426 | Amber risk; steady school supplies; no raise due to desk over funds and low utilization. | Statement weeks 3-9 show steady drawn and receipts.; Visits w6 and w10 confirm calm shop and new school term.; Features show utilization 1.0 and suppliers_waiting=270. | feed_need: suppliers waiting 270.0 / weeks over limit 0.0 / drawn growing 376 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 6406 is more than 25% from 4426; cut to 5532; funds: desk exposure would be 64832, limit 61870; cut to 4426 |

### Week 12

Funds 61,870, unallocated -1,856 at the opening. Limits proposed by: models.

- Visit B01 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B04 (Civil works supplies): "Yard full. The owner shows approved certificates."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 384 | 3,214 → 2,410 | Carry steady civil works; main customer payments awaited; no raise due to desk over funds. | Statement weeks 8-11 show steady receipts from Regional Roads Bureau; Visits w8 and w12: Yard full with approved certificates; Features: credits_change -0.74, weeks_pinned 4, drawn 384 < limit 3214 | free_funds: raises need 4464 but only -1856 is free: unused room trimmed 3214 -> 442 (uses 12%); move_size: asked 442 is more than 25% from 3214; cut to 2410 |
| B03 Coffee export | 3,363 | held 4,595 | Amber risk; contract and buyer advance present; fund coffee lots only; no raise due to over funds. | Statement weeks 4-11 show steady drawn around 3200-3300; Visits w7 and w11 confirm contract and buyer advance; Features: lot 1918, drawn 3363 < limit 4595 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 0 / purchase lot 1918, rated amber: rais; move_size: asked 5810 is more than 25% from 4595; cut to 5744; funds: desk exposure would be 64071, limit 61870; cut to 4595 |
| B04 Civil works supplies | 6,793 | held 6,793 | Amber risk; security registered; main customer payments awaited; no raise due to desk over funds. | Statement weeks 4-10 show steady receipts from Federal Housing Agency; Visits w9 and w12: Yard full with approved certificates; Security registered; drawn equals limit | feed_need: suppliers waiting 532.0 / weeks over limit 0.0 / drawn growing -452 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rai; funds: desk exposure would be 64187, limit 61870; cut to 6793 |
| B06 Coffee export | 3,362 | held 4,595 | Green risk; steady coffee export; security requested early; no raise due to desk over funds. | Statement weeks 4-11 show steady drawn around 3100-3300; Visits w7 and w11 confirm contract present; security requested; Features: code risk band green; drawn 3362 < limit 4595 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 35 a week / last year's rise over the same weeks 0 / purchase lot 1897, rated green: rais; move_size: asked 5785 is more than 25% from 4595; cut to 5744; funds: desk exposure would be 64071, limit 61870; cut to 4595 |
| B08 Metal works | 5,413 | held 5,594 | Amber risk; security requested early; steady metal works; no raise due to desk over funds. | Statement weeks 4-10 show steady drawn around 4700-5400; Security requested early; no raise due to over funds; Features: drawn 5413 < limit 5594 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 49 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised ; group_cap: group Desta family would be 17359, limit 16483; cut to 5594 |

### Week 13

Funds 61,870, unallocated -1,052 at the opening. Limits proposed by: models.

- Visit B08 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B07 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Civil works supplies | 240 | 2,410 → 1,808 | Carry steady civil works; bureau certificates approved; no raise due to desk over funds. | Statement w8-w11: steady receipts from Regional Roads Bureau; Visits w8, w12: yard full, certificates shown; Features: util 0.1, weeks_over_limit 0 | free_funds: raises need 3750 but only -1052 is free: unused room trimmed 2410 -> 276 (uses 10%); move_size: asked 276 is more than 25% from 2410; cut to 1808 |
| B03 Coffee export | 3,393 | held 4,595 | Green risk; contract and buyer advance confirmed; fund coffee lots only; no raise due to desk over funds. | Statement w5-w12: steady receipts and drawn; Visits w7, w11: contract and bank slip confirmed; Features: util 0.74, lot 1918, weeks_over_limit 0 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 0 / purchase lot 1918, rated green: rais; move_size: asked 5843 is more than 25% from 4595; cut to 5744; funds: desk exposure would be 63019, limit 61870; cut to 4595 |
| B04 Civil works supplies | 6,793 | 6,793 → 7,449 | Amber risk; bureau certificates approved; security registered; no raise due to desk over funds. | Statement w5-w11: steady receipts from Federal Housing Agency; Visits w9, w12: yard full, certificates shown; Features: util 1.0, suppliers_waiting 533 | feed_need: suppliers waiting 533.0 / weeks over limit 0.0 / drawn growing -139 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rai; funds: desk exposure would be 62480, limit 61870; cut to 7449 |
| B06 Coffee export | 3,403 | held 4,595 | Amber risk; contract in office; security requested early; no raise due to desk over funds. | Statement w5-w12: steady receipts and drawn; Visits w7, w11: washing station ready, contract in office; Features: util 0.74, lot 1897, weeks_over_limit 0 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 36 a week / last year's rise over the same weeks 0 / purchase lot 1897, rated amber: rais; move_size: asked 5831 is more than 25% from 4595; cut to 5744; funds: desk exposure would be 63019, limit 61870; cut to 4595 |
| B07 Edible oil | 4,960 | held 5,594 | Receipts stable and growing; presses at full capacity; new import contracts arriving next month; no cut needed now. | w13 visit: Presses at full capacity. New import contracts are on the desk, for arrival from next month.; Statements w9-w12 show stable receipts and drawn fluctuating around 4400-5600.; Notes w9-w12 recommend holding limit at drawn and requesting security. | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 6088; asked 5330 -> 5594 |
| B10 School supplies | 2,379 | 4,426 → 3,320 | Green risk; steady profit; no request; no raise due to desk over funds. | Statement w5-w11: steady receipts and drawn; Visits w6, w10: shop calm, new school term; Features: util 0.54, weeks_over_limit 0 | free_funds: raises need 3750 but only 1082 is free: unused room trimmed 4426 -> 2736 (uses 54%); move_size: asked 2736 is more than 25% from 4426; cut to 3320 |
