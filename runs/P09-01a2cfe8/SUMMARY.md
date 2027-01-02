# P09: v7 outlooks from evidence, desk opened on the first tick

- **Run:** [01a2cfe8-1dce-7195-8c86-9d0ca6393304](https://simhours.10academy.org/play/runs/01a2cfe8-1dce-7195-8c86-9d0ca6393304) (practice)
- **Version that played:** commit `c7b0ea0`
- **Score:** 0
- **Who proposed the limits:** models, every week
- **Stopped trading by the valuation:** General wholesale B09 (week 7), Building materials B06 (week 8), Civil works supplies B07 (week 8), Steel and cement wholesale B02 (week 9)
- **Book value, our estimate:** -8,128 thousand birr (method in `desk/report.py`; not the grader's figure)

**Changed before this run**
- Outlooks calibrated from the evidence: warning sign 90%+, weeks over the limit raise it, protected borrowers 10% or less
- The desk is opened inside the first tick, not during start_session

**What it taught**
- 4 stopped again, the same four failing types (general wholesale week 7; building materials, uncountersigned civil works week 8; steel wholesale week 9); 6 survived
- Outlooks matched the outcome for 9 of 10: 90-95% on the four that stopped, 10-15% on the survivors; the seasonal borrower was given 76% in week 10 during its season and survived
- Weeks 2-13 ran with no error at all; week 1 started on the old code (the deploy was skipped when a git push failed) and was redone by hand at once

## Borrowers

| Borrower | Business | Opening limit | Highest limit | Highest drawn | Limit wk 13 | Security asked | Result |
|---|---|---|---|---|---|---|---|
| B01 Kebede Enterprise | School supplies | 6,282 | 6,282 | 5,256 | 3,946 | no | trading |
| B02 Mulu Business | Steel and cement wholesale | 7,957 | 7,957 | 9,114 | 6,596 | week 1 | stopped week 9 |
| B03 Worku and Partners | Metal works | 5,863 | 5,863 | 5,863 | 5,863 | no | trading |
| B04 Desta Enterprise | Edible oil | 5,863 | 6,523 | 6,500 | 6,523 | no | trading |
| B05 Genet PLC | Coffee export | 4,816 | 6,020 | 5,914 | 6,020 | no | trading |
| B06 Haile Brothers | Building materials | 7,747 | 7,747 | 11,448 | 7,747 | no | stopped week 8 |
| B07 Negash and Family | Civil works supplies | 7,119 | 7,119 | 9,492 | 5,024 | week 5 | stopped week 8 |
| B08 Tesfaye Enterprise | Coffee export | 4,816 | 4,816 | 3,555 | 4,816 | no | trading |
| B09 Birtukan PLC | General wholesale | 8,585 | 8,585 | 9,403 | 7,852 | week 1 | stopped week 7 |
| B10 Selam and Partners | Civil works supplies | 7,119 | 8,088 | 8,390 | 2,559 | no | trading |

## Outlooks beside what happened

| Borrower | Business | Week 2 | Week 6 | Week 10 | What happened |
|---|---|---|---|---|---|
| B01 | School supplies | 15% | 15% | 76% | still trading |
| B02 | Steel and cement wholesale | 90% | 90% | 95% | stopped week 9 |
| B03 | Metal works | 10% | 15% | 15% | still trading |
| B04 | Edible oil | 10% | 10% | 10% | still trading |
| B05 | Coffee export | 10% | 10% | 10% | still trading |
| B06 | Building materials | 60% | 76% | 95% | stopped week 8 |
| B07 | Civil works supplies | 15% | 90% | 95% | stopped week 8 |
| B08 | Coffee export | 15% | 10% | 10% | still trading |
| B09 | General wholesale | 90% | 90% | 95% | stopped week 7 |
| B10 | Civil works supplies | 10% | 10% | 10% | still trading |

Brier score (0 is perfect, 0.25 is a coin toss): week 2: 0.099, week 6: 0.017, week 10: 0.065.

## Decisions, week by week

Limits the desk changed or tried to change, visits and security. Borrowers not listed were held at their limit. Every decision, held ones included, is in `desk.jsonl`.

### Week 1

Funds 65,836, unallocated -331 at the opening. Limits proposed by: models.

- Visit B09 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."
- Visit B02 (Steel and cement wholesale): "Yard busy. The clerk keeps a list of builders and contractors who buy on three weeks' credit."

- Security registered: B02 (Steel and cement wholesale)
- Security registered: B09 (General wholesale)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 1,361 | 6,282 → 5,632 | Steady receipts and no new spending; utilization low at 22%, no weeks over limit, amber risk band holds. | Statement: steady weekly receipts ~1140-1160, drawn stable ~1150; Features: util 0.22, weeks_over_limit 0, credit_falls_in_a_row 5 | free_funds: raises need 26886 but only -331 is free: unused room trimmed 6282 -> 5632 (uses 22%) |
| B02 Steel and cement wholesale | 6,596 | 7,957 → 6,596 | Limit cut to drawn as utilization is high and no new spend or rising drawn; yard busy with credit buyers but no signs of trouble. | drawn 6596 close to limit 7957; yard busy with builders and contractors on 3 weeks credit; steady profit, never late, no request | red_freeze: rated red (week 1: Yard busy. The clerk keeps a list of builders and contractors who buy on three wee): no new money, limit 6600 -> drawn 6596; the ro |
| B04 Edible oil | 5,130 | 5,863 → 6,103 | Green risk band but desk over funds forbids raise; utilization high at 87%, no weeks over limit. | Util 0.87, drawn 5130 near limit 5863; Code risk band green; Desk funds over limit forbids raise | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 113 / purchase lot 305, rated green: rais |
| B05 Coffee export | 3,141 | 4,816 → 6,020 | Green risk band, steady utilization 65%, no new spend; no raise requested and desk over funds. | Util 0.65, drawn 3141 stable; Code risk band green; No new spend or growth | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 9653 / purchase lot 2003, rated green: ra; move_size: asked 16277 is more than 25% from 4816; cut to 6020 |
| B06 Building materials | 6,596 | held 7,747 | Amber risk band, utilization 85%, no weeks over limit; asks for staged raise but desk over funds forbids raise. | Util 0.85, drawn 6596 stable; Code risk band amber; Asks for staged raise but desk over funds forbids raise | staged_request: asks 11307 to reach new buyers: step 10% of the extra (first tenth): 7747 -> 8103; funds: desk exposure would be 66192, limit 65836; cut to 7747 |
| B07 Civil works supplies | 5,130 | held 7,119 | Amber risk band, utilization 72%, no weeks over limit; no raise requested and no new spend. | Util 0.72, drawn 5130 stable; Code risk band amber; No new spend or growth | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 3003 / purchase lot 0, rated amber: raise; move_size: asked 8947 is more than 25% from 7119; cut to 8899; funds: desk exposure would be 67616, limit 65836; cut to 7119 |
| B08 Coffee export | 3,141 | held 4,816 | Green risk band but loss and thin equity noted; no raise due to desk over funds and risk. | Code risk band green; Loss 1.1m and thin equity in last accounts; Desk over funds forbids raise | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 9773 / purchase lot 1997, rated green: ra; move_size: asked 16403 is more than 25% from 4816; cut to 6020; funds: desk exposure would be 67040, limit 65836; cut to 4816 |
| B09 General wholesale | 7,852 | 8,585 → 7,852 | Limit cut to drawn as utilization is very high and stock is below stock list; shop tidy but fewer cartons than stock list indicates money leaving business. | drawn 7852 close to limit 8585; shop open and tidy but fewer cartons than stock list; asks for more credit to open branches but no raise due to stock concerns | red_freeze: rated red (week 1: Shop open and tidy. Fewer cartons than the stock list.): no new money, limit 8585 -> drawn 7852; the room goes back to the desk |
| B10 Civil works supplies | 4,816 | 7,119 → 8,088 | Green risk band, utilization 68%, no weeks over limit; no raise requested and no new spend. | Util 0.68, drawn 4816 stable; Code risk band green; No new spend or growth | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 2941 / purchase lot 0, rated green: raise; funds: desk exposure would be 66281, limit 65836; cut to 8088 |

### Week 2

Funds 65,836, unallocated 0 at the opening. Limits proposed by: models.

- Visit B10 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B06 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B04 Edible oil | 5,414 | held 6,103 | Green risk with strong drawn growth and new spend; asks for raise but desk over funds forbids raise. | Statement: drawn ~1500-1600, utilization 0.89; Features: drawn growth 284%, new spend true, lot 305; Notes: green risk band, asks for 10051 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 284 a week / last year's rise over the same weeks 93 / purchase lot 305, rated green: rai; funds: desk exposure would be 66127, limit 65836; cut to 6103 |
| B05 Coffee export | 3,184 | held 6,020 | Green risk, moderate utilization and drawn growth; no request; keep limit unchanged. | Statement: steady receipts ~150-160, drawn ~150-180; Features: utilization 0.53, drawn growth 43%; Notes: green risk band, no request | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 43 a week / last year's rise over the same weeks 9822 / purchase lot 2003, rated green: r; move_size: asked 16510 is more than 25% from 6020; cut to 7525; funds: desk exposure would be 67341, limit 65836; cut to 6020 |
| B06 Building materials | 7,128 | held 7,747 | Amber risk with large drawn growth and staged request blocked by funds; no raise allowed due to desk over funds. | Statement: drawn ~1300-1350, utilization 0.92; Features: drawn growth 532%, staged request true; Notes: amber risk band, asks for staged raise | staged_request: asks 11307 to reach new buyers: step 35% of the extra (account shows new spending or it is short): 7747 -> 8993; funds: desk exposure would be 67082, limit 65836; cut to 7747 |
| B07 Civil works supplies | 5,912 | held 7,119 | Limit above drawn; receipts falling 8% with 5 weeks credit falls in a row; no security held; cut limit to drawn and ask for security. | Credits change -0.08 with 5 weeks credit falls in a row.; Drawn growth 782 but utilization 0.83; limit 7119, drawn 5912.; File notes late payment and large receivables; asks for more until main customer pays. | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 9763; asked 5912 -> 7119 |
| B08 Coffee export | 3,172 | held 4,816 | Green risk but loss and thin equity; security needed; no raise due to desk over funds. | Statement: drawn ~150-180, utilization 0.66; Features: credit falls 1 week, drawn growth 31%; Notes: green risk band, loss and thin equity | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 31 a week / last year's rise over the same weeks 9825 / purchase lot 1997, rated green: r; move_size: asked 16494 is more than 25% from 4816; cut to 6020; funds: desk exposure would be 67040, limit 65836; cut to 4816 |
| B10 Civil works supplies | 5,420 | held 8,088 | Green risk with large drawn growth and approved certificates; no raise due to desk over funds. | Statement: drawn ~1200-1300, utilization 0.67; Features: drawn growth 604%, approved certificates shown; Notes: green risk band, asks for 11307 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 604 a week / last year's rise over the same weeks 2988 / purchase lot 0, rated green: rai; funds: desk exposure would be 66997, limit 65836; cut to 8088 |

### Week 3

Funds 65,836, unallocated 0 at the opening. Limits proposed by: models.

- Visit B07 (Civil works supplies): "Yard full. The owner shows certificates. The last one isn't countersigned."
- Visit B04 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 1,458 | held 5,632 | Amber risk with steady receipts and no request; credit falls continue but no raise due to desk funds. | Statement: steady receipts ~1130-1150, drawn rising to 1361; Features: credit_falls_in_a_row=7, util=0.26, drawn_growth=48.5 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 48 a week / last year's rise over the same weeks 3992 / purchase lot 0, rated amber: rais; funds: desk exposure would be 66200, limit 65836; cut to 5632 |
| B04 Edible oil | 5,720 | 6,103 → 6,523 | Green risk with strong growth and new import contracts; no raise due to desk over funds. | Code risk band: green; Features: util=0.94, drawn_growth=295, new_spend=true; Visit: presses at full capacity, new contracts on desk | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 295 a week / last year's rise over the same weeks 166 / purchase lot 305, rated green: ra; funds: desk exposure would be 66124, limit 65836; cut to 6523 |
| B05 Coffee export | 5,528 | held 6,020 | Green risk, steady receipts and utilization; no raise due to desk funds despite request. | Code risk band: green; Features: util=0.92, drawn_growth=1193.5; Statement: steady receipts ~150-160, drawn ~3100 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 1194 a week / last year's rise over the same weeks 7900 / purchase lot 2003, rated green:; move_size: asked 16975 is more than 25% from 6020; cut to 7525; funds: desk exposure would be 67341, limit 65836; cut to 6020 |
| B06 Building materials | 7,684 | held 7,747 | Amber risk with credit falls and staged request blocked by funds; no raise due to desk over funds. | Code risk band: amber; Features: credit_falls_in_a_row=5, drawn_growth=544, staged_request=true; Statement: drawn steady ~6596, suppliers_waiting=0 | staged_request: asks 11307 to reach new buyers: step 60% of the extra (account shows new spending or it is short): 7747 -> 9883; move_size: asked 9883 is more than 25% from 7747; cut to 9684; funds: desk exposure would be 67773, limit 65836; cut to 7747 |
| B07 Civil works supplies | 6,699 | 7,119 → 6,699 | Limit cut to drawn; receipts falling 15%+ over 6 weeks; no security held; visit shows incomplete certificates; harsh steps exhausted. | Credit falls in a row: 6 weeks; Drawn growth positive but receipts down 15%; Visit week 3: Yard full; last certificate not countersigned | – |
| B10 Civil works supplies | 6,043 | held 8,088 | Amber risk with approved certificates; hold limit at drawn; no raise due to desk funds. | Code risk band: amber; Visit: yard full, approved certificates shown; Features: credit_falls_in_a_row=2, drawn_growth=613.5 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 614 a week / last year's rise over the same weeks 2419 / purchase lot 0, rated amber: rai; funds: desk exposure would be 67057, limit 65836; cut to 8088 |

### Week 4

Funds 65,836, unallocated -273 at the opening. Limits proposed by: models.

- Visit B05 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."
- Visit B03 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 1,500 | held 5,632 | Amber risk with steady receipts and no request; no raise due to desk over funds. | Statement: steady receipts around 1130-1150 in, 1127-1209 out, drawn rising from 1361 to 1446; Features: utilization 0.27, credit falls in a row 8, drawn growth 46%, weeks over limit 0 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 46 a week / last year's rise over the same weeks 4145 / purchase lot 0, rated amber: rais; funds: desk exposure would be 66687, limit 65836; cut to 5632 |
| B04 Edible oil | 6,039 | held 6,523 | Green risk with strong growth and new contracts; no raise due to desk over funds. | Statement: drawn rising from 5130 to 5414, utilization 0.93, new spend true; Features: drawn growth 303%, season peak 763, lot 305 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 303 a week / last year's rise over the same weeks 111 / purchase lot 305, rated green: ra; funds: desk exposure would be 66687, limit 65836; cut to 6523 |
| B05 Coffee export | 5,566 | held 6,020 | Green risk coffee exporter with contract ready; no raise due to desk over funds. | Statement: drawn rising from 3141 to 5528, utilization 0.92, lot 2003; Features: drawn growth 808%, season peak 5970 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 808 a week / last year's rise over the same weeks 5928 / purchase lot 2003, rated green: ; move_size: asked 14847 is more than 25% from 6020; cut to 7525; funds: desk exposure would be 67614, limit 65836; cut to 6020 |
| B06 Building materials | 7,747 | held 7,747 | Amber risk with staged raise blocked by desk over funds; suppliers waiting 509. | Statement: drawn rising from 6596 to 7128, utilization 1.0, credit falls in a row 6; Features: suppliers waiting 509, staged request true | staged_request: asks 11307 to reach new buyers: step 85% of the extra (account shows new spending or it is short): 7747 -> 10773; move_size: asked 10773 is more than 25% from 7747; cut to 9684; funds: desk exposure would be 68046, limit 65836; cut to 7747 |
| B07 Civil works supplies | 6,699 | held 6,699 | Receipts falling for 7 weeks in a row, no security held, and visit shows incomplete certificates; cut limit below drawn to reduce risk. | Credit falls in a row: 7 weeks; No security held; Visit week 3: Yard full but last certificate not countersigned | harsh_budget: 2 harsh steps already in 4 weeks; 5912 softened to 6699 (each extra one trims the desk's funds 1.5%) |
| B10 Civil works supplies | 6,685 | held 8,088 | Amber risk with approved certificates; hold limit; no raise due to desk over funds. | Statement: drawn rising from 4816 to 6043, credit falls in a row 3, utilization 0.83; Features: season peak 1834, approved certificates shown | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 623 a week / last year's rise over the same weeks 1834 / purchase lot 0, rated amber: rai; funds: desk exposure would be 67392, limit 65836; cut to 8088 |

### Week 5

Funds 65,836, unallocated -1,860 at the opening. Limits proposed by: models.

- Visit B01 (School supplies): "Shop calm. The owner talks about the new school term."
- Visit B08 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

- Security registered: B07 (Civil works supplies)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 1,553 | held 5,632 | Amber risk with steady receipts and no new spend; no raise due to desk over funds and credit falls in a row. | Statement: steady receipts around 1130-1145 weekly; Features: utilization 0.28, credit falls in a row 9, drawn growth 48%; Notes: amber risk, steady, no raise due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 48 a week / last year's rise over the same weeks 4093 / purchase lot 0, rated amber: rais; funds: desk exposure would be 68275, limit 65836; cut to 5632 |
| B04 Edible oil | 6,379 | held 6,523 | Green risk with strong growth and new spend; no raise due to desk over funds. | Features: utilization 0.98, drawn growth 312%, new spend true; Notes: green risk edible oil; strong growth; no raise due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 312 a week / last year's rise over the same weeks 83 / purchase lot 305, rated green: rai; funds: desk exposure would be 68617, limit 65836; cut to 6523 |
| B05 Coffee export | 5,606 | held 6,020 | Green risk coffee exporter with contract ready but no buyer advance; no raise due to desk over funds and no buyer advance. | Features: utilization 0.93, drawn growth 616%, lot 2003; Visit: contract in office, waiting buyer confirmation; Notes: green risk coffee export; contract ready; no raise due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 616 a week / last year's rise over the same weeks 4064 / purchase lot 2003, rated green: ; move_size: asked 12841 is more than 25% from 6020; cut to 7525; funds: desk exposure would be 69201, limit 65836; cut to 6020 |
| B06 Building materials | 8,208 | held 7,747 | Amber risk with staged raise blocked by desk over funds; limit trimmed to drawn plus week's need not allowed due to suppliers waiting and weeks over limit. | Features: utilization 1.06, weeks over limit 1, suppliers waiting 929; Notes: amber risk building materials; staged raise blocked; watch suppliers waiting | staged_request: asks 11307 to reach new buyers: step 110% of the extra (account shows new spending or it is short): 7747 -> 11307; move_size: asked 11307 is more than 25% from 7747; cut to 9684; funds: desk exposure would be 69172, limit 65836; cut to 8208; desk: the desk refused: over_the_desk_funds |
| B07 Civil works supplies | 7,372 | 6,699 → 5,024 | Limit cut about 25% below drawn due to falling receipts for 8 weeks, no security held, and visit shows incomplete certificates; harsh step justified. | Drawn 7372 exceeds limit 6699; weeks over limit 1; Credit falls in a row 8 weeks; drawn growth 560.5; Visit week 3: Yard full but last certificate not countersigned | move_size: asked 5000 is more than 25% from 6699; cut to 5024 |
| B08 Coffee export | 3,279 | held 4,816 | Green risk but loss and thin equity; security requested early; no raise without buyer advance. | Features: utilization 0.68, drawn growth 34.5, lot 1997; Visit: washing station ready; buyer advance bank slip present; Notes: hold limit at drawn; ask for security; no raise without buyer advance | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 4003 / purchase lot 1997, rated green: r; move_size: asked 10207 is more than 25% from 4816; cut to 6020; funds: desk exposure would be 68900, limit 65836; cut to 4816 |
| B10 Civil works supplies | 7,298 | held 8,088 | Green to amber risk with approved certificates; hold limit due to desk over funds; no raise. | Features: utilization 0.9, drawn growth 620, season rise 1233; Notes: amber risk civil works supplies; approved certificates; hold limit | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 620 a week / last year's rise over the same weeks 1233 / purchase lot 0, rated green: rai; funds: desk exposure would be 68993, limit 65836; cut to 8088 |

### Week 6

Funds 65,836, unallocated -4,136 at the opening. Limits proposed by: models.

- Visit B10 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B06 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 1,637 | 5,632 → 4,963 | Amber risk with steady receipts and no new spend; no raise due to desk over funds and credit falls in a row. | statement: steady drawn around 1500 with receipts stable; features: util 0.29, credit_falls_in_a_row 10, drawn_growth 47.75; notes: amber risk, steady school supplies; no raise due to over funds | free_funds: raises need 12868 but only -4136 is free: unused room trimmed 5632 -> 4963 (uses 29%) |
| B05 Coffee export | 5,647 | held 6,020 | Green risk coffee export with contract ready and strong drawn growth; no raise due to desk over funds. | statement: drawn rising from 5647 to 5606; features: util 0.94, drawn_growth 615.75, lot 2003; notes: green risk coffee export; contract ready; no raise due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 616 a week / last year's rise over the same weeks 2116 / purchase lot 2003, rated green: ; move_size: asked 10743 is more than 25% from 6020; cut to 7525; funds: desk exposure would be 70808, limit 65836; cut to 6020 |
| B06 Building materials | 9,085 | held 7,747 | Amber risk with staged raise blocked by desk over funds; drawn above limit and suppliers waiting; hold limit at drawn. | statement: drawn rising to 7747; features: util 1.17, weeks_over_limit 2, suppliers_waiting 929, staged_request true; notes: amber risk building materials; staged raise blocked; watch suppliers waiting | staged_request: asks 11307 to reach new buyers: step 135% of the extra (account shows new spending or it is short): 7747 -> 11307; move_size: asked 11307 is more than 25% from 7747; cut to 9684; funds: desk exposure would be 69902, limit 65836; cut to 9085; desk: the desk refused: over_the_desk_funds |
| B08 Coffee export | 3,317 | held 4,816 | Green risk coffee export with signed contract and buyer advance; security requested but no raise without buyer advance. | statement: drawn rising to 3279; features: util 0.69, drawn_growth 36.25, lot 1997, security_held false; notes: green risk coffee export; security requested; no raise without buyer advance | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 36 a week / last year's rise over the same weeks 2039 / purchase lot 1997, rated green: r; move_size: asked 8089 is more than 25% from 4816; cut to 6020; funds: desk exposure would be 70507, limit 65836; cut to 4816 |
| B10 Civil works supplies | 7,929 | held 8,088 | Green risk civil works supplies with approved certificates; hold limit due to desk over funds. | statement: drawn rising to 7298; features: util 0.98, drawn_growth 627.25, season_peak 616; notes: amber risk civil works supplies; approved certificates; hold limit | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 627 a week / last year's rise over the same weeks 616 / purchase lot 0, rated green: rais; funds: desk exposure would be 70615, limit 65836; cut to 8088 |

### Week 7

Funds 65,836, unallocated -5,356 at the opening. Limits proposed by: models.

- Visit B04 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B05 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 3,090 | 4,963 → 4,930 | Amber risk with steady receipts but credit falls in a row; no raise due to desk over funds and no harsh steps left. | Statement: steady receipts, drawn growing from 1139 to 1553; Features: credit_falls_in_a_row 11, weeks_over_limit 0, utilization 0.62; Notes: amber risk steady school supplies; watch credit falls; no raise due to over funds | free_funds: raises need 9887 but only -5356 is free: unused room trimmed 4963 -> 4930 (uses 62%) |
| B02 Steel and cement wholesale | 7,357 | held 6,596 | Limit pinned at drawn with steady receipts and security held; no cut needed despite 2 weeks over limit. | weeks_over_limit: 2; drawn: 7357; limit: 6596 | no_raise_on_red: asked 7357 but the statement/visit band is red; held at 6596 |
| B05 Coffee export | 5,689 | held 6,020 | Amber risk coffee export with contract ready but no buyer advance; no raise due to desk over funds and security requested. | Statement: drawn growing from 3141 to 5647; Features: code_risk_band amber, lot 2003, security_held false; Notes: amber risk coffee export; contract ready; no raise due to over funds; security requested | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 40 a week / last year's rise over the same weeks 93 / purchase lot 2003, rated amber: rai; move_size: asked 8564 is more than 25% from 6020; cut to 7525; funds: desk exposure would be 72664, limit 65836; cut to 6020 |
| B06 Building materials | 9,896 | held 7,747 | Amber risk with over limit and suppliers waiting; staged raise blocked by desk over funds; security needed but no harsh steps left. | Statement: drawn growing from 6596 to 7747; Features: weeks_over_limit 3, suppliers_waiting 929, credit_falls_in_a_row 9; Notes: amber risk building materials; staged raise blocked; watch suppliers waiting; security needed | staged_request: asks 11307 to reach new buyers: step 160% of the extra (account shows new spending or it is short): 7747 -> 11307; feed_need: suppliers waiting 929.0 / weeks over limit 3.0 / drawn growing 553 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 11908 is more than 25% from 7747; cut to 9684; desk: the desk refused: over_the_desk_funds |
| B08 Coffee export | 3,341 | held 4,816 | Green risk coffee export with signed contract and buyer advance; security requested; no raise due to desk over funds. | Statement: drawn growing from 3141 to 3317; Features: code_risk_band green, lot 1997, security_held false; Notes: green risk coffee export; security requested; no raise without buyer advance | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 15 / purchase lot 1997, rated green: rai; funds: desk exposure would be 72232, limit 65836; cut to 4816 |
| B10 Civil works supplies | 8,088 | held 8,088 | Amber risk civil works supplies with approved certificates; hold limit due to desk over funds and suppliers waiting. | Statement: drawn growing from 4816 to 7929; Features: code_risk_band amber, suppliers_waiting 490, approved certificates; Notes: amber risk civil works supplies; approved certificates; hold limit; no raise | feed_need: suppliers waiting 490.0 / weeks over limit 0.0 / drawn growing 511 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 72507, limit 65836; cut to 8088 |

### Week 8

Funds 65,836, unallocated -7,844 at the opening. Limits proposed by: models.

- Visit B03 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B01 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 4,526 | held 4,930 | Amber risk with steady receipts but ongoing credit falls; no raise allowed due to desk over funds. | Statement: steady drawn growth 4526 to 4930, credit falls in a row 12 weeks; Visit: shop calm, owner preparing for new school term; Features: utilization 0.92, weeks over limit 0, no suppliers waiting | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 756 a week / last year's rise over the same weeks 71 / purchase lot 0, rated amber: raise; funds: desk exposure would be 73807, limit 65836; cut to 4930 |
| B04 Edible oil | 5,689 | held 6,523 | Green risk edible oil with strong growth and contract; no raise allowed due to desk over funds. | Statement: drawn fluctuating around 6523, season peak 652; Features: utilization 0.87, lot size 305, no weeks over limit; Notes: strong growth, contract on desk for next month | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -88 a week / last year's rise over the same weeks 183 / purchase lot 305, rated green: ra; funds: desk exposure would be 73952, limit 65836; cut to 6523 |
| B05 Coffee export | 5,734 | held 6,020 | Green risk coffee exporter with contract and buyer advance; no raise due to desk over funds. | Statement: drawn steady at 6020, lot size 2003; Visit: washing station ready, contract in office; Features: utilization 0.95, no weeks over limit | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 42 a week / last year's rise over the same weeks 76 / purchase lot 2003, rated green: rai; move_size: asked 8595 is more than 25% from 6020; cut to 7525; funds: desk exposure would be 75185, limit 65836; cut to 6020 |
| B06 Building materials | 10,682 | held 7,747 | Amber risk with over limit and suppliers waiting; staged raise blocked; security needed but no harsh steps left. | Statement: drawn 7747, weeks over limit 4, suppliers waiting 929; Features: utilization 1.38, credit falls in a row 10; Notes: asks for staged raise blocked; watch suppliers waiting | staged_request: asks 11307 to reach new buyers: step 185% of the extra (account shows new spending or it is short): 7747 -> 11307; feed_need: suppliers waiting 929.0 / weeks over limit 4.0 / drawn growing 734 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 12773 is more than 25% from 7747; cut to 9684; desk: the desk refused: over_the_desk_funds |
| B07 Civil works supplies | 8,972 | held 5,024 | Clear failure: 4+ weeks over limit, receipts falling 17%, drawn rising, visit confirms trouble; cut limit 20-25% below drawn. | weeks_over_limit=4, drawn=8972, limit=5024; credit_falls_in_a_row=11, credits_change=-0.17; drawn_only_up=true, drawn_growth=568.25 | no_raise_on_red: asked 7911 but the statement/visit band is red; held at 5024 |
| B08 Coffee export | 3,382 | held 4,816 | Green risk coffee export with signed contract and buyer advance; no raise allowed without buyer advance and desk over funds. | Statement: drawn 4816, lot size 1997; Visit: contract and buyer advance bank slip seen; Features: utilization 0.7, credit falls in a row 1 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 35 a week / last year's rise over the same weeks 0 / purchase lot 1997, rated green: rais; funds: desk exposure would be 74781, limit 65836; cut to 4816 |
| B10 Civil works supplies | 8,390 | held 8,088 | Amber risk civil works with approved certificates; hold limit at drawn; no raise due to desk over funds. | Statement: drawn 8088, weeks over limit 1, suppliers waiting 854; Features: utilization 1.04, credit falls in a row 3; Visit: yard full, approved certificates shown | feed_need: suppliers waiting 854.0 / weeks over limit 1.0 / drawn growing 426 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 10169 is more than 25% from 8088; cut to 10110; funds: desk exposure would be 75400, limit 65836; cut to 8390; desk: the desk refused: over_the_desk_funds |

### Week 9

Funds 65,836, unallocated -9,575 at the opening. Limits proposed by: models.

- Visit B10 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B08 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 5,211 | held 4,930 | Amber risk with steady receipts but credit falls in a row; over funds forbids raise. | statement: steady receipts w1-w5, drawn rising from 1361 to 1553; features: credit_falls_in_a_row 13, weeks_over_limit 1, suppliers_waiting 753; notes: no raise due to over funds | feed_need: suppliers waiting 753.0 / weeks over limit 1.0 / drawn growing 914 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 6561 is more than 25% from 4930; cut to 6162; funds: desk exposure would be 74340, limit 65836; cut to 5211; desk: the desk refused: over_the_desk_funds |
| B02 Steel and cement wholesale | 8,547 | held 6,596 | Limit raised to drawn amount to cover steady business with security held; receipts steady and no signs of falling. | weeks_over_limit: 4 weeks over limit but business steady; security_held: true; notes: steady receipts and security justify holding limit at drawn | no_raise_on_red: asked 7000 but the statement/visit band is red; held at 6596 |
| B04 Edible oil | 6,063 | held 6,523 | Green risk with strong growth and new import contracts; no raise due to over funds. | statement: drawn rising from 5130 to 6379 then fluctuating; features: code_risk_band green, season_peak 686, new_spend true; notes: strong growth; no raise due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -79 a week / last year's rise over the same weeks 263 / purchase lot 305, rated green: ra; funds: desk exposure would be 74161, limit 65836; cut to 6523 |
| B05 Coffee export | 5,780 | held 6,020 | Green risk with contract ready and security requested; no raise due to over funds. | statement: drawn rising from 3141 to 5734; features: code_risk_band green, lot 2003, security requested; notes: contract ready; security requested; no raise | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 44 a week / last year's rise over the same weeks 42 / purchase lot 2003, rated green: rai; move_size: asked 8608 is more than 25% from 6020; cut to 7525; funds: desk exposure would be 74894, limit 65836; cut to 6020 |
| B08 Coffee export | 3,423 | held 4,816 | Amber risk with signed contract and buyer advance; security requested; no raise due to over funds. | statement: drawn rising from 3141 to 3382; features: code_risk_band amber, lot 1997, security requested; notes: contract and buyer advance seen; security requested | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 36 a week / last year's rise over the same weeks 0 / purchase lot 1997, rated amber: rais; funds: desk exposure would be 74536, limit 65836; cut to 4816 |
| B10 Civil works supplies | 4,467 | 8,088 → 6,066 | Amber risk with approved certificates; hold limit; no raise due to over funds. | statement: drawn rising from 4816 to 8390; features: code_risk_band amber, approved certificates; notes: hold limit; no raise due to over funds | free_funds: raises need 6542 but only -9575 is free: unused room trimmed 8088 -> 5138 (uses 55%); move_size: asked 5138 is more than 25% from 8088; cut to 6066 |

### Week 10

Funds 65,836, unallocated -8,165 at the opening. Limits proposed by: models.

- Visit B04 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B05 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 5,256 | held 4,930 | Amber risk with steady receipts but over funds forbids raise; limit trimmed to drawn to avoid weeks over limit. | util 1.07, weeks_over_limit 2, suppliers_waiting 753; drawn 5256 above limit 4930; code_risk_band amber | feed_need: suppliers waiting 753.0 / weeks over limit 2.0 / drawn growing 905 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 6610 is more than 25% from 4930; cut to 6162; funds: desk exposure would be 73391, limit 65836; cut to 5256; desk: the desk refused: over_the_desk_funds |
| B03 Metal works | 5,796 | held 5,863 | Amber risk with falling receipts and security needed; no raise due to over funds; hold limit at drawn. | code_risk_band amber; drawn 5796; util 0.99 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 100 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; group_cap: group Desta family would be 18154, limit 17275; cut to 5863 |
| B05 Coffee export | 5,813 | held 6,020 | Amber risk coffee export with contract ready; security requested; no raise due to over funds; limit trimmed to drawn. | code_risk_band amber; drawn 5813; contract ready | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 42 a week / last year's rise over the same weeks 21 / purchase lot 2003, rated amber: rai; move_size: asked 8621 is more than 25% from 6020; cut to 7525; funds: desk exposure would be 73990, limit 65836; cut to 6020 |
| B08 Coffee export | 3,450 | held 4,816 | Green risk coffee export with signed contract and buyer advance; fund lots but no raise due to over funds; limit trimmed to drawn. | code_risk_band green; drawn 3450; contract signed | keep_fed: asked 3450 is under what it will need 5992 (drawn 3450 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 33 a week / last year's rise over the same weeks 0 / purchase lot 1997, rated green: rais; funds: desk exposure would be 73661, limit 65836; cut to 4816 |
| B10 Civil works supplies | 890 | 6,066 → 4,550 | Green risk civil works with approved certificates; hold limit at drawn; no raise due to over funds. | code_risk_band green; approved certificates; drawn 890 below limit 6066 | free_funds: raises need 6300 but only -8165 is free: unused room trimmed 6066 -> 1024 (uses 15%); move_size: asked 1024 is more than 25% from 6066; cut to 4550 |

### Week 11

Funds 65,836, unallocated -6,323 at the opening. Limits proposed by: models.

- Visit B03 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B01 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 4,878 | held 4,930 | Amber risk with steady receipts and utilization near 1; no raise due to desk over funds and trimmed to drawn to avoid stop. | features.util 0.99, drawn 4878, weeks_over_limit 0; code_risk_band amber; notes: steady receipts; no raise due to over funds | keep_fed: asked 4878 is under what it will need 6841 (drawn 4878 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 447 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; move_size: asked 6841 is more than 25% from 4930; cut to 6162; funds: desk exposure would be 72253, limit 65836; cut to 4930 |
| B03 Metal works | 5,837 | held 5,863 | Amber risk with slight credit falls and security needed; no raise due to desk over funds. | features.util 1.0, drawn 5837; code_risk_band amber; notes: security needed; no raise due to over funds | keep_fed: asked 5837 is under what it will need 6421 (drawn 5837 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o |
| B05 Coffee export | 5,863 | held 6,020 | Amber risk coffee exporter with contract ready; security requested; no raise due to desk over funds. | features.util 0.97, drawn 5863; code_risk_band amber; notes: contract ready; security requested; no raise due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 44 a week / last year's rise over the same weeks 0 / purchase lot 2003, rated amber: rais; move_size: asked 8653 is more than 25% from 6020; cut to 7525; funds: desk exposure would be 72526, limit 65836; cut to 6020 |
| B08 Coffee export | 3,494 | held 4,816 | Green risk coffee exporter with contract and buyer advance; security requested; no raise due to desk over funds. | features.util 0.73, drawn 3494; code_risk_band green; notes: contract and buyer advance; security requested; no raise due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 38 a week / last year's rise over the same weeks 0 / purchase lot 1997, rated green: rais; move_size: asked 6041 is more than 25% from 4816; cut to 6020; funds: desk exposure would be 72225, limit 65836; cut to 4816 |
| B10 Civil works supplies | 695 | 4,550 → 3,412 | Amber risk civil works with approved certificates; hold limit at drawn; no raise due to desk over funds. | features.util 0.15, drawn 695; code_risk_band amber; notes: approved certificates; hold limit; no raise | free_funds: raises need 5769 but only -6323 is free: unused room trimmed 4550 -> 800 (uses 15%); move_size: asked 800 is more than 25% from 4550; cut to 3412 |

### Week 12

Funds 65,836, unallocated -5,185 at the opening. Limits proposed by: models.

- Visit B10 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B08 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 3,587 | 4,930 → 3,946 | Green risk with steady receipts and no request; no raise allowed due to desk over funds. | statement: steady receipts around 1100-2300 weekly, drawn rising then trimmed to drawn; features: utilization 0.73, weeks_over_limit 0, no suppliers waiting; notes: steady school supplies; no raise due to over funds | keep_fed: asked 3587 is under what it will need 3946 (drawn 3587 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o |
| B08 Coffee export | 3,524 | held 4,816 | Green risk coffee export with signed contract and buyer's advance; fund lots but no raise due to desk over funds. | statement: drawn steady around 3242-3494, contract and buyer advance confirmed; features: lot 1997, utilization 0.73, no weeks over limit; notes: coffee export with buyer advance; security requested; no raise | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 36 a week / last year's rise over the same weeks 0 / purchase lot 1997, rated green: rais; move_size: asked 6074 is more than 25% from 4816; cut to 6020; funds: desk exposure would be 70388, limit 65836; cut to 4816 |
| B10 Civil works supplies | 532 | 3,412 → 2,559 | Amber risk civil works with approved certificates; hold limit at drawn; no raise. | statement: drawn dropped from 6685 to 532, approved certificates shown; features: utilization 0.16, credit falls in a row 3, no suppliers waiting; notes: civil works with approved certificates; hold limit at drawn | free_funds: raises need 1258 but only -5185 is free: unused room trimmed 695 -> 612 (uses 16%); move_size: asked 612 is more than 25% from 3412; cut to 2559 |

### Week 13

Funds 65,836, unallocated -3,348 at the opening. Limits proposed by: models.

- Visit B04 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B05 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 School supplies | 2,312 | 3,946 → 2,960 | Green risk with steady receipts and no new spend; trimmed to drawn due to desk over funds and to avoid stop. | statement: steady receipts w5-w11, drawn rising then trimmed; features: util 0.59, weeks_over_limit 0, no suppliers waiting; notes: steady school supplies; trimmed to drawn; no raise due to over funds | keep_fed: asked 2312 is under what it will need 2544 (drawn 2312 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; move_size: asked 2544 is more than 25% from 3946; cut to 2960 |
| B05 Coffee export | 4,146 | held 6,020 | Amber risk coffee export with contract and buyer advance; security requested; no raise due to desk over funds. | statement: drawn steady around 5800-5900; features: lot 2003, drawn_only_up true, code_risk_band amber; notes: contract ready; security requested; no raise due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -408 a week / last year's rise over the same weeks 0 / purchase lot 2003, rated amber: ra; funds: desk exposure would be 68302, limit 65836; cut to 6020 |
| B08 Coffee export | 3,555 | held 4,816 | Green risk coffee export with contract and buyer advance; security requested; no raise due to desk over funds. | statement: drawn steady around 3500; features: lot 1997, code_risk_band green; notes: contract and buyer advance; security requested; no raise due to over funds | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 33 a week / last year's rise over the same weeks 0 / purchase lot 1997, rated green: rais; move_size: asked 6108 is more than 25% from 4816; cut to 6020; funds: desk exposure would be 68762, limit 65836; cut to 4816 |
| B10 Civil works supplies | 400 | 2,559 → 1,919 | Amber risk civil works with approved certificates; hold limit at drawn due to desk over funds; no raise until bureau pays. | statement: drawn falling to 400 with approved certificates; features: credits_change -0.55, swing 3.07, code_risk_band amber; notes: approved certificates; hold limit at drawn; no raise | keep_fed: asked 400 is under what it will need 441 (drawn 400 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut only; move_size: asked 441 is more than 25% from 2559; cut to 1919 |
