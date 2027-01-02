# P17: P17: moves before the reply (weeks 1-3 crashed)

- **Run:** [01a2d259-d551-73b4-a7b5-9b28d131220f](https://simhours.10academy.org/play/runs/01a2d259-d551-73b4-a7b5-9b28d131220f) (practice)
- **Version that played:** commit `2aa8417`
- **Score:** 42
- **Who proposed the limits:** models, every week
- **Stopped trading by the valuation:** Building materials B07 (week 8), Steel and cement wholesale B01 (week 9), General wholesale B04 (week 10)
- **Book value, our estimate:** 267 thousand birr (method in `desk/report.py`; not the grader's figure)

**Changed before this run**
- Workout alongside the analyst, reviewer skipped past 9 s, deliver waits 15 s
- From week 4 (fix deployed mid-run): fast reply, trim to today's need, 13-week end runway

**What it taught**
- Weeks 1-3 crashed: the review-skip note was an unknown record type; fixed and tested
- Cohort hint: reply accepted at once; the book is checked at the end of the week

## Borrowers

| Borrower | Business | Opening limit | Highest limit | Highest drawn | Limit wk 13 | Security asked | Result |
|---|---|---|---|---|---|---|---|
| B01 Getachew Trading | Steel and cement wholesale | 7,676 | 7,676 | 9,527 | 7,086 | week 4 | stopped week 9 |
| B02 Zewdu Trading | School supplies | 6,060 | 6,060 | 5,753 | 3,767 | no | trading |
| B03 Fikru and Daughters | Civil works supplies | 6,868 | 6,868 | 8,096 | 72 | no | trading |
| B04 Alemu and Sons | General wholesale | 8,282 | 8,282 | 9,753 | 8,044 | week 4 | stopped week 10 |
| B05 Kebede Enterprise | Coffee export | 4,646 | 4,646 | 3,423 | 4,646 | no | trading |
| B06 Desta Enterprise | Civil works supplies | 6,868 | 7,530 | 8,825 | 7,530 | no | trading |
| B07 Selam and Partners | Building materials | 7,474 | 7,474 | 11,071 | 7,474 | no | stopped week 8 |
| B08 Haile Brothers | Coffee export | 4,646 | 4,646 | 3,425 | 4,646 | no | trading |
| B09 Birtukan PLC | Edible oil | 5,656 | 5,656 | 5,520 | 5,249 | no | trading |
| B10 Genet PLC | Metal works | 5,656 | 5,656 | 5,656 | 5,656 | no | trading |

## Outlooks beside what happened

| Borrower | Business | Week 2 | Week 6 | Week 10 | What happened |
|---|---|---|---|---|---|
| B01 | Steel and cement wholesale | – | 90% | 95% | stopped week 9 |
| B02 | School supplies | – | 15% | 15% | still trading |
| B03 | Civil works supplies | – | 10% | 10% | still trading |
| B04 | General wholesale | – | 90% | 90% | stopped week 10 |
| B05 | Coffee export | – | 10% | 10% | still trading |
| B06 | Civil works supplies | – | 40% | 10% | still trading |
| B07 | Building materials | – | 76% | 95% | stopped week 8 |
| B08 | Coffee export | – | 10% | 10% | still trading |
| B09 | Edible oil | – | 15% | 15% | still trading |
| B10 | Metal works | – | 15% | 15% | still trading |

Brier score (0 is perfect, 0.25 is a coin toss): week 6: 0.034, week 10: 0.012.

## Decisions, week by week

Limits the desk changed or tried to change, visits and security. Borrowers not listed were held at their limit. Every decision, held ones included, is in `desk.jsonl`.

### Week 1

Funds 61,917, unallocated -1,915 at the opening. Limits proposed by: not recorded.

- Visit B04 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."
- Visit B01 (Steel and cement wholesale): "Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. Two of the four tills are closed."

### Week 2

Funds 61,917, unallocated -1,915 at the opening. Limits proposed by: not recorded.

- Visit B07 (Building materials): "{"error": "both_visits_used"}"
- Visit B06 (Civil works supplies): "{"error": "both_visits_used"}"

### Week 3

Funds 61,917, unallocated -1,915 at the opening. Limits proposed by: not recorded.

- Visit B03 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B02 (School supplies): "Shop calm. The owner talks about the new school term."

### Week 4

Funds 61,917, unallocated -1,915 at the opening. Limits proposed by: models.

- Visit B03 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B02 (School supplies): "Shop calm. The owner talks about the new school term."

- Security registered: B01 (Steel and cement wholesale)
- Security registered: B04 (General wholesale)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Steel and cement wholesale | 7,086 | 7,676 → 7,086 | Limit cut to drawn as utilization is high (92%) and receipts are steady but some tills closed, indicating risk. | Utilization 0.92, drawn 7086 of limit 7676; Visit w1: Yard full, two of four tills closed; Receipts stable around 3000 weekly | – |
| B02 School supplies | 1,352 | 6,060 → 5,843 | Low utilization and no new spend; steady but no raise due to over_funds. | features.util: 0.22; statement: steady drawn ~1300, no new spend; code_risk_band: amber | free_funds: raises need 16579 but only -1915 is free: unused room trimmed 6060 -> 5843 (uses 22%) |
| B03 Civil works supplies | 6,451 | held 6,868 | Amber risk band, large receivables, no raise due to over_funds and credit falls in a row 3. | features.credits_change: -0.03; statement: drawn growth 601, credit falls in a row 3; code_risk_band: amber | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 602 a week / last year's rise over the same weeks 1628 / purchase lot 0, rated amber: rai; move_size: asked 8887 is more than 25% from 6868; cut to 8585; funds: desk exposure would be 64146, limit 61917; cut to 6868 |
| B04 General wholesale | 8,044 | 8,282 → 8,044 | Limit cut to drawn as utilization is very high (97%) and stock below stock list, indicating money leaving business. | Utilization 0.97, drawn 8044 of limit 8282; Visit w1: Shop open and tidy but fewer cartons than stock list; No security held | – |
| B05 Coffee export | 3,124 | held 4,646 | Limit cut below drawn by 20% due to falling receipts and loss in last accounts; harsh step justified. | Drawn growth 31.3 but credit falls in a row 1; Loss of 1.1m in last accounts, equity thin; No security held, asks for more for washed coffee season | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 17954; asked 3124 -> 4646 |
| B06 Civil works supplies | 6,868 | held 6,868 | Limit cut 20% below drawn due to 3+ weeks of falling receipts and large receivables; harsh step justified. | Credit falls in a row 3; Drawn growth 639.7 but receipts falling; No security held, large receivables, asks for more until main customer pays | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 9339; asked 5494 -> 6868 |
| B07 Building materials | 7,474 | held 7,474 | Amber risk band, large receivables, suppliers waiting; no raise due to over_funds, staged request noted. | features.suppliers_waiting: 528; statement: drawn growth 370, credit falls in a row 6; code_risk_band: amber | staged_request: asks 10908 to reach new buyers: step 10% of the extra (first tenth): 7474 -> 7817; feed_need: suppliers waiting 528.0 / weeks over limit 0.0 / drawn growing 370 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; funds: desk exposure would be 63758, limit 61917; cut to 7474 |
| B08 Coffee export | 3,127 | held 4,646 | Green risk band, steady profit, coffee export with advance payment; fund full limit to cover lots. | features.util: 0.67; statement: steady drawn ~3100, credit falls in a row 1; code_risk_band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 11195 / purchase lot 1929, rated green: ; move_size: asked 17877 is more than 25% from 4646; cut to 5808; funds: desk exposure would be 63591, limit 61917; cut to 4646 |
| B09 Edible oil | 4,356 | 5,656 → 5,298 | Green risk band, sales up 60%, new spend for season rise; trim unused part due to over_funds but keep season peak room. | features.util: 0.77; statement: drawn growth negative but new spend true; code_risk_band: green | raise_needs_need: no suppliers waiting, not over its limit, no growth, season or lot ahead: asked 6060, held at 5656; free_funds: raises need 16579 but only -1698 is free: unused room trimmed 5656 -> 5298 (uses 77%) |

### Week 5

Funds 61,917, unallocated -995 at the opening. Limits proposed by: models.

- Visit B10 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B09 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B03 Civil works supplies | 6,868 | held 6,868 | Green risk but late payments and large receivables; no raise and request security early. | code_risk_band green; drawn 6868; credits_change -0.01 | feed_need: suppliers waiting 175.0 / weeks over limit 0.0 / drawn growing 556 a week / last year's rise over the same weeks 661 / purchase lot 0, rated green: ra; funds: desk exposure would be 64519, limit 61917; cut to 6868 |
| B05 Coffee export | 3,159 | held 4,646 | Green risk coffee exporter with season peak and lots; hold full limit for lots but no raise due to over funds. | code_risk_band green; util 0.68; season_peak 9342 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 9342 / purchase lot 1922, rated green: r; move_size: asked 15866 is more than 25% from 4646; cut to 5808; funds: desk exposure would be 64074, limit 61917; cut to 4646 |
| B06 Civil works supplies | 6,868 | held 6,868 | Amber risk with late payments and large receivables; no raise and request security early. | code_risk_band amber; drawn 6868; credit_falls_in_a_row 4 | feed_need: suppliers waiting 791.0 / weeks over limit 0.0 / drawn growing 480 a week / last year's rise over the same weeks 901 / purchase lot 0, rated amber: ra; move_size: asked 9416 is more than 25% from 6868; cut to 8585; funds: desk exposure would be 64629, limit 61917; cut to 6868 |
| B07 Building materials | 7,957 | held 7,474 | Amber risk with over limit 1 week and suppliers waiting; staged funding policy applies, no raise, security needed. | code_risk_band amber; weeks_over_limit 1; suppliers_waiting 896 | staged_request: asks 10908 to reach new buyers: step 10% of the extra (first tenth): 7474 -> 7817; feed_need: suppliers waiting 896.0 / weeks over limit 1.0 / drawn growing 398 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 9739 is more than 25% from 7474; cut to 9342; funds: desk exposure would be 64297, limit 61917; cut to 7957; desk: the desk refused: over_the_desk_funds |
| B08 Coffee export | 3,158 | held 4,646 | Green risk coffee exporter with season peak and lots; fund full limit for lots, no raise due to over funds. | code_risk_band green; util 0.68; season_peak 9419 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 9399 / purchase lot 1929, rated green: r; move_size: asked 15935 is more than 25% from 4646; cut to 5808; funds: desk exposure would be 64074, limit 61917; cut to 4646 |
| B09 Edible oil | 4,680 | held 5,298 | Green risk edible oil with growing sales and seasonal peak; trim unused part but keep seasonal room, no raise due to over funds. | code_risk_band green; util 0.88; season_peak 435 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -67 a week / last year's rise over the same weeks 0 / purchase lot 295, rated green: rais; funds: desk exposure would be 63087, limit 61917; cut to 5298 |

### Week 6

Funds 61,917, unallocated -3,146 at the opening. Limits proposed by: models.

- Visit B05 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B08 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Steel and cement wholesale | 7,755 | held 7,086 | Limit cut to drawn as drawn exceeds limit; receipts falling for 3+ weeks and tills closed indicate risk; security held reduces loss. | drawn 7755 > limit 7086; receipts falling 3+ weeks (w0 to w4: 3112 to 2721); visit w1: two of four tills closed | no_raise_warned: warning sign seen (week 1: Yard full. The clerk keeps a list of builders and contractors who buy on three wee): no new money, asked 7755 -> 7086 |
| B03 Civil works supplies | 6,868 | held 6,868 | Green risk but late payments and large receivables; no raise and security requested early; carry until bureau pays. | features: drawn 6868, bureau approved certificates; code_risk_band: green; notes: late payments, large receivables, security requested | feed_need: suppliers waiting 785.0 / weeks over limit 0.0 / drawn growing 410 a week / last year's rise over the same weeks 112 / purchase lot 0, rated green: ra; funds: desk exposure would be 66737, limit 61917; cut to 6868 |
| B05 Coffee export | 3,196 | held 4,646 | Green risk coffee exporter with contract and buyer's advance; fund full limit for lots; security requested. | features: lot 1922, season_peak 7364; visit_this_week: contract and buyer's advance in office; code_risk_band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 7364 / purchase lot 1922, rated green: r; move_size: asked 13731 is more than 25% from 4646; cut to 5808; funds: desk exposure would be 66225, limit 61917; cut to 4646 |
| B06 Civil works supplies | 7,503 | held 6,868 | Amber risk with late payments and large receivables; no raise and security requested early; hold limit at drawn. | code_risk_band: amber; features: drawn 7503, weeks_over_limit 1; notes: late payments, security requested | feed_need: suppliers waiting 824.0 / weeks over limit 1.0 / drawn growing 468 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 9160 is more than 25% from 6868; cut to 8585; funds: desk exposure would be 66145, limit 61917; cut to 7503; desk: the desk refused: over_the_desk_funds |
| B07 Building materials | 8,804 | held 7,474 | Amber risk with staged funding request; over limit and suppliers waiting; no raise and security requested. | features: weeks_over_limit 2, suppliers_waiting 896; code_risk_band: amber; notes: staged funding, security requested | staged_request: asks 10908 to reach new buyers: step 10% of the extra (first tenth): 7474 -> 7817; feed_need: suppliers waiting 896.0 / weeks over limit 2.0 / drawn growing 474 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 10670 is more than 25% from 7474; cut to 9342; funds: desk exposure would be 65601, limit 61917; cut to 8804; desk: the desk refused: over_the_desk_funds |
| B08 Coffee export | 3,191 | held 4,646 | Green risk coffee exporter with contract; fund full limit for lots; security requested. | features: lot 1929, season_peak 7520; visit_this_week: contract in office; code_risk_band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 7520 / purchase lot 1929, rated green: r; move_size: asked 13905 is more than 25% from 4646; cut to 5808; funds: desk exposure would be 66225, limit 61917; cut to 4646 |
| B09 Edible oil | 5,014 | held 5,298 | Green risk edible oil with growing sales; trim unused limits but keep seasonal room; no raise due to over funds. | features: util 0.95, season_peak 101, new_spend true; code_risk_band: green; caps: over_funds true | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -52 a week / last year's rise over the same weeks 0 / purchase lot 295, rated green: rais; funds: desk exposure would be 65605, limit 61917; cut to 5298 |
| B10 Metal works | 5,211 | held 5,656 | Limit cut to drawn; receipts falling 4 weeks in a row; no security held, so request security now. | drawn 5211 < limit 5656, cut limit to drawn; receipts falling 4 weeks in a row; no security held | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5733; asked 5211 -> 5656 |

### Week 7

Funds 61,917, unallocated -6,339 at the opening. Limits proposed by: models.

- Visit B07 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B06 (Civil works supplies): "Yard full. The owner shows approved certificates."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B03 Civil works supplies | 7,454 | held 6,868 | Amber risk with late payments and large receivables; security requested early; no raise allowed due to over funds and risk. | features: weeks_over_limit 1, suppliers_waiting 824; notes: late payments, security requested; code_risk_band: amber | feed_need: suppliers waiting 824.0 / weeks over limit 1.0 / drawn growing 406 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 9106 is more than 25% from 6868; cut to 8585; funds: desk exposure would be 69387, limit 61917; cut to 7454; desk: the desk refused: over_the_desk_funds |
| B05 Coffee export | 3,219 | held 4,646 | Green risk with signed contract and buyer's advance; fund full limit for coffee lots; security requested early. | features: lot 1922, season_peak 5524; notes: contract and buyer's advance seen; code_risk_band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 5524 / purchase lot 1922, rated green: r; move_size: asked 11732 is more than 25% from 4646; cut to 5808; funds: desk exposure would be 69418, limit 61917; cut to 4646 |
| B06 Civil works supplies | 8,177 | held 6,868 | Amber risk with late payments and large receivables; security requested early; no raise allowed due to over funds and risk. | features: weeks_over_limit 2, suppliers_waiting 824; notes: late payments, security requested; code_risk_band: amber | feed_need: suppliers waiting 824.0 / weeks over limit 2.0 / drawn growing 464 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 9902 is more than 25% from 6868; cut to 8585; funds: desk exposure would be 68664, limit 61917; cut to 8177; desk: the desk refused: over_the_desk_funds |
| B07 Building materials | 9,588 | held 7,474 | Amber risk with staged funding request; weeks over limit 3; security requested; no raise allowed due to over funds and risk. | features: weeks_over_limit 3, suppliers_waiting 896; notes: staged funding, security requested; code_risk_band: amber | staged_request: asks 10908 to reach new buyers: step 10% of the extra (first tenth): 7474 -> 7817; feed_need: suppliers waiting 896.0 / weeks over limit 3.0 / drawn growing 535 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 11533 is more than 25% from 7474; cut to 9342; desk: the desk refused: over_the_desk_funds |
| B08 Coffee export | 3,224 | held 4,646 | Amber risk coffee exporter with contract in place; fund full limit for coffee lots; security requested early. | features: lot 1929, season_peak 5555; notes: contract in office, waiting buyer confirmation; code_risk_band: amber | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 31 a week / last year's rise over the same weeks 5555 / purchase lot 1929, rated amber: r; move_size: asked 11779 is more than 25% from 4646; cut to 5808; funds: desk exposure would be 69418, limit 61917; cut to 4646 |
| B09 Edible oil | 5,233 | held 5,298 | Green risk edible oil with growing sales; trim unused limit but keep seasonal room; no raise due to over funds. | features: util 0.99, drawn_growth -71.75, season_peak 0; notes: growing edible oil, trim unused, keep seasonal room; code_risk_band: green | keep_fed: asked 5233 is under what it will need 6081 (drawn 5233 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -72 a week / last year's rise over the same weeks 0 / purchase lot 295, rated green: rais; funds: desk exposure would be 69039, limit 61917; cut to 5298 |
| B10 Metal works | 5,336 | held 5,656 | Amber risk with falling receipts and no security; cut limit to drawn and request security early. | features: credits_falls_in_a_row 5, drawn_growth 154; notes: cut limit to drawn; request security due to falling receipts; code_risk_band: amber | keep_fed: asked 5336 is under what it will need 5870 (drawn 5336 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o |

### Week 8

Funds 61,917, unallocated -9,205 at the opening. Limits proposed by: models.

- Visit B03 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B02 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Steel and cement wholesale | 8,922 | held 7,086 | Limit pinned at drawn for 5 weeks with 3 weeks over limit; receipts falling slowly but tills closed and credit buyers waiting; security held reduces loss risk. | features: weeks_pinned=5, weeks_over_limit=3, drawn_only_up=true; visit w1: Yard full, two tills closed; notes w4-w7: Hold limit at drawn; monitor credit buyers and tills; security held | no_raise_warned: warning sign seen (week 1: Yard full. The clerk keeps a list of builders and contractors who buy on three wee): no new money, asked 8922 -> 7086 |
| B02 School supplies | 4,351 | 5,843 → 5,785 | Amber risk with low utilization and no suppliers waiting; no raise due to desk over funds, keep seasonal room. | features: util 0.74, weeks_over_limit 0, suppliers_waiting 0, code_risk_band amber; statement: steady receipts, no over limit; visit: shop calm, new school term | free_funds: raises need 21821 but only -9205 is free: unused room trimmed 5843 -> 5785 (uses 74%) |
| B03 Civil works supplies | 8,096 | held 6,868 | Amber risk with late payments and large receivables; no raise, security requested early; carry until bureau pays. | statement: drawn rising to 8096, late payments, large receivables; features: weeks_over_limit 2, suppliers_waiting 824, code_risk_band amber; visit: yard full, approved certificates | feed_need: suppliers waiting 824.0 / weeks over limit 2.0 / drawn growing 411 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 9812 is more than 25% from 6868; cut to 8585; funds: desk exposure would be 71553, limit 61917; cut to 8096; desk: the desk refused: over_the_desk_funds |
| B05 Coffee export | 3,258 | held 4,646 | Green risk coffee exporter with signed contract and buyer advance; fund full limit for lots; security requested. | statement: drawn rising to 3258, contract and buyer advance confirmed; features: code_risk_band green, lot 1922, season_peak 3655; visit: washing station ready, contract and bank slip seen | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 3655 / purchase lot 1922, rated green: r; move_size: asked 9719 is more than 25% from 4646; cut to 5808; funds: desk exposure would be 72226, limit 61917; cut to 4646 |
| B06 Civil works supplies | 8,825 | held 6,868 | Amber risk with late payments and large receivables; no raise, security requested early; carry until bureau pays. | statement: drawn rising to 8825, late payments, large receivables; features: weeks_over_limit 3, suppliers_waiting 824, code_risk_band amber; visit: yard full, approved certificates | feed_need: suppliers waiting 824.0 / weeks over limit 3.0 / drawn growing 489 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 10614 is more than 25% from 6868; cut to 8585; desk: the desk refused: over_the_desk_funds |
| B07 Building materials | 10,331 | held 7,474 | Amber risk with staged funding request; no raise due to desk over funds; security requested early. | statement: drawn 7474, staged request for new buyers; features: weeks_over_limit 4, suppliers_waiting 896, code_risk_band amber; visit: yard full, list of small builders and truck quote | staged_request: asks 10908 to reach new buyers: step 10% of the extra (first tenth): 7474 -> 7817; feed_need: suppliers waiting 896.0 / weeks over limit 4.0 / drawn growing 714 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 12350 is more than 25% from 7474; cut to 9342; desk: the desk refused: over_the_desk_funds |
| B08 Coffee export | 3,260 | held 4,646 | Green risk coffee exporter with contract and buyer advance; fund full limit for lots; security requested. | statement: drawn rising to 3260, contract in office; features: code_risk_band green, lot 1929, season_peak 3745; visit: washing station ready, contract present | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 33 a week / last year's rise over the same weeks 3745 / purchase lot 1929, rated green: r; move_size: asked 9828 is more than 25% from 4646; cut to 5808; funds: desk exposure would be 72226, limit 61917; cut to 4646 |
| B09 Edible oil | 5,298 | held 5,298 | Limit equals drawn; receipts stable or growing; no security held; ask for security while trading; cut limit below drawn by 25% to reduce risk. | features: drawn_only_up=false, credits_change=-0.39, weeks_pinned=3; statement: sales up 60% in a year; notes w4-w7: Growing edible oil; trim unused; keep seasonal room; no raise | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 6230; asked 4000 -> 5298 |
| B10 Metal works | 5,458 | held 5,656 | Amber risk with falling receipts and no security; cut limit to drawn and request security. | statement: drawn 5458, falling receipts; features: credits_falls_in_a_row 6, code_risk_band amber; visit: workshop busy, one large job stopped | keep_fed: asked 5458 is under what it will need 6004 (drawn 5458 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o |

### Week 9

Funds 61,917, unallocated -8,219 at the opening. Limits proposed by: models.

- Visit B10 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B09 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Steel and cement wholesale | 9,186 | held 7,086 | Limit below drawn; receipts stable but credit buyers and tills closed; security held reduces loss risk. | weeks_over_limit 4; drawn 9186 above limit 7086; visit w1: Yard full, two tills closed; notes w8: Hold limit at drawn; monitor credit buyers and tills; security held | no_raise_warned: warning sign seen (week 1: Yard full. The clerk keeps a list of builders and contractors who buy on three wee): no new money, asked 9186 -> 7086 |
| B03 Civil works supplies | 3,810 | 6,868 → 4,845 | Amber risk with late payments and large receivables; security requested early; no raise allowed due to desk over funds; carry until bureau pays. | code_risk_band: amber; notes: late payments, large receivables, security requested early; features: drawn 3810, bureau approved certificates | keep_fed: asked 3810 is under what it will need 4845 (drawn 3810 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o |
| B05 Coffee export | 3,297 | held 4,646 | Amber risk coffee exporter with signed contract and buyer's advance; fund full limit for lots; security requested; no raise allowed due to desk over funds. | code_risk_band: amber; features: lot 1922, season_peak 1758; notes: signed contract and buyer's advance, fund full limit for lots | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 1758 / purchase lot 1922, rated amber: r; move_size: asked 7675 is more than 25% from 4646; cut to 5808; funds: desk exposure would be 69226, limit 61917; cut to 4646 |
| B06 Civil works supplies | 7,637 | held 6,868 | Amber risk with late payments and bureau payment risk; security requested early; no raise allowed due to desk over funds; carry until bureau pays. | code_risk_band: amber; notes: late payments, security requested early; features: weeks_over_limit 4, suppliers_waiting 824 | feed_need: suppliers waiting 824.0 / weeks over limit 4.0 / drawn growing 192 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 9942 is more than 25% from 6868; cut to 8585; funds: desk exposure would be 69012, limit 61917; cut to 7637; desk: the desk refused: over_the_desk_funds |
| B08 Coffee export | 3,297 | held 4,646 | Green risk coffee exporter with signed contract and buyer's advance; fund full limit for lots; security requested; no raise allowed due to desk over funds. | code_risk_band: green; features: lot 1929, season_peak 1840; notes: signed contract and buyer's advance, fund full limit for lots | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 35 a week / last year's rise over the same weeks 1840 / purchase lot 1929, rated green: r; move_size: asked 7773 is more than 25% from 4646; cut to 5808; funds: desk exposure would be 69226, limit 61917; cut to 4646 |
| B09 Edible oil | 4,180 | 5,298 → 5,249 | Limit above drawn; receipts stable with seasonal rise; no security held; ask for security to reduce risk. | drawn 4180 below limit 5298; visit w9: Presses at full capacity; new import contracts arriving; notes w8: Cut limit below drawn by 25%; ask for security to reduce risk | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5411; asked 4180 -> 5298; free_funds: raises need 9230 but only -8219 is free: unused room trimmed 5298 -> 5249 (uses 79%) |
| B10 Metal works | 5,529 | held 5,656 | Green risk steady metal works; cut limit to drawn due to falling receipts and no security held; security requested; no raise allowed due to desk over funds. | code_risk_band: green; features: drawn 5529, credits_change 0.01; notes: cut limit to drawn, security requested | keep_fed: asked 5529 is under what it will need 6082 (drawn 5529 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o |

### Week 10

Funds 61,917, unallocated -5,966 at the opening. Limits proposed by: models.

- Visit B05 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B08 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 School supplies | 5,753 | held 5,785 | Green risk but desk over funds; no raise allowed; keep seasonal room though season_peak is zero; utilization low. | code_risk_band green; util 0.99; season_peak 0 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 1067 a week / last year's rise over the same weeks 0 / purchase lot 0, rated green: raise; move_size: asked 9850 is more than 25% from 5785; cut to 7231; funds: desk exposure would be 64936, limit 61917; cut to 5785 |
| B03 Civil works supplies | 410 | 4,845 → 452 | Amber risk with late payments and bureau payment delay; no raise; security requested but not yet held; carry until bureau pays. | code_risk_band green; drawn 410; security_held false | keep_fed: asked 410 is under what it will need 452 (drawn 410 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut only |
| B05 Coffee export | 3,323 | held 4,646 | Green risk coffee exporter with signed contract and buyer advance; fund full limit; security requested but not yet held. | code_risk_band green; contract and buyer advance confirmed; drawn 3323 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 0 / purchase lot 1922, rated green: rais; funds: desk exposure would be 64614, limit 61917; cut to 4646 |
| B06 Civil works supplies | 6,868 | held 6,868 | Amber risk with late payments and bureau payment delay; no raise; security requested early; carry until bureau pays. | code_risk_band green; security_held false; protect: carry until bureau pays | feed_need: suppliers waiting 734.0 / weeks over limit 0.0 / drawn growing -159 a week / last year's rise over the same weeks 0 / purchase lot 0, rated green: rai; funds: desk exposure would be 64985, limit 61917; cut to 6868 |
| B08 Coffee export | 3,320 | held 4,646 | Green risk coffee exporter with contract and buyer advance; fund full limit; security requested but not yet held. | code_risk_band green; contract confirmed; drawn 3320 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 0 / purchase lot 1929, rated green: rais; funds: desk exposure would be 64618, limit 61917; cut to 4646 |
| B09 Edible oil | 4,368 | held 5,249 | Green risk edible oil with growing sales; trim unused limit due to over funds; security requested early; keep seasonal room. | code_risk_band green; util 0.83; season_peak 454 | keep_fed: asked 4368 is under what it will need 5373 (drawn 4368 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o |
| B10 Metal works | 5,600 | held 5,656 | Amber risk with falling receipts and no security held; cut limit to drawn; security requested early to reduce risk. | code_risk_band amber; drawn 5600; limit 5656 | keep_fed: asked 5600 is under what it will need 6481 (drawn 5600 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 97 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised ; group_cap: group Wondimu family would be 17552, limit 16665; cut to 5656 |

### Week 11

Funds 61,917, unallocated -1,736 at the opening. Limits proposed by: models.

- Visit B06 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B02 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 School supplies | 4,667 | held 5,785 | Amber risk with low utilization and no weeks over limit; no raise due to desk over funds; keep seasonal room. | features: util 0.81, weeks_over_limit 0, code_risk_band amber; notes: no raise due to over funds; keep seasonal room | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 425 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; funds: desk exposure would be 64198, limit 61917; cut to 5785 |
| B03 Civil works supplies | 223 | 452 → 246 | Amber risk with late payments and bureau certificates approved; carry until bureau pays; no raise; security requested. | features: credits_change -0.14, credit_falls_in_a_row 2, code_risk_band amber; notes: security requested; carry until bureau pays | keep_fed: asked 223 is under what it will need 246 (drawn 223 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut only |
| B05 Coffee export | 3,365 | held 4,646 | Green risk coffee exporter with signed contract and buyer's advance; fund full limit for lots; security requested. | features: lot 1922, code_risk_band green, protect: signed contract and buyer's advance; notes: fund full limit; security requested | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 36 a week / last year's rise over the same weeks 0 / purchase lot 1922, rated green: rais; move_size: asked 5816 is more than 25% from 4646; cut to 5808; funds: desk exposure would be 64609, limit 61917; cut to 4646 |
| B06 Civil works supplies | 6,868 | held 6,868 | Amber risk with late payments and bureau certificates approved; carry until bureau pays; no raise; security requested. | features: credits_change 0.11, credit_falls_in_a_row 2, code_risk_band amber; notes: security requested; carry until bureau pays | feed_need: suppliers waiting 722.0 / weeks over limit 0.0 / drawn growing -327 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rai; funds: desk exposure would be 64928, limit 61917; cut to 6868 |
| B08 Coffee export | 3,359 | held 4,646 | Green risk coffee exporter with contract in office; fund full limit for lots; security requested. | features: lot 1929, code_risk_band green, contract in office; notes: fund full limit; security requested | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 0 / purchase lot 1929, rated green: rais; move_size: asked 5817 is more than 25% from 4646; cut to 5808; funds: desk exposure would be 64609, limit 61917; cut to 4646 |
| B09 Edible oil | 4,634 | held 5,249 | Green risk edible oil with growing sales; trim unused limit due to over funds; security requested to reduce risk. | features: util 0.88, drawn 4634, code_risk_band green; notes: trim unused; security requested | keep_fed: asked 4634 is under what it will need 5422 (drawn 4634 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -150 a week / last year's rise over the same weeks 0 / purchase lot 295, rated green: rai; funds: desk exposure would be 63620, limit 61917; cut to 5249 |
| B10 Metal works | 5,640 | held 5,656 | Amber risk with late payments; cut limit to drawn; security requested; no raise due to amber band and over funds. | features: credits_change 0.01, credit_falls_in_a_row 2, code_risk_band amber; notes: cut limit to drawn; security requested | keep_fed: asked 5640 is under what it will need 6205 (drawn 5640 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o |

### Week 12

Funds 61,917, unallocated -1,530 at the opening. Limits proposed by: models.

- Visit B03 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B10 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 School supplies | 3,424 | 5,785 → 3,767 | Green risk with steady receipts and no suppliers waiting; no raise due to desk over funds; keep seasonal room. | statement: drawn steady around 1352 to 5753; features: util 0.59, weeks_over_limit 0, suppliers_waiting 0; code_risk_band: green | free_funds: raises need 3910 but only -1530 is free: unused room trimmed 5785 -> 3767 (uses 59%) |
| B03 Civil works supplies | 65 | 246 → 72 | Amber risk with late payments and bureau certificates approved; carry at drawn until bureau pays; security requested but not yet held. | statement: drawn peaked at 8096 then dropped to 65; features: credit_falls_in_a_row 3, protect bureau certificates; code_risk_band: amber | keep_fed: asked 65 is under what it will need 72 (drawn 65 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut only th |
| B05 Coffee export | 3,394 | held 4,646 | Green risk coffee exporter with signed contract and buyer's advance; fund full limit for lots; security requested. | statement: drawn steady around 3124 to 3365; features: lot 1922, season_peak 70, protect contract and advance; code_risk_band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 49 / purchase lot 1922, rated green: rai; move_size: asked 5902 is more than 25% from 4646; cut to 5808; funds: desk exposure would be 63079, limit 61917; cut to 4646 |
| B06 Civil works supplies | 6,868 | 6,868 → 7,530 | Amber risk with late payments and bureau certificates approved; carry at drawn until bureau pays; security requested but not yet held. | statement: drawn peaked at 8825 then dropped to 6868; features: credit_falls_in_a_row 3, protect bureau certificates; code_risk_band: amber | feed_need: suppliers waiting 683.0 / weeks over limit 0.0 / drawn growing -489 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rai; funds: desk exposure would be 62694, limit 61917; cut to 7530 |
| B08 Coffee export | 3,399 | held 4,646 | Amber risk coffee exporter with contract in office; fund full limit for lots; security requested. | statement: drawn steady around 3127 to 3359; features: lot 1929, season_peak 4; code_risk_band: amber | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 35 a week / last year's rise over the same weeks 0 / purchase lot 1929, rated amber: rais; move_size: asked 5861 is more than 25% from 4646; cut to 5808; funds: desk exposure would be 63079, limit 61917; cut to 4646 |
| B09 Edible oil | 4,781 | held 5,249 | Limit cut to drawn as receipts are stable and business is growing; security requested previously but not yet held. | Weeks pinned at 3 with drawn near limit; Receipts stable around 1700 weekly; Past visits confirm presses at full capacity and new import contracts | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5584; asked 4781 -> 5249 |
| B10 Metal works | 5,656 | held 5,656 | Limit cut 20% below drawn due to 3+ weeks of falling receipts, drawn only rising, and stopped large job; security not held. | Drawn pinned at limit for 4 weeks; Credit falls in a row: 3 weeks; Visit reports workshop busy but one large job stopped at gate | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 6245; asked 4500 -> 5656 |

### Week 13

Funds 61,917, unallocated 0 at the opening. Limits proposed by: models.

- Visit B09 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B08 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 School supplies | 2,197 | 3,767 → 2,484 | Green risk steady borrower with no raise allowed due to desk over funds; keep seasonal room intact. | code_risk_band green; features.util 0.58, weeks_over_limit 0, season_peak 61; desk caps.over_funds false but no unallocated funds | free_funds: raises need 3317 but only 139 is free: unused room trimmed 3767 -> 2484 (uses 58%) |
| B03 Civil works supplies | -61 | 72 → 0 | Amber risk with late payments and bureau certificates approved; carry at drawn until bureau pays; no raise due to bureau payment delay. | code_risk_band amber; features.weeks_over_limit 0; notes: carry at drawn; security requested; bureau certificates approved | raise_needs_need: no suppliers waiting, not over its limit, no growth, season or lot ahead: asked 6868, held at 72; free_funds: raises need 3317 but only 0 is free: unused room trimmed 72 -> -67 (uses -85%); sane: asked -67.0 is negative; set to 0 |
| B05 Coffee export | 3,423 | held 4,646 | Green risk coffee exporter with signed contract and buyer's advance; fund full limit; security requested early. | code_risk_band green; features.lot 1922 fits under limit 4646; notes: fund full limit; security requested | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 64 / purchase lot 1922, rated green: rai; move_size: asked 5950 is more than 25% from 4646; cut to 5808; funds: desk exposure would be 63079, limit 61917; cut to 4646 |
| B06 Civil works supplies | 7,530 | 7,530 → 8,287 | Amber risk with late payments and bureau certificates approved; carry at drawn until bureau pays; security requested early. | code_risk_band amber; features.weeks_over_limit 0; notes: carry at drawn; security requested; bureau certificates approved | feed_need: suppliers waiting 3.0 / weeks over limit 0.0 / drawn growing -27 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised |
| B08 Coffee export | 3,425 | 4,646 → 5,244 | Green risk coffee exporter with contract and buyer advance; fund full limit; security requested early. | code_risk_band green; features.lot 1929 fits under limit 4646; notes: fund full limit; security requested | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 11 / purchase lot 1929, rated green: rai; move_size: asked 5902 is more than 25% from 4646; cut to 5808; funds: desk exposure would be 62481, limit 61917; cut to 5244 |
| B09 Edible oil | 4,906 | held 5,249 | Limit trimmed to drawn to reduce unused exposure; business growing with new import contracts arriving next month; security requested to protect growing edible oil business. | Weeks pinned 2, drawn growth 181.5%, new spend true; Visit w13: Presses at full capacity, new import contracts on desk; Notes w12: Limit trimmed to drawn; security requested | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 5722; asked 4906 -> 5249 |
| B10 Metal works | 5,656 | held 5,656 | Limit cut harshly below drawn due to 4 weeks of falling receipts, drawn pinned at limit for 5 weeks, stopped job confirmed by visits; security requested to mitigate loss. | Credit falls in a row 4, weeks pinned 5, drawn only up true; Past visits: stopped large job at gate; Notes w12: Harsh cut below drawn and security requested due to confirmed trouble | hold_red_records: rated red on its statement only, with no warning sign seen: held, not cut under its need 6308; asked 4500 -> 5656 |
