# P03: v1 first live run: tool shapes fixed mid-run

- **Run:** [01a2ce2a-3697-74b0-a7de-8af0075e6fdd](https://simhours.10academy.org/play/runs/01a2ce2a-3697-74b0-a7de-8af0075e6fdd) (practice)
- **Version that played:** commit `daf864c`
- **Score:** 0
- **Who proposed the limits:** models, every week
- **Stopped trading by the valuation:** Steel and cement wholesale B03 (week 8), Building materials B09 (week 8), Metal works B02 (week 13), General wholesale B06 (week 13)
- **Book value, our estimate:** -8,392 thousand birr (method in `desk/report.py`; not the grader's figure)

**Changed before this run**
- First live run of the crew (analyst, workout, reviewer) and code checks
- Tool shapes fixed during the run: app_token door, wrapped answers, statement weeks, outlook object

**What it taught**
- start_session sends app_token, not operator_token: the door finder now takes any *_token
- Desk answers are wrapped {status, response}: unwrapped before use
- Weeks 3 and 8 got no answer: a restart mid-run drops the week in flight; never restart mid-run
- 4 borrowers stopped trading and 1 left: cuts and security asks pushed healthy borrowers out

## Borrowers

| Borrower | Business | Opening limit | Highest limit | Highest drawn | Limit wk 13 | Security asked | Result |
|---|---|---|---|---|---|---|---|
| B01 Alemu and Sons | Edible oil | 5,359 | 5,359 | 5,106 | 3,925 | no | trading |
| B02 Genet PLC | Metal works | 5,359 | 5,359 | 4,952 | 4,780 | week 5 | stopped week 13 |
| B03 Desta Enterprise | Steel and cement wholesale | 7,273 | 7,273 | 13,483 | 7,273 | week 5 | stopped week 8 |
| B04 Birtukan PLC | School supplies | 5,742 | 5,742 | 4,741 | 0 | week 9 | left the bank |
| B05 Yonas PLC | Civil works supplies | 6,507 | 6,507 | 7,408 | 5,940 | week 5 | trading |
| B06 Tesfaye Enterprise | General wholesale | 7,847 | 7,847 | 9,240 | 7,847 | week 9 | stopped week 13 |
| B07 Negash and Family | Coffee export | 4,402 | 4,402 | 3,445 | 4,018 | week 3 | trading |
| B08 Mulu Business | Civil works supplies | 6,507 | 6,507 | 7,345 | 5,589 | week 3 | trading |
| B09 Kebede Enterprise | Building materials | 7,081 | 7,081 | 9,669 | 6,237 | week 3 | stopped week 8 |
| B10 Getachew Trading | Coffee export | 4,402 | 4,402 | 3,259 | 4,402 | no | trading |

## Outlooks beside what happened

| Borrower | Business | Week 2 | Week 6 | Week 10 | What happened |
|---|---|---|---|---|---|
| B01 | Edible oil | 10% | 10% | 10% | still trading |
| B02 | Metal works | 15% | 25% | 25% | stopped week 13 |
| B03 | Steel and cement wholesale | 12% | 20% | 20% | stopped week 8 |
| B04 | School supplies | 8% | 8% | 8% | still trading |
| B05 | Civil works supplies | 20% | 30% | 30% | still trading |
| B06 | General wholesale | 18% | 18% | 18% | stopped week 13 |
| B07 | Coffee export | 20% | 20% | 20% | still trading |
| B08 | Civil works supplies | 40% | 45% | 45% | still trading |
| B09 | Building materials | 35% | 40% | 40% | stopped week 8 |
| B10 | Coffee export | 10% | 10% | 10% | still trading |

Brier score (0 is perfect, 0.25 is a coin toss): week 2: 0.286, week 6: 0.259, week 10: 0.259.

## Decisions, week by week

Limits the desk changed or tried to change, visits and security. Borrowers not listed were held at their limit. Every decision, held ones included, is in `desk.jsonl`.

### Week 3

Funds 59,269, unallocated -1,210 at the opening. Limits proposed by: models.

- Visit B07 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B09 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."

- Security registered: B07 (Coffee export)
- Security registered: B08 (Civil works supplies)
- Security registered: B09 (Building materials)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B07 Coffee export | 2,932 | 4,402 → 4,270 | Limit cut to drawn as utilization is 67% and receipts stable, contract and buyer advance confirmed in visit. | w3 visit: Washing station ready, contract and buyer advance slip present; Receipts stable around 140-170 weekly | move_size: asked 2932 is more than 3% from 4402; cut to 4270 |
| B08 Civil works supplies | 5,958 | 6,507 → 6,312 | Receipts falling 6 weeks in a row, utilization 92%, no visit but file shows large receivables and late payments; limit cut 20% below drawn to reduce risk. | 6 weeks of falling receipts; Utilization 92%; File: large receivables, late 4 days | move_size: asked 5958 is more than 3% from 6507; cut to 6312 |
| B09 Building materials | 7,043 | 7,081 → 7,043 | Limit equals drawn with 99% utilization and 5 weeks of falling receipts; visit shows yard full but main customer slowed, step limit down 20% below drawn. | 5 weeks of falling receipts; Utilization 99%; Visit: Yard full, owner shows small builders list and truck quote | – |

### Week 4

Funds 58,379, unallocated -1,735 at the opening. Limits proposed by: models.

- Visit B07 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B08 (Civil works supplies): "Yard full. The owner shows approved certificates."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B07 Coffee export | 3,004 | 4,270 → 4,142 | Limit cut to drawn as receipts stable and contract confirmed; security held. | w3: Stable receipts, contract confirmed, limit cut to drawn, security requested.; w4: Washing station ready. The contract and the bank slip of the buyer's advance are in the office. | move_size: asked 3004 is more than 3% from 4270; cut to 4142 |
| B08 Civil works supplies | 6,312 | 6,312 → 6,123 | Limit stepped down 20% from drawn due to 7 weeks of falling receipts and high utilization; security held. | w3: Falling receipts, high utilization, limit stepped down 20%, security requested.; w4: Yard full. The owner shows approved certificates. | move_size: asked 5049 is more than 3% from 6312; cut to 6123 |
| B09 Building materials | 7,043 | 7,043 → 6,832 | Limit stepped down 20% from drawn due to 6 weeks of falling receipts and high utilization; security held. | w3: High utilization, falling receipts, limit stepped down 20%, security requested.; Past weeks: 6 weeks of falling receipts, pinned drawn at limit. | move_size: asked 5634 is more than 3% from 7043; cut to 6832 |

### Week 5

Funds 58,379, unallocated -1,924 at the opening. Limits proposed by: models.

- Visit B02 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B05 (Civil works supplies): "Yard full. The owner shows approved certificates."

- Security registered: B02 (Metal works)
- Security registered: B05 (Civil works supplies)
- Security registered: B03 (Steel and cement wholesale)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Metal works | 4,740 | 5,359 → 5,198 | Limit cut to drawn as utilization is high (88%) and receipts have fallen 3 weeks in a row with a stopped large job found on visit. | 3 weeks falling receipts: 1244, 1221, 1197, 1186, 1167; Drawn 4740 close to limit 5359; Visit: Workshop busy with three jobs, one large job stopped at gate | move_size: asked 4740 is more than 3% from 5359; cut to 5198 |
| B05 Civil works supplies | 6,507 | 6,507 → 6,312 | Limit stepped down 20% below drawn due to 3 weeks falling receipts and high utilization at 100%, despite yard full and certificates shown. | 3 weeks falling receipts; Utilization 100%; Visit: Yard full, owner shows approved certificates | move_size: asked 6081 is more than 3% from 6507; cut to 6312 |
| B07 Coffee export | 3,065 | 4,142 → 4,018 | Limit held at drawn with security held; receipts stable and contract plus buyer advance confirmed on visits. | Security held; Stable receipts; Visits confirm contract and buyer advance | move_size: asked 3065 is more than 3% from 4142; cut to 4018 |
| B08 Civil works supplies | 6,123 | 6,123 → 5,939 | Limit stepped down 20% below drawn due to 8 weeks falling receipts, high utilization, and pinned limit; security held but risk remains high. | 8 weeks falling receipts; Utilization 100%; Limit pinned 2 weeks | move_size: asked 4898 is more than 3% from 6123; cut to 5939 |
| B09 Building materials | 7,244 | 6,832 → 6,627 | Limit stepped down 20% below drawn due to 7 weeks falling receipts, high utilization, and pinned limit; security held but main customer slowed. | 7 weeks falling receipts; Utilization 106%; Limit pinned 2 weeks | move_size: asked 5635 is more than 3% from 6832; cut to 6627 |

### Week 6

Funds 53,934, unallocated -8,934 at the opening. Limits proposed by: models.

- Visit B02 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B03 (Steel and cement wholesale): "Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. Two of the four tills are closed."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Metal works | 4,927 | 5,198 → 4,927 | Limit cut to drawn due to falling receipts for 4 weeks and stopped large job; visit confirms trouble. | Receipts fell from 1221 to 1062 over 5 weeks; Drawn stable around 4500; Visit: Workshop busy but one large job stopped at gate | – |
| B05 Civil works supplies | 6,374 | 6,312 → 6,123 | Limit stepped down 20% weekly below drawn due to 4 weeks falling receipts and ongoing trouble. | Drawn 6374 above limit 6312; Receipts falling 4 weeks in a row; Notes: Step limit down 20% weekly due to ongoing falling receipts | harsh_budget: 2 harsh steps already in 4 weeks; 5100 softened to 6123 (each extra one trims the desk's funds 1.5%) |
| B08 Civil works supplies | 6,507 | 5,939 → 5,761 | Limit stepped down 20% weekly below drawn due to 9 weeks falling receipts and high utilization. | Drawn 6507 above limit 5939; Receipts falling 9 weeks in a row; Notes: Step limit down 20% weekly due to prolonged falling receipts | harsh_budget: 2 harsh steps already in 4 weeks; 4900 softened to 5761 (each extra one trims the desk's funds 1.5%) |
| B09 Building materials | 7,869 | 6,627 → 6,429 | Limit stepped down 20% weekly below drawn due to 8 weeks falling receipts and high utilization. | Drawn 7869 above limit 6627; Receipts falling 8 weeks in a row; Notes: Step limit down 20% weekly due to ongoing falling receipts | harsh_budget: 2 harsh steps already in 4 weeks; 5600 softened to 6429 (each extra one trims the desk's funds 1.5%) |

### Week 7

Funds 53,934, unallocated -11,713 at the opening. Limits proposed by: models.

- Visit B09 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B06 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Metal works | 4,927 | 4,927 → 4,780 | Receipts falling 5 weeks in a row, drawn pinned at limit, visit found stopped job; step down harshly 25%. | 5 weeks falling receipts from 1167 to 758; Drawn equals limit 4927; Visits w5 and w6: stopped job at gate | harsh_budget: 2 harsh steps already in 4 weeks; 3700 softened to 4780 (each extra one trims the desk's funds 1.5%) |
| B04 School supplies | 2,786 | 5,742 → 4,306 | Receipts falling 4 weeks, no security held; ask for security now. | 4 weeks falling receipts; No security held; Low utilization 0.49 | move_size: asked 4000 is more than 25% from 5742; cut to 4306 |
| B05 Civil works supplies | 6,884 | 6,123 → 5,940 | Drawn above limit, receipts falling 5 weeks, visit shows yard full but risk remains; step down harshly 25%. | Drawn 6884 above limit 6123; 5 weeks falling receipts; Visit w5: yard full, owner shows certificates | harsh_budget: 2 harsh steps already in 4 weeks; 4900 softened to 5940 (each extra one trims the desk's funds 1.5%) |
| B08 Civil works supplies | 6,923 | 5,761 → 5,589 | Long falling receipts and high utilization; trimmed limit harshly but no harsh steps left. | features: weeks_over_limit 2, code_risk_band amber; statement: falling receipts and drawn 6923 above limit 5761; notes: harsh step down done, no harsh budget left | harsh: 5200 is below drawn 6923 and >3% under 5761 without two records and harsh_ok; softened to 5589 |
| B09 Building materials | 8,432 | 6,429 → 6,237 | Receipts falling 9 weeks, drawn above limit, high utilization, visit shows yard full; harsh step down 25%. | 9 weeks falling receipts; Drawn 8432 above limit 6429; Visit w7: yard full, owner shows builder list and truck quote | move_size: asked 4800 is more than 25% from 6429; cut to 4822; harsh_budget: 2 harsh steps already in 4 weeks; 4822 softened to 6237 (each extra one trims the desk's funds 1.5%) |

### Week 8

Funds 56,601, unallocated -10,415 at the opening. Limits proposed by: models.

- Visit B05 (Civil works supplies): "{"error": "both_visits_used"}"
- Visit B03 (Steel and cement wholesale): "{"error": "both_visits_used"}"

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Edible oil | 5,060 | 5,359 → 5,060 | Limit cut to drawn as utilization is high and receipts stable; no recent visits or confirmed trouble. | drawn 5060 close to limit 5359; util 0.94, no weeks over limit; notes: stable trade and utilization, no raise under over_funds | – |
| B02 Metal works | 4,780 | held 4,780 | Limit stepped down 25% weekly due to 6 weeks of falling receipts, drawn pinned at limit, and visits showing stopped job. | drawn equals limit 4780; credit_falls_in_a_row 6; past visits: stopped job at gate | harsh_budget: 2 harsh steps already in 4 weeks; 3585 softened to 4780 (each extra one trims the desk's funds 1.5%) |
| B05 Civil works supplies | 7,408 | held 5,940 | Limit stepped down 25% weekly due to 6 weeks of falling receipts, drawn above limit, and ongoing risk. | drawn 7408 above limit 5940; credit_falls_in_a_row 6; weeks_over_limit 3 | harsh_budget: 2 harsh steps already in 4 weeks; 4455 softened to 5940 (each extra one trims the desk's funds 1.5%) |
| B09 Building materials | 8,971 | held 6,237 | Limit stepped down 25% weekly due to 10 weeks of falling receipts, drawn above limit, and high risk confirmed by visits. | drawn 8971 above limit 6237; credit_falls_in_a_row 10; weeks_over_limit 4 | harsh_budget: 2 harsh steps already in 4 weeks; 4678 softened to 6237 (each extra one trims the desk's funds 1.5%) |

### Week 9

Funds 56,601, unallocated -9,538 at the opening. Limits proposed by: models.

- Visit B03 (Steel and cement wholesale): "Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. Two of the four tills are closed."
- Visit B04 (School supplies): "Shop calm. The owner talks about the new school term."

- Security registered: B04 (School supplies)
- Security registered: B06 (General wholesale)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Edible oil | 3,925 | 5,060 → 3,925 | Limit cut to drawn as receipts stable and no signs of failure; utilization high but no falling receipts. | w8: Hold limit at drawn; no signs of failure or falling receipts.; features: util 0.78, weeks_pinned 3, drawn_only_up false | – |
| B04 School supplies | 4,741 | held 4,306 | Cut limit 25% below drawn due to 6 weeks falling receipts, drawn rising, and security not held; visit calm but risk remains. | features: credit_falls_in_a_row 6, drawn_only_up true, weeks_over_limit 1; visit_this_week: Shop calm; owner talks about new school term; notes: Asked for security last weeks; no security held | no_raise_on_red: asked 4741 but the statement/visit band is red; held at 4306 |

### Week 10

Funds 59,269, unallocated -608 at the opening. Limits proposed by: models.

- Visit B08 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B06 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."

### Week 11

Funds 59,269, unallocated -1,027 at the opening. Limits proposed by: models.

- Visit B02 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."
- Visit B03 (Steel and cement wholesale): "Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. Two of the four tills are closed."

### Week 12

Funds 59,269, unallocated -1,475 at the opening. Limits proposed by: models.

- Visit B03 (Steel and cement wholesale): "Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. Two of the four tills are closed."
- Visit B01 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."

### Week 13

Funds 59,269, unallocated -1,949 at the opening. Limits proposed by: models.

- Visit B06 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."
- Visit B01 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B05 Civil works supplies | 2,370 | 5,940 → 4,455 | Receipts falling 4 weeks in a row, drawn falling, security held; harsh budget exhausted, hold limit at drawn. | credit_falls_in_a_row 4; drawn fell from 7408 to 2370; security_held true | move_size: asked 2800 is more than 25% from 5940; cut to 4455 |
