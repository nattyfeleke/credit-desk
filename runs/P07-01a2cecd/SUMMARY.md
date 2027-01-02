# P07: v5 receipts-gated growth, red freeze, staged request, code visits

- **Run:** [01a2cecd-9813-7418-a628-e69d4ca1d5db](https://simhours.10academy.org/play/runs/01a2cecd-9813-7418-a628-e69d4ca1d5db) (practice)
- **Version that played:** commit `501b5a0`
- **Score:** 0
- **Who proposed the limits:** models; plain-code rules in weeks 11
- **Stopped trading by the valuation:** Building materials B02 (week 7), Civil works supplies B05 (week 7), Steel and cement wholesale B10 (week 8), General wholesale B01 (week 10), Metal works B03 (week 15)
- **Book value, our estimate:** -13,752 thousand birr (method in `desk/report.py`; not the grader's figure)

**Changed before this run**
- Drawn growth counts as a need only while receipts grow too
- Warning signs from the closed files rate red: freeze at drawn (room back to the desk) and register security early
- Staged request (a tenth, then steps) for a borrower asking to sell to new buyers; a coffee exporter with the buyer's advance is protected
- Officer visits planned in code: every borrower once, then the one seen longest ago
- MCP requests have a hard deadline; a refused token is retried on fresh sessions

**What it taught**
- 5 stopped: B02, B05, B10 in weeks 7-8, B01 week 10, B03 week 15
- Visits now cover every borrower by week 5; both failing wholesalers showed their warning signs (weeks 3 and 4) and were frozen
- The staged request never triggered: the borrower files were model summaries that dropped 'hire trucks and sell to small builders'; files are now kept word for word
- B05 (civil works, approved certificates) was rated red on falling receipts, asked for security and cut to drawn: it stopped in week 7, while B04 (same type, held) was repaid in full once the bureau paid in week 9
- B03 (metal works) was frozen by the code on receipt noise alone, then starved and stopped after the quarter
- The desk was over its funds from week 1 to week 13: no raise went through all quarter
- Week 1: token refused after the desk opened, even on fresh sessions for 50 s; redone by hand ~4 min later

## Borrowers

| Borrower | Business | Opening limit | Highest limit | Highest drawn | Limit wk 13 | Security asked | Result |
|---|---|---|---|---|---|---|---|
| B01 Birtukan PLC | General wholesale | 8,323 | 8,323 | 9,534 | 7,918 | week 5 | stopped week 10 |
| B02 Tesfaye Enterprise | Building materials | 7,511 | 7,511 | 9,704 | 6,394 | week 1 | stopped week 7 |
| B03 Lemlem PLC | Metal works | 5,684 | 5,684 | 5,116 | 5,090 | week 6 | stopped week 15 |
| B04 Alemu and Sons | Civil works supplies | 6,902 | 6,902 | 7,944 | 2,184 | week 12 | trading |
| B05 Desta Enterprise | Civil works supplies | 6,902 | 6,902 | 7,798 | 5,666 | week 2 | stopped week 7 |
| B06 Worku and Partners | Edible oil | 5,684 | 5,874 | 5,748 | 4,351 | week 9 | trading |
| B07 Mulu Business | School supplies | 6,090 | 6,090 | 5,125 | 3,812 | no | trading |
| B08 Rahel PLC | Coffee export | 4,669 | 4,669 | 3,425 | 3,502 | no | trading |
| B09 Kebede Enterprise | Coffee export | 4,669 | 4,669 | 3,422 | 4,669 | no | trading |
| B10 Selam and Partners | Steel and cement wholesale | 7,714 | 7,714 | 11,382 | 7,714 | no | stopped week 8 |

## Outlooks beside what happened

| Borrower | Business | Week 2 | Week 6 | Week 10 | What happened |
|---|---|---|---|---|---|
| B01 | General wholesale | 5% | 5% | 20% | stopped week 10 |
| B02 | Building materials | 25% | 25% | 25% | stopped week 7 |
| B03 | Metal works | 30% | 30% | 30% | stopped week 15 |
| B04 | Civil works supplies | 10% | 10% | 10% | still trading |
| B05 | Civil works supplies | 40% | 40% | 40% | stopped week 7 |
| B06 | Edible oil | 10% | 10% | 10% | still trading |
| B07 | School supplies | 25% | 25% | 25% | still trading |
| B08 | Coffee export | 35% | 35% | 35% | still trading |
| B09 | Coffee export | 10% | 10% | 10% | still trading |
| B10 | Steel and cement wholesale | 10% | 20% | 20% | stopped week 8 |

Brier score (0 is perfect, 0.25 is a coin toss): week 2: 0.334, week 6: 0.317, week 10: 0.291.

## Decisions, week by week

Limits the desk changed or tried to change, visits and security. Borrowers not listed were held at their limit. Every decision, held ones included, is in `desk.jsonl`.

### Week 1

Funds 59,657, unallocated -4,491 at the opening. Limits proposed by: models.

- Visit B02 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B05 (Civil works supplies): "Yard full. The owner shows approved certificates."

- Security registered: B02 (Building materials)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 General wholesale | 7,612 | held 8,323 | Stable receipts and utilization near 91%, green risk band, no new spend or credit falls; keep limit steady due to over_funds. | Statement: weekly receipts stable ~1450-1470, utilization 0.91; Code risk band: green; Features: no credit falls, no new spend | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 103 / purchase lot 0, rated green: raised; funds: desk exposure would be 62439, limit 59657; cut to 8323 |
| B02 Building materials | 6,394 | 7,511 → 6,394 | Receipts have fallen steadily for 7 weeks and drawn is near limit; yard full with plans to shift to smaller builders but no new spending yet. | 7 weeks receipts down from 1023 to 815; Drawn stable at 6394, limit 7511; Visit: yard full, owner shows list of small builders and truck quotes | red_freeze: rated red (the records): no new money, limit 7000 -> drawn 6394; the room goes back to the desk |
| B04 Civil works supplies | 4,669 | held 6,902 | Green risk band, stable receipts, utilization 0.68, no new spend; keep limit steady due to over_funds and season peak. | Code risk band: green; Features: utilization 0.68, season_peak 3448; Statement: steady receipts ~630-1400 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 2860 / purchase lot 0, rated green: raise; funds: desk exposure would be 63655, limit 59657; cut to 6902 |
| B05 Civil works supplies | 4,973 | held 6,902 | Amber risk band with 5 weeks credit falls, flat profit, no new spend; keep limit at drawn to avoid pushing over limit. | Code risk band: amber; Features: credit_falls_in_a_row=5, utilization 0.72; Statement: stable receipts ~650-1370 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 2863 / purchase lot 0, rated amber: raise; funds: desk exposure would be 63993, limit 59657; cut to 6902 |
| B06 Edible oil | 4,973 | held 5,684 | Green risk band, utilization 0.87, new spend true, sales up 60%, requests more to meet orders; no raise due to over_funds but keep limit at single cap. | Code risk band: green; Features: utilization 0.87, new_spend true, season_peak 964; Statement: steady receipts ~1680-1790 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 116 / purchase lot 289, rated green: rais; funds: desk exposure would be 62507, limit 59657; cut to 5684 |
| B07 School supplies | 1,319 | 6,090 → 5,334 | Amber risk band, low utilization 0.22, no new spend, steady profit; trim unused limit to drawn plus week's need due to over_funds. | Code risk band: amber; Features: utilization 0.22, no new spend; Statement: stable receipts ~1070-1250 | free_funds: raises need 25807 but only -4491 is free: unused room trimmed 6090 -> 5334 (uses 22%) |
| B08 Coffee export | 3,045 | held 4,669 | Green risk band, coffee export with large season peak and lot size, but loss last year and late payments; no raise due to over_funds and risk. | Code risk band: green; Features: season_peak 11332, lot 1929; File: loss 1.1m, late 11 days last year | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 9473 / purchase lot 1929, rated green: ra; move_size: asked 15892 is more than 25% from 4669; cut to 5836; funds: desk exposure would be 63442, limit 59657; cut to 4669 |
| B09 Coffee export | 3,045 | held 4,669 | Green risk band, coffee export with large season peak and lot size, profit 0.9m, no late payments; keep limit steady due to over_funds. | Code risk band: green; Features: season_peak 11291, lot 1908; File: profit 0.9m, never late | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 9373 / purchase lot 1908, rated green: ra; move_size: asked 15759 is more than 25% from 4669; cut to 5836; funds: desk exposure would be 63442, limit 59657; cut to 4669 |

### Week 2

Funds 59,657, unallocated -2,618 at the opening. Limits proposed by: models.

- Visit B03 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B07 (School supplies): "Shop calm. The owner talks about the new school term."

- Security registered: B05 (Civil works supplies)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 General wholesale | 7,743 | held 8,323 | Good stable borrower with growing receipts and high utilization; no raise due to desk over funds. | statement: weekly receipts stable around 1450-1478, utilization 0.93, drawn 7743; features: drawn growth 131, credit falls in a row 1, code_risk_band green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 131 a week / last year's rise over the same weeks 79 / purchase lot 0, rated green: raise; funds: desk exposure would be 61321, limit 59657; cut to 8323 |
| B04 Civil works supplies | 5,258 | held 6,902 | Green risk band with growing drawn and season peak; no raise due to desk over funds. | features: drawn growth 589, season_peak 2892, utilization 0.76, code_risk_band green; statement: stable receipts from City Water Works Agency | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 589 a week / last year's rise over the same weeks 2892 / purchase lot 0, rated green: rai; move_size: asked 8965 is more than 25% from 6902; cut to 8628; funds: desk exposure would be 62765, limit 59657; cut to 6902 |
| B05 Civil works supplies | 5,666 | 6,902 → 5,666 | Limit above drawn; receipts down 15%+ for 6 weeks, no security held, weakening borrower with approved certificates but late payment; security advised and limit cut to drawn. | 6 weeks of falling receipts from 1348 to 648; Drawn growth 693 but utilization 82%; Past visit w1: Yard full, approved certificates | – |
| B06 Edible oil | 5,283 | held 5,684 | Green risk band with growing drawn and sales; no raise due to desk over funds but keep room for edible oil lots. | features: drawn growth 310, new_spend true, lot 289, utilization 0.93, code_risk_band green; statement: steady crude oil imports and consumer association receipts | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 310 a week / last year's rise over the same weeks 184 / purchase lot 289, rated green: ra; funds: desk exposure would be 61687, limit 59657; cut to 5684 |
| B07 School supplies | 1,350 | held 5,334 | Amber risk band with low utilization and credit falls; trimmed limit to drawn to reduce unused exposure. | features: utilization 0.25, credit_falls_in_a_row 5, code_risk_band amber; statement: stable receipts but low drawn usage | keep_fed: asked 1350 is under what it will need 5495 (drawn 1350 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o |
| B08 Coffee export | 3,076 | held 4,669 | Green risk band but losses and late payments last year; security advised early due to losses and season peak. | features: credit_falls_in_a_row 1, code_risk_band green, season_peak 9383; file: loss of 1.1m last year, late 11 days; statement: receipts from Hamburg Coffee Importers | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 31 a week / last year's rise over the same weeks 9354 / purchase lot 1929, rated green: r; move_size: asked 15795 is more than 25% from 4669; cut to 5836; funds: desk exposure would be 62206, limit 59657; cut to 4669 |
| B09 Coffee export | 3,070 | held 4,669 | Green risk band with steady profit and season peak; no raise due to desk over funds. | features: credit_falls_in_a_row 1, code_risk_band green, season_peak 9443; statement: stable receipts from local by-product sales | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 25 a week / last year's rise over the same weeks 9368 / purchase lot 1908, rated green: r; move_size: asked 15781 is more than 25% from 4669; cut to 5836; funds: desk exposure would be 62206, limit 59657; cut to 4669 |

### Week 3

Funds 59,657, unallocated -1,382 at the opening. Limits proposed by: models.

- Visit B08 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B01 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 General wholesale | 7,918 | 8,323 → 7,918 | Stable receipts with no decline, drawn below limit, shop open and tidy, no security held but no urgent need. | Receipts stable around 1450-1478 weekly; Drawn 7918 below limit 8323; Visit w3: Shop open and tidy, fewer cartons than stock list | red_freeze: rated red (week 3: Shop open and tidy. Fewer cartons than the stock list.): no new money, limit 8323 -> drawn 7918; the room goes back to the desk |
| B04 Civil works supplies | 5,838 | held 6,902 | Green risk band with stable credit and utilization; no raise due to desk over funds; keep limit at drawn. | code_risk_band green; utilization 0.85; credit_falls_in_a_row 1 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 584 a week / last year's rise over the same weeks 2320 / purchase lot 0, rated green: rai; move_size: asked 8974 is more than 25% from 6902; cut to 8628; funds: desk exposure would be 61383, limit 59657; cut to 6902 |
| B06 Edible oil | 5,448 | 5,684 → 5,874 | Green risk band, growing sales and utilization; no raise allowed due to desk over funds; keep limit at current. | code_risk_band green; utilization 0.96; drawn_growth 237.5 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 238 a week / last year's rise over the same weeks 216 / purchase lot 289, rated green: ra; funds: desk exposure would be 60878, limit 59657; cut to 5874 |
| B07 School supplies | 1,410 | held 5,334 | Amber risk band with low utilization and credit falls; trimmed limit to drawn due to desk over funds and low usage. | code_risk_band amber; utilization 0.26; credit_falls_in_a_row 6 | keep_fed: asked 1410 is under what it will need 5701 (drawn 1410 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 46 a week / last year's rise over the same weeks 3772 / purchase lot 0, rated amber: rais; funds: desk exposure would be 60024, limit 59657; cut to 5334 |
| B08 Coffee export | 3,109 | 4,669 → 3,502 | Limit cut to drawn due to losses and thin equity; contract and buyer advance confirmed; no security held, so request security now. | Drawn 3109 below limit 4669; File: Loss of 1.1m, late 11 days last year, thin equity; Visit w3: Washing station ready, contract and buyer advance bank slip present | move_size: asked 3109 is more than 25% from 4669; cut to 3502 |
| B09 Coffee export | 3,112 | held 4,669 | Amber risk band coffee exporter with stable profit; no raise due to desk over funds; keep limit at current. | code_risk_band amber; credit_falls_in_a_row 2; drawn 3112 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 7468 / purchase lot 1908, rated amber: r; move_size: asked 13737 is more than 25% from 4669; cut to 5836; funds: desk exposure would be 60824, limit 59657; cut to 4669 |
| B10 Steel and cement wholesale | 7,337 | held 7,714 | Amber risk band with credit falls; steady profit and utilization; no raise due to desk over funds; keep limit at drawn. | code_risk_band amber; credit_falls_in_a_row 2; drawn 7337 | keep_fed: asked 7337 is under what it will need 8071 (drawn 7337 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o |

### Week 4

Funds 59,657, unallocated -546 at the opening. Limits proposed by: models.

- Visit B10 (Steel and cement wholesale): "Yard busy. The clerk keeps a list of builders and contractors who buy on three weeks' credit."
- Visit B04 (Civil works supplies): "Yard full. The owner shows approved certificates."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B04 Civil works supplies | 6,436 | held 6,902 | Amber risk band, stable drawn with approved certificates shown; no raise due to desk over funds. | statement: drawn rising from 4600 to 5800, utilization 0.93; code_risk_band: amber; visit: yard full with approved certificates | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 589 a week / last year's rise over the same weeks 1748 / purchase lot 0, rated amber: rai; move_size: asked 9003 is more than 25% from 6902; cut to 8628; funds: desk exposure would be 61929, limit 59657; cut to 6902 |
| B06 Edible oil | 5,748 | held 5,874 | Green risk band, growing edible oil buyer with new spend; no raise allowed due to desk over funds. | statement: drawn growing from 4973 to 5283, utilization 0.98; code_risk_band: green; features: new_spend true, season_peak 883 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 258 a week / last year's rise over the same weeks 223 / purchase lot 289, rated green: ra; funds: desk exposure would be 61216, limit 59657; cut to 5874 |
| B07 School supplies | 1,451 | held 5,334 | Green risk band but very low utilization; limit trimmed to drawn to free funds. | statement: drawn around 1300-1350, utilization 0.27; code_risk_band: green; features: weeks_over_limit 0 | keep_fed: asked 1451 is under what it will need 5892 (drawn 1451 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 44 a week / last year's rise over the same weeks 3905 / purchase lot 0, rated green: rais; funds: desk exposure would be 60761, limit 59657; cut to 5334 |
| B08 Coffee export | 3,142 | held 3,502 | Amber risk band with losses but signed contract and buyer's advance seen; limit held at drawn, security advised. | statement: drawn around 3100, utilization 0.9; code_risk_band: amber; file: signed contract and buyer's advance seen | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 5710 / purchase lot 1929, rated amber: r; move_size: asked 11860 is more than 25% from 3502; cut to 4378; funds: desk exposure would be 61079, limit 59657; cut to 3502 |
| B09 Coffee export | 3,141 | held 4,669 | Green risk band, profitable coffee exporter with stable drawn; no raise due to desk over funds. | statement: drawn around 3100, utilization 0.67; code_risk_band: green; file: profitable, no late payments | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 5674 / purchase lot 1908, rated green: r; move_size: asked 11796 is more than 25% from 4669; cut to 5836; funds: desk exposure would be 61370, limit 59657; cut to 4669 |

### Week 5

Funds 59,657, unallocated -2,307 at the opening. Limits proposed by: models.

- Visit B06 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B09 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

- Security registered: B01 (General wholesale)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Building materials | 7,507 | held 6,394 | Limit already below drawn; receipts falling for 11 weeks; main customer slowed; security held; hold limit at drawn. | Drawn 7507 above limit 6394; 11 weeks credit falls in a row; Receipts falling from 905 to 496 over 7 weeks; Main customer slowed; security held | no_raise_on_red: asked 7507 but the statement/visit band is red; held at 6394 |
| B04 Civil works supplies | 6,902 | held 6,902 | Stable civil works supplies borrower with approved certificates, amber risk band; no raise due to desk over funds. | statement: drawn rising from 4669 to 6902, receipts stable ~650 in, ~1200 out; features: util 1.0, credit_falls_in_a_row 3, season_peak 1161 | feed_need: suppliers waiting 105.0 / weeks over limit 0.0 / drawn growing 558 a week / last year's rise over the same weeks 1161 / purchase lot 0, rated amber: r; move_size: asked 8985 is more than 25% from 6902; cut to 8628; funds: desk exposure would be 63690, limit 59657; cut to 6902 |
| B05 Civil works supplies | 6,234 | held 5,666 | Limit equals drawn; receipts falling for 9 weeks; security held; hold limit at drawn and monitor closely. | Drawn 6234 above limit 5666; 9 weeks credit falls in a row; Receipts falling from 665 to 385 over 7 weeks; Security held; late 4 days once | no_raise_on_red: asked 6234 but the statement/visit band is red; held at 5666 |
| B07 School supplies | 1,503 | held 5,334 | Low utilization school supplies borrower; limit trimmed to drawn to reduce unused exposure. | statement: drawn rising from 1319 to 1410, receipts stable ~1070 in, ~1130 out; features: util 0.28, weeks_over_limit 0 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 46 a week / last year's rise over the same weeks 3887 / purchase lot 0, rated green: rais; funds: desk exposure would be 62560, limit 59657; cut to 5334 |
| B08 Coffee export | 3,175 | held 3,502 | Amber coffee exporter with signed contract and buyer's advance; limit cut to drawn; security advised but not yet held. | statement: drawn ~3100, receipts ~150 in, ~170 out; features: code_risk_band amber, contract and advance confirmed | keep_fed: asked 3175 is under what it will need 9795 (drawn 3175 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 3800 / purchase lot 1929, rated amber: r; move_size: asked 9795 is more than 25% from 3502; cut to 4378; funds: desk exposure would be 62840, limit 59657; cut to 3502 |
| B09 Coffee export | 3,170 | held 4,669 | Profitable coffee exporter with green risk band and contract; no raise due to desk over funds. | statement: drawn ~3100, receipts ~150 in, ~170 out; features: code_risk_band green, contract confirmed | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 31 a week / last year's rise over the same weeks 3829 / purchase lot 1908, rated green: r; move_size: asked 9798 is more than 25% from 4669; cut to 5836; funds: desk exposure would be 63131, limit 59657; cut to 4669 |
| B10 Steel and cement wholesale | 8,340 | held 7,714 | Limit below drawn; steady receipts; no raise due to funds limit; ask for security. | Drawn 8340 above limit 7714; 0 credit falls in a row; Stable receipts around 2700-3376 in and 3119-3883 out; Visit week 4: Yard busy; credit buyers list maintained | no_raise_on_red: asked 8340 but the statement/visit band is red; held at 7714 |

### Week 6

Funds 59,657, unallocated -4,040 at the opening. Limits proposed by: models.

- Visit B02 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B05 (Civil works supplies): "Yard full. The owner shows approved certificates."

- Security registered: B03 (Metal works)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B03 Metal works | 5,090 | 5,684 → 5,090 | Drawn below limit; no security held; receipts stable but credit falls 3 weeks; no recent requests; recommend asking for security. | drawn=5090 below limit=5684; credit_falls_in_a_row=3; no security held | red_freeze: rated red (the records): no new money, limit 5684 -> drawn 5090; the room goes back to the desk |
| B04 Civil works supplies | 6,902 | held 6,902 | Stable green civil works supplies borrower fully drawn; no raise due to desk over funds. | Statement: drawn steady at 6902, receipts ~640; Features: utilization 1.0, credit_falls_in_a_row 0, weeks_over_limit 0; Code risk band: green, no security held | feed_need: suppliers waiting 678.0 / weeks over limit 0.0 / drawn growing 411 a week / last year's rise over the same weeks 588 / purchase lot 0, rated green: ra; move_size: asked 8985 is more than 25% from 6902; cut to 8628; funds: desk exposure would be 64115, limit 59657; cut to 6902 |
| B07 School supplies | 1,502 | 5,334 → 4,620 | Low utilization amber school supplies borrower; limit trimmed to drawn to free funds; no raise due to over funds. | Statement: drawn around 1500, receipts ~1070; Features: utilization 0.28, credit_falls_in_a_row 2, weeks_over_limit 0; Code risk band: amber, no security held | free_funds: raises need 9345 but only -4040 is free: unused room trimmed 5334 -> 4620 (uses 28%) |
| B08 Coffee export | 3,212 | held 3,502 | Coffee exporter with signed contract and buyer advance; limit trimmed to drawn; security advised but not yet held; no raise due to over funds. | Statement: drawn steady at 3212, receipts ~150; Features: utilization 0.92, credit_falls_in_a_row 0, season_peak 1859; Code risk band: green, no security held | keep_fed: asked 3212 is under what it will need 7701 (drawn 3212 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 1859 / purchase lot 1929, rated green: r; move_size: asked 7701 is more than 25% from 3502; cut to 4378; funds: desk exposure would be 63265, limit 59657; cut to 3502 |
| B09 Coffee export | 3,203 | held 4,669 | Profitable coffee exporter with contract; limit trimmed to drawn; no raise due to desk over funds. | Statement: drawn steady at 3203, receipts ~150; Features: utilization 0.69, credit_falls_in_a_row 0, season_peak 1918; Code risk band: green, no security held | keep_fed: asked 3203 is under what it will need 7732 (drawn 3203 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 33 a week / last year's rise over the same weeks 1918 / purchase lot 1908, rated green: r; move_size: asked 7732 is more than 25% from 4669; cut to 5836; funds: desk exposure would be 63556, limit 59657; cut to 4669 |

### Week 7

Funds 59,657, unallocated -5,352 at the opening. Limits proposed by: models.

- Visit B03 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B07 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B04 Civil works supplies | 7,340 | held 6,902 | Amber risk band borrower with approved certificates; drawn exceeds limit; hold limit at drawn; no security held but advised. | statement: drawn rising from 4669 to 6902, receipts stable (~650 in, ~1200 out); features: weeks_over_limit=1, suppliers_waiting=828, drawn=7340 > limit=6902; code_risk_band: amber | feed_need: suppliers waiting 828.0 / weeks over limit 1.0 / drawn growing 376 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 8985 is more than 25% from 6902; cut to 8628; funds: desk exposure would be 66297, limit 59657; cut to 7340; desk: the desk refused: over_the_desk_funds |
| B06 Edible oil | 5,068 | held 5,874 | Green risk edible oil buyer growing sales; limit trimmed to drawn due to desk over funds; no security held. | statement: drawn fluctuating around 4518-5748, receipts stable (~1680 in, ~1900 out); features: util=0.86, season_peak=783, lot=289, drawn=5068; code_risk_band: green | keep_fed: asked 5068 is under what it will need 6447 (drawn 5068 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -95 a week / last year's rise over the same weeks 227 / purchase lot 289, rated green: ra; funds: desk exposure would be 65278, limit 59657; cut to 5874 |
| B07 School supplies | 2,920 | held 4,620 | Amber risk borrower with low utilization and steady operations; limit trimmed to drawn; no security held. | statement: drawn rising from 1319 to 1503, receipts stable (~1070 in, ~1140 out); features: util=0.63, season_peak=1357, drawn=2920; code_risk_band: amber | keep_fed: asked 2920 is under what it will need 4705 (drawn 2920 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 378 a week / last year's rise over the same weeks 1357 / purchase lot 0, rated amber: rai; funds: desk exposure would be 65094, limit 59657; cut to 4620 |
| B08 Coffee export | 3,250 | held 3,502 | Green coffee exporter with signed contract and buyer advance; limit trimmed to drawn; security advised but not held. | statement: drawn rising from 3045 to 3212, receipts stable (~145 in, ~175 out); features: lot=1929, contract and buyer advance confirmed; code_risk_band: green | keep_fed: asked 3250 is under what it will need 5729 (drawn 3250 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 35 a week / last year's rise over the same weeks 29 / purchase lot 1929, rated green: rai; move_size: asked 5729 is more than 25% from 3502; cut to 4378; funds: desk exposure would be 65885, limit 59657; cut to 3502 |
| B09 Coffee export | 3,237 | held 4,669 | Green coffee exporter profitable with contract; limit trimmed to drawn due to desk over funds; security advised. | statement: drawn rising from 3045 to 3203, receipts stable (~150 in, ~175 out); features: lot=1908, contract confirmed; code_risk_band: green | keep_fed: asked 3237 is under what it will need 5743 (drawn 3237 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 31 a week / last year's rise over the same weeks 75 / purchase lot 1908, rated green: rai; funds: desk exposure would be 66083, limit 59657; cut to 4669 |

### Week 8

Funds 59,657, unallocated -8,057 at the opening. Limits proposed by: models.

- Visit B08 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B04 (Civil works supplies): "Yard full. The owner shows approved certificates."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B04 Civil works supplies | 7,944 | held 6,902 | Drawn 7944 exceeds limit 6902; receipts stable; approved certificates shown; no security held; ask for security. | drawn 7944 > limit 6902; visit w8: yard full, owner shows approved certificates; notes: amber borrower with certificates; hold at drawn | no_raise_on_red: asked 7944 but the statement/visit band is red; held at 6902 |
| B06 Edible oil | 5,444 | held 5,874 | Green risk band edible oil buyer with growing sales; limit trimmed to drawn due to desk over funds; no raise allowed. | statement: drawn 5444, season_peak 712, lot 289; features: util 0.93, drawn_growth -76, new_spend true | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -76 a week / last year's rise over the same weeks 203 / purchase lot 289, rated green: ra; funds: desk exposure would be 68370, limit 59657; cut to 5874 |
| B07 School supplies | 4,340 | held 4,620 | Amber risk with 4 credit falls in a row; low utilization; limit trimmed to drawn; no raise due to over funds. | statement: drawn 4340, credit_falls_in_a_row 4; features: util 0.94, drawn_growth 722, weeks_over_limit 0 | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 722 a week / last year's rise over the same weeks 51 / purchase lot 0, rated amber: raise; funds: desk exposure would be 67925, limit 59657; cut to 4620 |
| B08 Coffee export | 3,274 | held 3,502 | Green coffee exporter with signed contract and buyer's advance; fund lots up to drawn; security advised; no raise due to over funds. | statement: drawn 3274, lot 1929, contract and buyer's advance confirmed; features: util 0.93, credit_falls_in_a_row 0 | keep_fed: asked 3274 is under what it will need 5724 (drawn 3274 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 33 a week / last year's rise over the same weeks 0 / purchase lot 1929, rated green: rais; move_size: asked 5724 is more than 25% from 3502; cut to 4378; funds: desk exposure would be 68590, limit 59657; cut to 3502 |
| B09 Coffee export | 3,258 | held 4,669 | Green coffee exporter with contract; limit trimmed to drawn; security advised; no raise due to over funds. | statement: drawn 3258, lot 1908, contract confirmed; features: util 0.7, credit_falls_in_a_row 0 | keep_fed: asked 3258 is under what it will need 5747 (drawn 3258 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 29 a week / last year's rise over the same weeks 58 / purchase lot 1908, rated green: rai; funds: desk exposure would be 68792, limit 59657; cut to 4669 |
| B10 Steel and cement wholesale | 9,947 | held 7,714 | Drawn 9947 exceeds limit 7714; receipts stable; no security held; ask for security. | drawn 9947 > limit 7714; visit w4: yard busy; clerk keeps list of buyers on credit; notes: hold limit at drawn; ask for security | no_raise_on_red: asked 9947 but the statement/visit band is red; held at 7714 |

### Week 9

Funds 59,657, unallocated -9,285 at the opening. Limits proposed by: models.

- Visit B06 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B09 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

- Security registered: B06 (Edible oil)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B04 Civil works supplies | 4,001 | 6,902 → 5,176 | Amber risk with flat profit and large receivables; no security held; cut limit to drawn to reduce risk and ask for security early. | statement: drawn 4669 to 7340, utilization 0.58, no suppliers waiting; file: late 6 days once, approved certificates shown; notes: cut limit to drawn; ask for security | keep_fed: asked 4001 is under what it will need 4402 (drawn 4001 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; move_size: asked 4402 is more than 25% from 6902; cut to 5176 |
| B06 Edible oil | 5,590 | 5,874 → 5,590 | Limit above drawn; receipts stable or rising; no security held; ask for security while trading; no raise due to desk over funds. | limit 5874 > drawn 5590; receipts stable or rising (w5-w9 around 1627-1786); visit w9: presses at full capacity; new import contracts on desk | red_freeze: rated red (the records): no new money, limit 5874 -> drawn 5590; the room goes back to the desk |
| B07 School supplies | 5,032 | held 4,620 | Amber risk with 1 week over limit and suppliers waiting; no security held; limit trimmed to drawn due to desk over funds; no raise allowed. | statement: drawn 1319 to 2920, utilization 1.09, weeks_over_limit 1, suppliers_waiting 730; file: steady profit, no ask; notes: limit trimmed to drawn; no raise due to over funds | feed_need: suppliers waiting 730.0 / weeks over limit 1.0 / drawn growing 882 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 6339 is more than 25% from 4620; cut to 5775; funds: desk exposure would be 67675, limit 59657; cut to 5032; desk: the desk refused: over_the_desk_funds |
| B08 Coffee export | 3,314 | held 3,502 | Green risk band coffee exporter with signed contract and buyer's advance; no security held; limit trimmed to drawn due to desk over funds; security advised. | statement: drawn 3045 to 3274, utilization 0.95, lot 1929; file: contract and buyer's advance confirmed; notes: limit trimmed to drawn; security advised | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 35 a week / last year's rise over the same weeks 0 / purchase lot 1929, rated green: rais; move_size: asked 5768 is more than 25% from 3502; cut to 4378; funds: desk exposure would be 67808, limit 59657; cut to 3502 |
| B09 Coffee export | 3,294 | held 4,669 | Green risk band coffee exporter with contract; no security held; limit trimmed to drawn due to desk over funds; security advised. | statement: drawn 3045 to 3258, utilization 0.71, lot 1908; file: contract in office, owner waiting buyer confirmation; notes: limit trimmed to drawn; security advised | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 31 a week / last year's rise over the same weeks 40 / purchase lot 1908, rated green: rai; funds: desk exposure would be 68030, limit 59657; cut to 4669 |

### Week 10

Funds 59,657, unallocated -7,768 at the opening. Limits proposed by: models.

- Visit B03 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B07 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B03 Metal works | 5,090 | held 5,090 | Amber risk band, stable drawn and utilization; security held; no raise due to desk over funds. | code_risk_band=amber; drawn=5090 = limit=5090; features.util=1.0 | feed_need: suppliers waiting 583.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; funds: desk exposure would be 66190, limit 59657; cut to 5090 |
| B04 Civil works supplies | 499 | 5,176 → 3,882 | Green risk but large credit falls and late payment; trimmed limit to drawn; no security held yet, ask for security early due to exposure and signs. | code_risk_band=green; drawn=499 < limit=5176; features.credit_falls_in_a_row=1 | keep_fed: asked 499 is under what it will need 549 (drawn 499 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut only; move_size: asked 549 is more than 25% from 5176; cut to 3882 |
| B06 Edible oil | 4,498 | 5,590 → 4,498 | Limit trimmed to drawn; sales up 60%; security held; no raise due to desk over funds; no harsh step needed. | drawn 4498 = limit 5590 trimmed to 4498; sales up 60%; security held | red_freeze: rated red (the records): no new money, limit 5590 -> drawn 4498; the room goes back to the desk |
| B07 School supplies | 5,125 | held 4,620 | Amber risk with credit falls in a row and suppliers waiting; trimmed limit to drawn; no security held; no raise due to desk over funds. | code_risk_band=amber; drawn=5125 > limit=4620; features.credit_falls_in_a_row=6 | feed_need: suppliers waiting 730.0 / weeks over limit 2.0 / drawn growing 906 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: rais; move_size: asked 6441 is more than 25% from 4620; cut to 5775; funds: desk exposure would be 65689, limit 59657; cut to 5125; desk: the desk refused: over_the_desk_funds |
| B08 Coffee export | 3,340 | held 3,502 | Green risk coffee exporter with signed contract and buyer's advance; trimmed limit to drawn; security advised but not yet held; no raise due to desk over funds. | code_risk_band=green; drawn=3340 < limit=3502; features.protect=signed contract and buyer's advance | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 0 / purchase lot 1929, rated green: rais; move_size: asked 5796 is more than 25% from 3502; cut to 4378; funds: desk exposure would be 65915, limit 59657; cut to 3502 |
| B09 Coffee export | 3,331 | held 4,669 | Amber risk coffee exporter with contract present; trimmed limit to drawn; security advised; no raise due to desk over funds. | code_risk_band=amber; drawn=3331 < limit=4669; notes: profitable green coffee exporter; security advised | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 20 / purchase lot 1908, rated amber: rai; funds: desk exposure would be 66155, limit 59657; cut to 4669 |

### Week 11

Funds 59,657, unallocated -5,022 at the opening. Limits proposed by: code.

- Visit B08 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B04 (Civil works supplies): "Yard full. The owner shows approved certificates."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B03 Metal works | 5,090 | held 5,090 | Mixed signs; hold the limit and watch the next statement | statement: credits change 0.03, util 100%, swing 2% | feed_need: suppliers waiting 674.0 / weeks over limit 0.0 / drawn growing 0 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; funds: desk exposure would be 64813, limit 59657; cut to 5090 |
| B04 Civil works supplies | 298 | 3,882 → 2,912 | Mixed signs; hold the limit and watch the next statement | statement: credits change -0.08, util 8%, swing 192%; visit: Yard full. The owner shows approved certificates. | free_funds: raises need 6594 but only -5022 is free: unused room trimmed 3882 -> 343 (uses 8%); move_size: asked 343 is more than 25% from 3882; cut to 2912 |
| B06 Edible oil | 3,298 | 4,498 → 4,351 | Steady; no change needed | statement: credits change 0.62, util 73%, swing 24% | free_funds: raises need 6594 but only -1483 is free: unused room trimmed 4498 -> 4351 (uses 73%) |
| B07 School supplies | 4,620 | held 4,620 | Receipts growing and the line swings with trade; one small step up | statement: credits change 0.57, util 100%, swing 78% | feed_need: suppliers waiting 30.0 / weeks over limit 0.0 / drawn growing 425 a week / last year's rise over the same weeks 0 / purchase lot 0, rated green: raise; move_size: asked 6518 is more than 25% from 4620; cut to 5775; funds: desk exposure would be 64717, limit 59657; cut to 4620 |
| B08 Coffee export | 3,367 | held 3,502 | Steady; no change needed | statement: credits change 0.01, util 96%, swing 5%; visit: Washing station ready. The contract and the bank slip of the buyer's advance are in the office. | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 29 a week / last year's rise over the same weeks 0 / purchase lot 1929, rated green: rais; move_size: asked 5826 is more than 25% from 3502; cut to 4378; funds: desk exposure would be 64438, limit 59657; cut to 3502 |
| B09 Coffee export | 3,355 | held 4,669 | Steady; no change needed | statement: credits change -0.03, util 72%, swing 3% | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 0 / purchase lot 1908, rated green: rais; funds: desk exposure would be 64683, limit 59657; cut to 4669 |

### Week 12

Funds 59,657, unallocated -3,922 at the opening. Limits proposed by: models.

- Visit B06 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."
- Visit B09 (Coffee export): "Washing station ready. The contract is in the office. The owner is waiting for the buyer to confirm."

- Security registered: B04 (Civil works supplies)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B03 Metal works | 5,107 | held 5,090 | Amber risk, stable drawn slightly above limit; hold at drawn due to desk over funds and no new spend. | statement: drawn stable around 5090; features: drawn 5107, weeks_over_limit 1, suppliers_waiting 682; code_risk_band: amber | feed_need: suppliers waiting 682.0 / weeks over limit 1.0 / drawn growing 4 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; move_size: asked 6406 is more than 25% from 5090; cut to 6362; funds: desk exposure would be 63298, limit 59657; cut to 5107; desk: the desk refused: over_the_desk_funds |
| B04 Civil works supplies | 128 | 2,912 → 2,184 | Limit cut to drawn as receipts fell sharply from w8 to w10 and drawn dropped; approved certificates confirm ongoing projects but receipts remain unstable. | w8 receipts 5991, drawn 7944; w9 receipts 4716, drawn 4001; w10 receipts 1409, drawn 499 | move_size: asked 128 is more than 25% from 2912; cut to 2184 |
| B06 Edible oil | 3,572 | held 4,351 | Green risk edible oil buyer with season peak and lots; drawn below limit; hold at drawn due to desk over funds; security held. | statement: drawn 5748 down to 4498; features: drawn 3572, season_peak 578, lot 289; code_risk_band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing -468 a week / last year's rise over the same weeks 298 / purchase lot 289, rated green: r; funds: desk exposure would be 62267, limit 59657; cut to 4351 |
| B07 School supplies | 3,465 | 4,620 → 3,812 | Green risk school supplies with stable profit; drawn below limit; hold at drawn due to desk over funds; no security held. | statement: drawn rising from 1451 to 5125; features: drawn 3465, credits_change 1.14, credit_falls_in_a_row 1; code_risk_band: green | keep_fed: asked 3700 is under what it will need 3812 (drawn 3465 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o |
| B08 Coffee export | 3,396 | held 3,502 | Amber risk coffee exporter with signed contract and buyer's advance; drawn near limit; hold at drawn due to desk over funds; security advised. | statement: drawn 3142 rising to 3367; features: lot 1929, contract and buyer's advance present; code_risk_band: amber | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 30 a week / last year's rise over the same weeks 0 / purchase lot 1929, rated amber: rais; move_size: asked 5858 is more than 25% from 3502; cut to 4378; funds: desk exposure would be 62919, limit 59657; cut to 3502 |
| B09 Coffee export | 3,395 | held 4,669 | Green risk coffee exporter with contract present; drawn near limit; hold at drawn due to desk over funds; security advised. | statement: drawn 3141 rising to 3355; features: lot 1908, contract present; code_risk_band: green | feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 34 a week / last year's rise over the same weeks 0 / purchase lot 1908, rated green: rais; funds: desk exposure would be 63208, limit 59657; cut to 4669 |

### Week 13

Funds 59,657, unallocated -2,395 at the opening. Limits proposed by: models.

- Visit B03 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B07 (School supplies): "Shop calm. The owner talks about the new school term."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B03 Metal works | 5,116 | held 5,090 | Amber risk, stable drawn, small drawn growth, suppliers waiting; hold limit at drawn; security held. | statement: drawn 4975 to 5090, weeks_over_limit 2, suppliers_waiting 682; code_risk_band amber, credit_falls_in_a_row 1 | feed_need: suppliers waiting 682.0 / weeks over limit 2.0 / drawn growing 6 a week / last year's rise over the same weeks 0 / purchase lot 0, rated amber: raised; move_size: asked 6436 is more than 25% from 5090; cut to 6362; funds: desk exposure would be 61248, limit 59657; cut to 5116; desk: the desk refused: over_the_desk_funds |
| B04 Civil works supplies | 108 | 2,184 → 1,638 | Receipts fell sharply from w8 to w11, drawn reduced but still above receipts; approved certificates confirm ongoing projects but risk remains. | w8 receipts 5991, w9 4716, w10 1409, w11 1385 show steep fall; drawn fell from 7944 (w8) to 298 (w11), limit 2184 now cut to drawn 108; Past visits w8 and w11 confirm yard full with approved certificates | move_size: asked 108 is more than 25% from 2184; cut to 1638 |
| B06 Edible oil | 3,800 | 4,351 → 3,800 | Sales up 60%, steady receipts, limit pinned at drawn; desk over funds so no raise; security held. | w5-w11 receipts steady around 1600-1750; drawn reduced from 5590 (w9) to 3298 (w11), limit 4351 cut to drawn 3800; Past visits w9 and w12 confirm full capacity and new import contracts | red_freeze: rated red (the records): no new money, limit 4351 -> drawn 3800; the room goes back to the desk |
| B07 School supplies | 2,316 | 3,812 → 2,859 | Amber risk, credit falls in a row 2, utilization moderate; hold limit at drawn; no security held. | statement: drawn 1503 to 4620, credits_change 0.35, credit_falls_in_a_row 2; code_risk_band amber | keep_fed: asked 2316 is under what it will need 2548 (drawn 2316 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; move_size: asked 2548 is more than 25% from 3812; cut to 2859 |
| B08 Coffee export | 3,425 | held 3,502 | Amber risk coffee exporter with signed contract and buyer's advance; security advised; hold limit at drawn. | statement: drawn 3175 to 3396, contract and buyer's advance confirmed; code_risk_band amber, lot 1929 | keep_fed: asked 3425 is under what it will need 5890 (drawn 3425 + suppliers waiting + last year's peak before the valuation + lot) and it is rated amber; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 28 a week / last year's rise over the same weeks 0 / purchase lot 1929, rated amber: rais; move_size: asked 5890 is more than 25% from 3502; cut to 4378; funds: desk exposure would be 60878, limit 59657; cut to 3502 |
| B09 Coffee export | 3,422 | held 4,669 | Green risk coffee exporter with contract present; security advised; hold limit at drawn. | statement: drawn 3170 to 3395, contract present; code_risk_band green, lot 1908 | keep_fed: asked 3422 is under what it will need 5864 (drawn 3422 + suppliers waiting + last year's peak before the valuation + lot) and it is rated green; cut o; feed_need: suppliers waiting 0.0 / weeks over limit 0.0 / drawn growing 32 a week / last year's rise over the same weeks 0 / purchase lot 1908, rated green: rais; move_size: asked 5864 is more than 25% from 4669; cut to 5836; funds: desk exposure would be 61169, limit 59657; cut to 4669 |
