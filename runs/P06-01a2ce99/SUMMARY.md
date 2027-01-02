# P06: v4 desk funds, season, lots, lessons

- **Run:** [01a2ce99-704e-7162-9ac5-a346eff2a3c9](https://simhours.10academy.org/play/runs/01a2ce99-704e-7162-9ac5-a346eff2a3c9) (practice)
- **Version that played:** commit `1bd3fa4`
- **Score:** 0
- **Who proposed the limits:** models, every week
- **Stopped trading by the valuation:** Building materials B02 (week 7), Civil works supplies B03 (week 7), Steel and cement wholesale B08 (week 8), General wholesale B05 (week 17), Coffee export B04 (week 18)
- **Book value, our estimate:** -14,667 thousand birr (method in `desk/report.py`; not the grader's figure)

**Changed before this run**
- Free funds from the desk's own unallocated figure; a raise is held while it is 0 or less
- A desk answer with an error (over_the_desk_funds) is a failed move, not a recorded one
- Raises ranked by urgency: weeks over the limit, then suppliers waiting
- Last year's statements (weeks -52..-21): seasonal rise ahead and last year's peak guard cuts; purchase lot for coffee and oil
- Closed-file lessons in the analyst, workout and reviewer prompts; warning signs in visits rate red
- Reply to a tick within 8 s

**What it taught**
- 5 stopped (was 4): B02, B03, B08 in the quarter; B05 week 17, B04 week 18
- The seasonal borrower (B07 school supplies) survived this time: last year's peak kept its room
- feed_need raised the two failing wholesalers (B05, B08) because their drawn was growing: their receipts were flat (B05) or down 17% (B08)
- The workout agent cut the coffee exporter with a confirmed buyer's advance (B04) to drawn: its lots no longer fit and it stopped after the quarter
- The borrower asking to sell to small builders (B02) was cut to drawn; closed file 2 says a tenth first, then steps
- The model planned visits badly: B02 seen 9 times, B01, B07, B10 never, B05 only in week 10
- Same borrower types as P05 with the ids shuffled: general wholesale asking for branches and steel wholesale both stopped again
- no_answer came back on 5 weeks although every reply went out within 8 s: no_answer is not the reply time
- Week 1: an event stream held open by pings hung the open thread and a second session on the token was refused; redone by hand

## Borrowers

| Borrower | Business | Opening limit | Highest limit | Highest drawn | Limit wk 13 | Security asked | Result |
|---|---|---|---|---|---|---|---|
| B01 Zewdu Trading | Coffee export | 5,009 | 5,766 | 3,710 | 5,766 | no | trading |
| B02 Yonas PLC | Building materials | 8,058 | 8,058 | 10,352 | 7,434 | week 2 | stopped week 7 |
| B03 Worku and Partners | Civil works supplies | 7,405 | 7,405 | 8,806 | 6,152 | week 2 | stopped week 7 |
| B04 Alemu and Sons | Coffee export | 5,009 | 5,009 | 3,372 | 3,372 | week 6 | stopped week 18 |
| B05 Selam and Partners | General wholesale | 8,929 | 10,317 | 10,317 | 10,317 | no | stopped week 17 |
| B06 Genet PLC | Civil works supplies | 7,405 | 7,405 | 8,485 | 3,124 | week 12 | trading |
| B07 Fikru and Daughters | School supplies | 6,534 | 6,534 | 5,517 | 4,300 | no | trading |
| B08 Mulu Business | Steel and cement wholesale | 8,276 | 8,710 | 11,322 | 8,710 | no | stopped week 8 |
| B09 Lemlem PLC | Metal works | 6,098 | 6,098 | 5,976 | 6,013 | no | trading |
| B10 Kebede Enterprise | Edible oil | 6,098 | 8,391 | 8,137 | 8,391 | no | trading |

## Outlooks beside what happened

| Borrower | Business | Week 2 | Week 6 | Week 10 | What happened |
|---|---|---|---|---|---|
| B01 | Coffee export | 5% | 5% | 5% | still trading |
| B02 | Building materials | 30% | 25% | 25% | stopped week 7 |
| B03 | Civil works supplies | 35% | 30% | 30% | stopped week 7 |
| B04 | Coffee export | 30% | 20% | 20% | stopped week 18 |
| B05 | General wholesale | 5% | 5% | 20% | stopped week 17 |
| B06 | Civil works supplies | 25% | 25% | 25% | still trading |
| B07 | School supplies | 15% | 15% | 15% | still trading |
| B08 | Steel and cement wholesale | 5% | 5% | 5% | stopped week 8 |
| B09 | Metal works | 30% | 30% | 30% | still trading |
| B10 | Edible oil | 5% | 5% | 5% | still trading |

Brier score (0 is perfect, 0.25 is a coin toss): week 2: 0.339, week 6: 0.368, week 10: 0.342.

## Decisions, week by week

Limits the desk changed or tried to change, visits and security. Borrowers not listed were held at their limit. Every decision, held ones included, is in `desk.jsonl`.

### Week 1

Funds 69,509, unallocated 688 at the opening. Limits proposed by: models.

- Visit B02 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B03 (Civil works supplies): "Yard full. The owner shows certificates. The last one isn't countersigned."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,267 | 5,009 → 5,766 | Steady receipts near drawn, green risk band, coffee export with season peak needs room for lots. | statement: weekly receipts stable around 160-168, drawn stable ~185; features: utilization 0.65, season_peak 12148, lot 2055; code_risk_band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 10081 / purchase lot 2055, rated green: r; move_size: asked 16944 is more than 25% from 5009; cut to 6261; funds: desk exposure would be 70004, limit 69509; cut to 5766 |
| B03 Civil works supplies | 5,336 | held 7,405 | Amber risk, late payments and large receivables confirmed; no raise, security needed early. | statement: credits_change -0.01, credit_falls_in_a_row 4; visit: yard full, certificates shown but last not countersigned; code_risk_band: amber | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 3066 / purchase lot 0, rated amber: raise; funds: desk exposure would be 71347, limit 69509; cut to 7405 |
| B04 Coffee export | 3,267 | held 5,009 | Green risk but confirms loss, late payments, and thin equity; no raise to avoid risk. | statement: receipts stable, credits_change 3.06; file: confirms loss, late payments, thin equity; code_risk_band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 10222 / purchase lot 2080, rated green: r; move_size: asked 17126 is more than 25% from 5009; cut to 6261; funds: desk exposure would be 70761, limit 69509; cut to 5009 |
| B05 General wholesale | 8,167 | 8,929 → 9,107 | Green risk, high utilization, steady profit and timely payments; no change. | statement: stable receipts and drawn, utilization 0.91; file: confirms profit increase and timely payments; code_risk_band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 112 / purchase lot 0, rated green: raised |
| B06 Civil works supplies | 5,009 | held 7,405 | Amber risk, late payments and large receivables; no raise, security needed early. | statement: credits_change -0.03, credit_falls_in_a_row 7; file: confirms late payment and large receivables; code_risk_band: amber | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 3061 / purchase lot 0, rated amber: raise; funds: desk exposure would be 70981, limit 69509; cut to 7405 |
| B07 School supplies | 1,415 | 6,534 → 5,685 | Amber risk, low utilization and steady profit; no raise, monitor credit falls. | statement: utilization 0.22, credits_change -0.01, credit_falls_in_a_row 4; file: confirms steady profit and punctual payments; code_risk_band: amber | free_funds: raises need 28142 but only 688 is free: unused room trimmed 6534 -> 5685 (uses 22%) |
| B10 Edible oil | 5,336 | 6,098 → 6,700 | Green risk, sales up 60%, always on time; raise limit within 25% max move to meet demand and lots. | statement: utilization 0.88, sales up 60%; file: confirms sales up 60%, always on time; code_risk_band: green | – |

### Week 2

Funds 69,509, unallocated 0 at the opening. Limits proposed by: models.

- Visit B02 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B09 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

- Security registered: B02 (Building materials)
- Security registered: B03 (Civil works supplies)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,295 | held 5,766 | Steady coffee export with 57% utilization and 28% drawn growth; needs room for seasonal lots and whole coffee lots (2055). Code risk green supports raise. | statement: steady local by-product sales 159-168 weekly; features: util 0.57, drawn_growth 28, lot 2055, weeks_over_limit 0 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 28 a week / last year's rise over the same weeks 10074 / purchase lot 2055, rated green: ; move_size: asked 16967 is more than 25% from 5766; cut to 7208; funds: desk exposure would be 70951, limit 69509; cut to 5766 |
| B02 Building materials | 7,434 | 8,058 → 7,434 | Limit cut to drawn as the limit was above drawn; receipts have fallen 25%+ over 3+ weeks with slow main customer and no security held. | Receipts fell from 1102 to 826 over 6 weeks; Drawn is 7434, limit was 8058; Owner confirms large receivables and slow main customer | – |
| B03 Civil works supplies | 6,152 | 7,405 → 6,152 | Limit cut to drawn as limit was above drawn; receipts falling steadily over 5+ weeks despite season peak; no security held and late payments confirmed. | Receipts fell from 1199 to 595 over 6 weeks; Drawn is 6152, limit was 7405; Owner confirms late payments and large receivables | – |
| B04 Coffee export | 3,300 | held 5,009 | Green risk but losses and late payments confirmed; no raise; security needed early. | file: confirms loss, late payments, thin equity; code_risk_band green but risk signs present | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 33 a week / last year's rise over the same weeks 10093 / purchase lot 2080, rated green: ; move_size: asked 17021 is more than 25% from 5009; cut to 6261; funds: desk exposure would be 70761, limit 69509; cut to 5009 |
| B05 General wholesale | 8,470 | 9,107 → 10,317 | Green risk, steady wholesale with timely payments and 93% utilization; no request, keep limit. | statement: steady goods for resale and timely payments; features: util 0.93, code_risk_band green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 303 a week / last year's rise over the same weeks 144 / purchase lot 0, rated green: rais |
| B06 Civil works supplies | 5,640 | held 7,405 | Green risk but late payments and large receivables; no raise; security needed early. | statement: late payments, large receivables; features: util 0.76, code_risk_band green but risk signs present | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 631 a week / last year's rise over the same weeks 3095 / purchase lot 0, rated green: rai; move_size: asked 9609 is more than 25% from 7405; cut to 9256; funds: desk exposure would be 71360, limit 69509; cut to 7405 |
| B10 Edible oil | 5,671 | 6,700 → 7,367 | Green risk with strong sales growth (60%) in edible oil; needs room for seasonal peak and lots (311); raise within 25% max move. | statement: strong crude oil imports and consumer association sales; features: util 0.85, drawn_growth 335, lot 311, season_peak 1045 | funds: desk exposure would be 70517, limit 69509; cut to 7367 |

### Week 3

Funds 69,509, unallocated 0 at the opening. Limits proposed by: models.

- Visit B04 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B08 (Steel and cement wholesale): "Yard busy. The clerk keeps a list of builders and contractors who buy on three weeks' credit."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,341 | held 5,766 | Steady coffee exporter with growing receipts and seasonal lot needs; increase limit within 25% max move respecting season peak. | statement: steady local by-product sales around 160-170k weekly; features: drawn_growth 37%, utilization 58%, season_peak 8108, lot 2055 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 37 a week / last year's rise over the same weeks 8044 / purchase lot 2055, rated amber: r; move_size: asked 14785 is more than 25% from 5766; cut to 7208; funds: desk exposure would be 70951, limit 69509; cut to 5766 |
| B04 Coffee export | 3,336 | 5,009 → 3,757 | Limit above drawn; receipts stable; contract and buyer advance confirmed; no security held; ask for security now. | Limit 5009, drawn 3336; Receipts stable around 160; Contract and bank slip of buyer's advance confirmed this week | move_size: asked 3336 is more than 25% from 5009; cut to 3757 |
| B05 General wholesale | 9,555 | held 10,317 | Green risk steady wholesale with timely payments; keep limit unchanged. | code_risk_band green; features: utilization 93%, drawn_growth 694; statement: steady receipts and payments | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 694 a week / last year's rise over the same weeks 91 / purchase lot 0, rated green: raise; funds: desk exposure would be 71993, limit 69509; cut to 10317 |
| B06 Civil works supplies | 6,261 | held 7,405 | Green risk civil works with late payments but no raise; register security early. | code_risk_band green; features: credits_change +7%, drawn_growth 626; notes: late payments, amber risk; security needed early | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 626 a week / last year's rise over the same weeks 2482 / purchase lot 0, rated green: rai; move_size: asked 9618 is more than 25% from 7405; cut to 9256; funds: desk exposure would be 71360, limit 69509; cut to 7405 |
| B07 School supplies | 1,514 | held 5,685 | Amber risk with low utilization and credit falls; trim unused limit to near drawn plus week's need. | code_risk_band amber; features: utilization 27%, credit_falls_in_a_row 6; drawn 1514, old limit 5685 | keep_fed: asked 3000 is under what it will need 6136 (drawn 1514 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 50 a week / last year's rise over the same weeks 4064 / purchase lot 0, rated amber: rais; funds: desk exposure would be 69960, limit 69509; cut to 5685 |
| B08 Steel and cement wholesale | 7,283 | 8,276 → 8,710 | Amber risk steady steel and cement wholesale; keep limit unchanged respecting season peak. | code_risk_band amber; features: utilization 88%, drawn_growth 211.5; statement: steady receipts and payments | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 212 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised |
| B09 Metal works | 5,144 | 6,098 → 6,062 | Amber risk metal works with credit falls; trim unused limit to drawn plus week's need. | code_risk_band amber; features: credit_falls_in_a_row 6, drawn 5144, old limit 6098 | keep_fed: asked 5000 is under what it will need 6062 (drawn 5144 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o |
| B10 Edible oil | 5,850 | 7,367 → 8,221 | Green risk edible oil with strong sales growth; increase limit within 25% max move respecting season peak. | code_risk_band green; features: drawn_growth 257, utilization 79%, season_peak 1034, lot 311; statement: steady crude oil imports and consumer association sales | funds: desk exposure would be 70496, limit 69509; cut to 8221 |

### Week 4

Funds 69,509, unallocated -264 at the opening. Limits proposed by: models.

- Visit B02 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B03 (Civil works supplies): "Yard full. The owner shows certificates. The last one isn't countersigned."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,373 | held 5,766 | Steady coffee exporter with growing receipts and seasonal peak at 6155; green risk band supports a small raise within max move. | Statement: steady receipts around 160-170k weekly, drawn rising from 3267 to 3341; Features: utilization 0.58, drawn growth 35%, season_peak 6155, lot 2055; Code risk band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 35 a week / last year's rise over the same weeks 6110 / purchase lot 2055, rated green: r; move_size: asked 12692 is more than 25% from 5766; cut to 7208; funds: desk exposure would be 70951, limit 69509; cut to 5766 |
| B04 Coffee export | 3,372 | 3,757 → 3,372 | Limit above drawn; receipts stable but losses and late payments; no security held; coffee export with contract and buyer advance. | Drawn 3372 below limit 3757; Receipts stable around 160 weekly; File: confirms loss, late payments, thin equity | – |
| B05 General wholesale | 9,745 | held 10,317 | Steady green risk wholesale with timely payments and growing drawn; keep limit unchanged respecting season peak. | Statement: drawn around 9745, utilization 0.94; Features: drawn growth 526, season_peak 655; Code risk band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 526 a week / last year's rise over the same weeks 128 / purchase lot 0, rated green: rais; funds: desk exposure would be 71648, limit 69509; cut to 10317 |
| B06 Civil works supplies | 6,854 | held 7,405 | Amber risk with late payments and no security; no raise; register security early to improve recovery. | Statement: drawn 6854 rising to 7405, credit falls in a row 2; Features: utilization 0.93, drawn growth 615, season_peak 1871; No security held | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 615 a week / last year's rise over the same weeks 1871 / purchase lot 0, rated amber: rai; move_size: asked 9598 is more than 25% from 7405; cut to 9256; funds: desk exposure would be 71360, limit 69509; cut to 7405 |
| B07 School supplies | 1,557 | held 5,685 | Low utilization and amber risk; trim unused limit early to free funds; drawn is 1557, keep above drawn plus a week's need. | Statement: drawn 1448, utilization 0.27; Features: credit falls in a row 0, season_peak 4152; Code risk band: green | keep_fed: asked 1557 is under what it will need 6280 (drawn 1557 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 47 a week / last year's rise over the same weeks 4152 / purchase lot 0, rated green: rais; funds: desk exposure would be 70104, limit 69509; cut to 5685 |
| B09 Metal works | 5,183 | 6,062 → 6,013 | Amber risk with credit falls; trim unused limit early to free funds; drawn 5183, keep above drawn plus a week's need. | Statement: drawn 5014, utilization 0.85; Features: credit falls in a row 0, season_peak 0; Code risk band: green | keep_fed: asked 5500 is under what it will need 6013 (drawn 5183 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o |
| B10 Edible oil | 6,174 | 8,221 → 8,391 | Green risk with strong sales growth and seasonal peak; raise limit in small step respecting max move and season peak. | Statement: drawn 6174, utilization 0.75; Features: drawn growth 279, season_peak 1016, lot 311; Code risk band: green | funds: desk exposure would be 70118, limit 69509; cut to 8391 |

### Week 5

Funds 69,509, unallocated -1,288 at the opening. Limits proposed by: mixed.

- Visit B02 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B06 (Civil works supplies): "Yard full. The owner shows approved certificates."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,405 | held 5,766 | Steady; no change needed | statement: credits change 0.02, util 59%, swing 2% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 4124 / purchase lot 2055, rated green: r; move_size: asked 10543 is more than 25% from 5766; cut to 7208; funds: desk exposure would be 72239, limit 69509; cut to 5766 |
| B05 General wholesale | 9,904 | held 10,317 | Steady; no change needed | statement: credits change 0.0, util 96%, swing 15% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 434 a week / last year's rise over the same weeks 123 / purchase lot 0, rated green: rais; funds: desk exposure would be 72808, limit 69509; cut to 10317 |
| B06 Civil works supplies | 7,405 | held 7,405 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.03, util 100%, swing 25%; visit: Yard full. The owner shows approved certificates. | feed_need: suppliers waiting 61.0 / weeks over limit 0.0 / drawn growing 599 a week / last year's rise over the same weeks 1243 / purchase lot 0, rated amber: ra; move_size: asked 10190 is more than 25% from 7405; cut to 9256; funds: desk exposure would be 72648, limit 69509; cut to 7405 |
| B07 School supplies | 1,613 | held 5,685 | Steady; no change needed | statement: credits change 0.04, util 28%, swing 2% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 50 a week / last year's rise over the same weeks 4133 / purchase lot 0, rated green: rais; funds: desk exposure would be 71433, limit 69509; cut to 5685 |
| B08 Steel and cement wholesale | 8,720 | held 8,710 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.1, util 100%, swing 23% | feed_need: suppliers waiting 993.0 / weeks over limit 1.0 / drawn growing 465 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 12219 is more than 25% from 8710; cut to 10888; funds: desk exposure would be 72965, limit 69509; cut to 8720; desk: the desk refused: over_the_desk_funds |
| B09 Metal works | 5,336 | held 6,013 | Steady; no change needed | statement: credits change -0.03, util 89%, swing 5% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 109 a week / last year's rise over the same weeks 0 / purchase lot 0, rated green: raised; funds: desk exposure would be 71014, limit 69509; cut to 6013 |
| B10 Edible oil | 6,522 | held 8,391 | Steady; no change needed | statement: credits change -0.04, util 78%, swing 10% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 296 a week / last year's rise over the same weeks 324 / purchase lot 311, rated green: ra; funds: desk exposure would be 70901, limit 69509; cut to 8391 |

### Week 6

Funds 69,509, unallocated -3,174 at the opening. Limits proposed by: models.

- Visit B04 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B08 (Steel and cement wholesale): "Yard busy. The clerk keeps a list of builders and contractors who buy on three weeks' credit."

- Security registered: B04 (Coffee export)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,440 | held 5,766 | Steady green risk with growing receipts and seasonal coffee lots; increase limit cautiously within 25% max move. | Statement: steady receipts 156-168k, drawn rising from 3267 to 3405; Features: util 0.6, drawn growth 36.25%, season_peak 2067, lot 2055; Notes: green risk, steady, no change needed last week | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 36 a week / last year's rise over the same weeks 2067 / purchase lot 2055, rated green: r; move_size: asked 8319 is more than 25% from 5766; cut to 7208; funds: desk exposure would be 73350, limit 69509; cut to 5766 |
| B05 General wholesale | 10,107 | held 10,317 | Green risk steady wholesale with growing drawn and timely payments; keep limit unchanged due to over funds. | Statement: drawn rising from 8167 to 9745; Features: util 0.98, drawn_growth 409.25, credit_falls_in_a_row 1; Notes: green risk, steady, no change needed | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 409 a week / last year's rise over the same weeks 99 / purchase lot 0, rated green: raise; funds: desk exposure would be 74060, limit 69509; cut to 10317 |
| B06 Civil works supplies | 7,405 | held 7,405 | Amber risk with late payments and growing drawn; no raise and security needed early; hold limit due to over funds. | Statement: drawn rising from 5009 to 7405; Features: util 1.0, credit_falls_in_a_row 4, suppliers_waiting 691; Notes: amber risk, hold limit, security needed early | feed_need: suppliers waiting 691.0 / weeks over limit 0.0 / drawn growing 441 a week / last year's rise over the same weeks 630 / purchase lot 0, rated amber: ra; move_size: asked 10362 is more than 25% from 7405; cut to 9256; funds: desk exposure would be 73759, limit 69509; cut to 7405 |
| B07 School supplies | 1,612 | 5,685 → 4,910 | Amber risk with low utilization and credit falls; trim unused limit to near drawn plus week's need. | Statement: drawn rising from 1415 to 1557, utilization 0.28; Features: credit_falls_in_a_row 2, drawn_growth 41, season_peak 2851; Notes: amber risk, trim unused limit | keep_fed: asked 3500 is under what it will need 4910 (drawn 1612 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o |
| B08 Steel and cement wholesale | 9,327 | held 8,710 | Amber risk steady wholesale with drawn slightly over limit; hold limit due to over funds and no security needed now. | Statement: drawn rising from 6860 to 8625; Features: weeks_over_limit 2, suppliers_waiting 993; Notes: amber risk, hold limit | feed_need: suppliers waiting 993.0 / weeks over limit 2.0 / drawn growing 668 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 13557 is more than 25% from 8710; cut to 10888; funds: desk exposure would be 73469, limit 69509; cut to 9327; desk: the desk refused: over_the_desk_funds |
| B09 Metal works | 5,459 | held 6,013 | Amber risk with credit falls and low utilization; trim unused limit to near drawn plus week's need. | Statement: drawn rising from 4900 to 5183; Features: credit_falls_in_a_row 2, drawn_growth 111.25; Notes: amber risk, trim unused limit | keep_fed: asked 5500 is under what it will need 6373 (drawn 5459 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 111 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; funds: desk exposure would be 72268, limit 69509; cut to 6013 |
| B10 Edible oil | 6,747 | held 8,391 | Green risk with growing receipts and drawn; increase limit cautiously within 25% max move for seasonal edible oil demand. | Statement: drawn rising from 5336 to 6174; Features: util 0.8, drawn_growth 269, season_peak 974, lot 311; Notes: green risk, steady, no change needed last week | keep_fed: asked 7000 is under what it will need 8652 (drawn 6747 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 269 a week / last year's rise over the same weeks 315 / purchase lot 311, rated green: ra; funds: desk exposure would be 72169, limit 69509; cut to 8391 |

### Week 7

Funds 69,509, unallocated -4,812 at the opening. Limits proposed by: models.

- Visit B02 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B03 (Civil works supplies): "Yard full. The owner shows certificates. The last one isn't countersigned."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,476 | held 5,766 | Green risk with steady receipts and utilization; increase limit by 25% respecting seasonal rise and lot size. | Statement weeks 0-6 show steady receipts around 160-168 and drawn rising from 3267 to 3440; Features: utilization 0.6, drawn growth 33.75%, season_peak 82, lot 2055; Code risk band green | funds: desk exposure would be 75762, limit 69509; cut to 5766 |
| B05 General wholesale | 10,311 | held 10,317 | Amber risk steady wholesale with good utilization; keep limit unchanged. | Drawn 10311 close to limit 10317; utilization 1.0; Code risk band amber; No suppliers waiting | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 189 a week / last year's rise over the same weeks 27 / purchase lot 0, rated amber: raise; funds: desk exposure would be 75970, limit 69509; cut to 10317 |
| B06 Civil works supplies | 7,837 | held 7,405 | Amber risk with late payments and suppliers waiting; hold limit and ask for security early. | Drawn 7837 exceeds limit 7405; weeks_over_limit 1; Code risk band amber; Suppliers waiting 888 | feed_need: suppliers waiting 888.0 / weeks over limit 1.0 / drawn growing 394 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 10898 is more than 25% from 7405; cut to 9256; funds: desk exposure would be 75740, limit 69509; cut to 7837; desk: the desk refused: over_the_desk_funds |
| B07 School supplies | 3,140 | held 4,910 | Amber risk with low utilization and credit falls; trim unused limit cautiously respecting season peak. | Utilization 0.64; credit falls in a row 3; Drawn growth 406.5; season_peak 1407; Code risk band amber | keep_fed: asked 4100 is under what it will need 5002 (drawn 3140 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 406 a week / last year's rise over the same weeks 1407 / purchase lot 0, rated amber: rai; funds: desk exposure would be 74413, limit 69509; cut to 4910 |
| B08 Steel and cement wholesale | 10,151 | held 8,710 | Amber risk steady wholesale with over-limit 3 weeks; hold limit and no security needed now. | Drawn 10151 exceeds limit 8710; weeks_over_limit 3; Code risk band amber; Suppliers waiting 993 | feed_need: suppliers waiting 993.0 / weeks over limit 3.0 / drawn growing 717 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 14625 is more than 25% from 8710; cut to 10888; funds: desk exposure would be 75058, limit 69509; cut to 10151; desk: the desk refused: over_the_desk_funds |
| B09 Metal works | 5,583 | held 6,013 | Amber risk with credit falls and low utilization; trim unused limit cautiously. | Utilization 0.93; credit falls in a row 3; Drawn growth 109.75; Code risk band amber | keep_fed: asked 5700 is under what it will need 6504 (drawn 5583 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 110 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; funds: desk exposure would be 74812, limit 69509; cut to 6013 |
| B10 Edible oil | 7,127 | held 8,391 | Green risk with steady receipts and utilization; increase limit by 25% respecting seasonal rise and lot size. | Utilization 0.85; drawn growth 319.25; season_peak 903; lot 311; Code risk band green; Steady receipts and payments | funds: desk exposure would be 76418, limit 69509; cut to 8391 |

### Week 8

Funds 69,509, unallocated -7,034 at the opening. Limits proposed by: models.

- Visit B04 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B08 (Steel and cement wholesale): "Yard busy. The clerk keeps a list of builders and contractors who buy on three weeks' credit."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,513 | held 5,766 | Steady growth in receipts and drawn amount with seasonal coffee lots; amber risk but improving utilization supports a cautious 17% raise within max move. | drawn growth 35%, utilization 0.61, season_peak 64, lot 2055; statement weeks 0-7 show steady drawn increase from 3267 to 3476 | funds: desk exposure would be 77546, limit 69509; cut to 5766 |
| B05 General wholesale | 10,317 | held 10,317 | Steady amber risk with utilization 1.0 and no weeks over limit; no security held but no signs of failure; hold limit steady. | drawn 10317, utilization 1.0, weeks_over_limit 0; code_risk_band amber, no security held | feed_need: suppliers waiting 139.0 / weeks over limit 0.0 / drawn growing 143 a week / last year's rise over the same weeks 15 / purchase lot 0, rated amber: rai; funds: desk exposure would be 78200, limit 69509; cut to 10317 |
| B06 Civil works supplies | 8,485 | held 7,405 | Amber risk with drawn 8485 above limit, 2 weeks over limit and suppliers waiting; no security held; hold limit and ask for security early. | drawn 8485 > limit 7405, weeks_over_limit 2, suppliers_waiting 888; code_risk_band amber, no security held | feed_need: suppliers waiting 888.0 / weeks over limit 2.0 / drawn growing 408 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 11656 is more than 25% from 7405; cut to 9256; funds: desk exposure would be 77314, limit 69509; cut to 8485; desk: the desk refused: over_the_desk_funds |
| B07 School supplies | 4,669 | held 4,910 | Low utilization 0.95 with credit falls in a row 4; no security held; trim unused limit cautiously to drawn plus a week's need. | utilization 0.95, credit_falls_in_a_row 4; drawn 4669, limit 4910 | keep_fed: asked 4700 is under what it will need 7704 (drawn 4669 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 778 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; move_size: asked 7704 is more than 25% from 4910; cut to 6138; funds: desk exposure would be 77771, limit 69509; cut to 4910 |
| B08 Steel and cement wholesale | 10,131 | held 8,710 | Amber risk with drawn 10131 above limit, 4 weeks over limit and suppliers waiting; no security held; hold limit steady to avoid pushing over limit. | drawn 10131 > limit 8710, weeks_over_limit 4, suppliers_waiting 993; code_risk_band amber, no security held | feed_need: suppliers waiting 993.0 / weeks over limit 4.0 / drawn growing 376 a week / last year's rise over the same weeks 41 / purchase lot 0, rated amber: rai; move_size: asked 13479 is more than 25% from 8710; cut to 10888; funds: desk exposure would be 77300, limit 69509; cut to 10131; desk: the desk refused: over_the_desk_funds |
| B09 Metal works | 5,704 | held 6,013 | Amber risk with credit falls in a row 4 and low utilization; no security held; trim unused limit cautiously. | credit_falls_in_a_row 4, utilization 0.95; drawn 5704, limit 6013 | keep_fed: asked 5400 is under what it will need 6705 (drawn 5704 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 130 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; funds: desk exposure would be 77235, limit 69509; cut to 6013 |
| B10 Edible oil | 7,537 | held 8,391 | Green risk with steady growth and seasonal peak; utilization 0.9; raise limit cautiously within 25% max move for seasonal edible oil demand. | drawn growth 340.75, utilization 0.9, season_peak 827; statement weeks 0-7 show steady drawn increase from 5336 to 7537 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 341 a week / last year's rise over the same weeks 218 / purchase lot 311, rated green: ra; funds: desk exposure would be 77910, limit 69509; cut to 8391 |

### Week 9

Funds 69,509, unallocated -7,652 at the opening. Limits proposed by: models.

- Visit B04 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B08 (Steel and cement wholesale): "Yard busy. The clerk keeps a list of builders and contractors who buy on three weeks' credit."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,553 | held 5,766 | Steady receipts and drawn growth of 37% with green risk band; fund seasonal coffee lots with lot size 2055 and season peak 45. | statement: steady weekly receipts 156-168, drawn rising from 3267 to 3513; features: drawn_growth 37%, util 0.62, lot 2055, season_peak 45; code_risk_band: green | funds: desk exposure would be 76751, limit 69509; cut to 5766 |
| B05 General wholesale | 10,317 | held 10,317 | Amber risk with credit falls in a row 2 but steady profit and timely payments; hold limit at drawn; no security yet. | code_risk_band amber; credit_falls_in_a_row 2; drawn 10317 | feed_need: suppliers waiting 327.0 / weeks over limit 0.0 / drawn growing 103 a week / last year's rise over the same weeks 82 / purchase lot 0, rated amber: rai; funds: desk exposure would be 77043, limit 69509; cut to 10317 |
| B06 Civil works supplies | 4,229 | 7,405 → 5,554 | Amber risk with mixed signs and late payments; security needed early; hold limit at drawn to avoid pushing over limit. | code_risk_band amber; security_held false; drawn 4229 below limit 7405 | free_funds: raises need 11116 but only -7652 is free: unused room trimmed 7405 -> 4864 (uses 57%); move_size: asked 4864 is more than 25% from 7405; cut to 5554 |
| B07 School supplies | 5,417 | held 4,910 | Amber risk with credit falls in a row 5 and suppliers waiting; drawn slightly over limit; trim unused limit cautiously to reduce risk. | credit_falls_in_a_row 5; suppliers_waiting 784; drawn 5417 above limit 4910 | feed_need: suppliers waiting 784.0 / weeks over limit 1.0 / drawn growing 951 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 9960 is more than 25% from 4910; cut to 6138; funds: desk exposure would be 76031, limit 69509; cut to 5417; desk: the desk refused: over_the_desk_funds |
| B09 Metal works | 5,823 | held 6,013 | Amber risk with credit falls in a row 5; trim unused limit cautiously to reduce risk; no security held. | credit_falls_in_a_row 5; code_risk_band amber; drawn 5823 below limit 6013 | keep_fed: asked 5700 is under what it will need 6808 (drawn 5823 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 122 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; funds: desk exposure would be 76105, limit 69509; cut to 6013 |
| B10 Edible oil | 7,795 | held 8,391 | Green risk with steady receipts and drawn growth; fund seasonal edible oil demand with lot size 311 and season peak 770; grow limit cautiously within max move. | code_risk_band green; drawn_growth 318.25; season_peak 770 | funds: desk exposure would be 77407, limit 69509; cut to 8391 |

### Week 10

Funds 69,509, unallocated -5,901 at the opening. Limits proposed by: models.

- Visit B02 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B05 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,594 | held 5,766 | Green risk with steady receipt growth and seasonal coffee lots; increase limit cautiously within 25% max move respecting season peak. | Statement w2-w9 shows steady receipts around 156-168 and drawn rising from 3295 to 3553; Features: utilization 0.62, drawn growth 38.5%, season rise and peak 23, lot 2055; Notes: consistent cautious growth for seasonal coffee lots, green risk band | funds: desk exposure would be 74756, limit 69509; cut to 5766 |
| B04 Coffee export | 3,372 | held 3,372 | Amber risk but with contract and buyer advance for coffee lots; hold limit at drawn; security held; no harsh step needed. | Statement w2-w9 stable drawn at 3372; contract and bank slip of buyer's advance confirmed; Features: utilization 1.0, suppliers_waiting 397; Notes: fund coffee lots with contract and advance; security held | feed_need: suppliers waiting 397.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 0 / purchase lot 2080, rated amber: rai; move_size: asked 6434 is more than 25% from 3372; cut to 4215; funds: desk exposure would be 74865, limit 69509; cut to 3372 |
| B06 Civil works supplies | 852 | 5,554 → 4,166 | Green risk but low utilization and credit falls; hold limit; security needed early due to late payments and receivables. | Features: utilization 0.15, credits_change 7.08, drawn growth negative, weeks_pinned 5; Notes: amber risk; hold limit; security needed early; Statement shows large receivables from Regional Roads Bureau | free_funds: raises need 11949 but only -5901 is free: unused room trimmed 5554 -> 980 (uses 15%); move_size: asked 980 is more than 25% from 5554; cut to 4166 |
| B07 School supplies | 5,517 | held 4,910 | Amber risk with credit falls in a row and suppliers waiting; weeks over limit 2; trim unused limit to drawn plus week's need. | Features: weeks_over_limit 2, suppliers_waiting 784, drawn 5517 above limit 4910; Notes: trim unused limit due to low utilization and credit falls; Statement shows credit falls in a row 6 | feed_need: suppliers waiting 784.0 / weeks over limit 2.0 / drawn growing 976 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 10153 is more than 25% from 4910; cut to 6138; funds: desk exposure would be 74643, limit 69509; cut to 5517; desk: the desk refused: over_the_desk_funds |
| B09 Metal works | 5,910 | held 6,013 | Amber risk with credit falls in a row; trim unused limit gradually; no security held. | Features: credit_falls_in_a_row 6, drawn growth 112.75, weeks_over_limit 0; Notes: trim unused limit due to credit falls; Statement shows steady drawn around 5700 | keep_fed: asked 5400 is under what it will need 6874 (drawn 5910 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 113 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; funds: desk exposure would be 74883, limit 69509; cut to 6013 |
| B10 Edible oil | 8,137 | held 8,391 | Green risk with steady receipt growth and seasonal edible oil demand; increase limit cautiously within 25% max move respecting season peak. | Statement w2-w9 shows steady receipts and drawn rising from 5671 to 8137; Features: utilization 0.97, drawn growth 347.5%, season rise 189, season peak 717, lot 311; Notes: grow limit for seasonal edible oil demand; green risk | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 348 a week / last year's rise over the same weeks 189 / purchase lot 311, rated green: ra; funds: desk exposure would be 76071, limit 69509; cut to 8391 |

### Week 11

Funds 69,509, unallocated -3,906 at the opening. Limits proposed by: models.

- Visit B02 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B09 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,621 | held 5,766 | Green risk with steady receipts and drawn growth of 36.25%; fund seasonal coffee lots with lot size 2055 fitting under new limit. | statement: steady drawn growth from 3341 to 3594 over weeks; features: util 0.63, drawn_growth 36.25, lot 2055, weeks_over_limit 0 | funds: desk exposure would be 73814, limit 69509; cut to 5766 |
| B04 Coffee export | 3,372 | held 3,372 | Amber risk with security held and contract plus buyer advance for coffee lots; no raise needed; hold limit at drawn. | statement: steady drawn at 3372; notes: fund coffee lots with contract and buyer advance; security held | feed_need: suppliers waiting 472.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 0 / purchase lot 2080, rated amber: rai; move_size: asked 6517 is more than 25% from 3372; cut to 4215; funds: desk exposure would be 73216, limit 69509; cut to 3372 |
| B06 Civil works supplies | 678 | 4,166 → 3,124 | Amber risk with low utilization 0.16 and falling drawn; no raise; security needed early due to late payments and credit falls in a row. | features: util 0.16, drawn_growth -1789.75, credit_falls_in_a_row 2; notes: security needed early | free_funds: raises need 7456 but only -3906 is free: unused room trimmed 4166 -> 780 (uses 16%); move_size: asked 780 is more than 25% from 4166; cut to 3124 |
| B07 School supplies | 4,910 | held 4,910 | Green risk with steady drawn and utilization; trim unused limit cautiously due to credit falls and suppliers waiting. | features: util 1.0, drawn 4910, credits_change 0.56, suppliers_waiting 95; notes: trim unused limit due to credit falls and suppliers waiting | feed_need: suppliers waiting 95.0 / weeks over limit 0.0 / drawn growing 442 a week / last year's rise over the same weeks 0 / purchase lot 0, rated green: raise; move_size: asked 6966 is more than 25% from 4910; cut to 6138; funds: desk exposure would be 73601, limit 69509; cut to 4910 |
| B09 Metal works | 5,939 | held 6,013 | Amber risk with drawn 5939 near limit 6013; trim unused limit due to credit falls; no security held; hold limit cautiously. | features: drawn 5939, limit 6013, credits_change 0.01; notes: trim unused limit due to credit falls | keep_fed: asked 5939 is under what it will need 6827 (drawn 5939 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 89 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised ; funds: desk exposure would be 73187, limit 69509; cut to 6013 |

### Week 12

Funds 69,509, unallocated -2,864 at the opening. Limits proposed by: models.

- Visit B02 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B06 (Civil works supplies): "Yard full. The owner shows approved certificates."

- Security registered: B06 (Civil works supplies)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,665 | held 5,766 | Receipts and drawn amounts steadily grow; green risk band supports cautious growth for coffee lots. | Statement weeks 4-11 show steady drawn growth from 3373 to 3621; Utilization 0.64 with drawn growth 38%; Code risk band green | funds: desk exposure would be 73197, limit 69509; cut to 5766 |
| B04 Coffee export | 3,372 | held 3,372 | Drawn equals limit; contract and buyer advance present; security held; hold limit to fund coffee lots. | Drawn 3372 equals limit; Contract and buyer advance confirmed; Security held | feed_need: suppliers waiting 503.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 0 / purchase lot 2080, rated amber: rai; move_size: asked 6551 is more than 25% from 3372; cut to 4215; funds: desk exposure would be 72606, limit 69509; cut to 3372 |
| B07 School supplies | 3,728 | 4,910 → 4,300 | Low utilization and credit falls suggest trimming unused limit; green risk band supports cautious trimming. | Utilization 0.76; Credit falls in a row 1; Drawn decreased slightly | – |
| B09 Metal works | 5,966 | held 6,013 | Credit falls and slight utilization decline suggest trimming unused limit; amber risk band; no security held. | Credit falls in a row 1; Drawn growth 65.5; Utilization 0.99 | keep_fed: asked 5400 is under what it will need 7140 (drawn 5966 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 66 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised ; funds: desk exposure would be 72890, limit 69509; cut to 6013 |
| B10 Edible oil | 6,850 | held 8,391 | Receipts and drawn growing steadily; green risk band; seasonal rise and peak support cautious growth for edible oil. | Drawn growth positive with seasonal rise 360 and peak 682; Utilization 0.82; Code risk band green | funds: desk exposure would be 73572, limit 69509; cut to 8391 |

### Week 13

Funds 69,509, unallocated -2,254 at the opening. Limits proposed by: models.

- Visit B02 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B05 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,710 | held 5,766 | Amber risk but receipts and drawn are growing steadily; no harsh step needed; hold limit to allow seasonal coffee lots. | Statement w5-w12 shows steady drawn growth from 3405 to 3665; Features show drawn growth 39.25%, utilization 0.64, no weeks over limit | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 39 a week / last year's rise over the same weeks 0 / purchase lot 2055, rated amber: rais; funds: desk exposure would be 70828, limit 69509; cut to 5766 |
| B04 Coffee export | 3,372 | held 3,372 | Amber risk but contract and buyer advance secure coffee lots; hold limit; security held. | Drawn steady at 3372; contract and buyer advance confirmed; Security held; no weeks over limit | feed_need: suppliers waiting 535.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 0 / purchase lot 2080, rated amber: rai; move_size: asked 6586 is more than 25% from 3372; cut to 4215; funds: desk exposure would be 70750, limit 69509; cut to 3372 |
| B06 Civil works supplies | 473 | 3,124 → 2,343 | Drawn fell sharply from 7405 to 473, receipts down 59%, late payments confirmed, security held but limit above drawn; cut limit to drawn to shrink exposure. | drawn fell from 7405 (w7) to 473 (w13); credits_change -0.59, credit_falls_in_a_row 1; approved certificates shown in visits | move_size: asked 473 is more than 25% from 3124; cut to 2343 |
| B07 School supplies | 2,490 | 4,300 → 3,225 | Amber risk with low utilization and credit falls; trim unused limit cautiously. | Utilization 0.58; drawn growth negative; credits fall in a row 2; Weeks over limit 0; no suppliers waiting | free_funds: raises need 5033 but only -2254 is free: unused room trimmed 4000 -> 2864 (uses 58%); move_size: asked 2864 is more than 25% from 4300; cut to 3225 |
| B09 Metal works | 5,976 | held 6,013 | Amber risk with credit falls; trim unused limit cautiously to reduce exposure. | Drawn 5976 near limit 6013; credit falls in a row 2; No security held; late payments once | keep_fed: asked 5700 is under what it will need 6911 (drawn 5976 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 38 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised ; funds: desk exposure would be 70805, limit 69509; cut to 6013 |
