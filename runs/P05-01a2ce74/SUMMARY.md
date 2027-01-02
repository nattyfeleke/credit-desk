# P05: v3 LangGraph + keep-fed rules

- **Run:** [01a2ce74-f5a5-76b4-9711-556a77bfe4e9](https://simhours.10academy.org/play/runs/01a2ce74-f5a5-76b4-9711-556a77bfe4e9) (practice)
- **Version that played:** commit `581a245`
- **Score:** 0
- **Who proposed the limits:** models, every week
- **Stopped trading by the valuation:** Building materials B03 (week 9), Steel and cement wholesale B07 (week 10), School supplies B08 (week 10), General wholesale B10 (week 15)
- **Book value, our estimate:** -7,101 thousand birr (method in `desk/report.py`; not the grader's figure)

**Changed before this run**
- Agent rewritten as a LangGraph StateGraph (open_week, read_statements, plan_visits, analyst, workout, reviewer, apply_checks, outlooks)
- keep_fed / feed_need / free_funds code rules: healthy borrowers never cut under drawn + suppliers waiting
- Security only for borrowers the records rate red; harsh-step budget
- Week 1 token refused, redone by hand; HTTP client rebuilt on refusal from week 2

**What it taught**
- 4 stopped (was 6): B03, B07, B08 in the quarter, B10 in week 15
- The desk answered over_the_desk_funds as a normal result and we recorded raises that never happened (B07, B08)
- The desk started over its funds and a stopped borrower's drawn stays used 12 weeks: raises were blocked most of the quarter
- B08 (school supplies, steady, no request) was trimmed 6312 -> 1709 in weeks 1-4, then its season came (+1467 a week) and it stopped
- Statement net outflow (out - in) tracks drawn with one week's lag: last year's statements (weeks -52..-21) can show a season ahead
- Visits matched the closed files (tills closed, fewer cartons than the stock list) but the word list rated them green
- 7 weeks got no answer although the reply wait was 50 s: the reply timeout is shorter; reply within 8 s now

## Borrowers

| Borrower | Business | Opening limit | Highest limit | Highest drawn | Limit wk 13 | Security asked | Result |
|---|---|---|---|---|---|---|---|
| B01 Birtukan PLC | Coffee export | 4,839 | 4,839 | 3,783 | 4,000 | week 3 | trading |
| B02 Negash and Family | Civil works supplies | 7,153 | 7,153 | 8,103 | 6,840 | week 2 | trading |
| B03 Zewdu Trading | Building materials | 7,784 | 9,176 | 12,009 | 9,176 | week 6 | stopped week 9 |
| B04 Selam and Partners | Coffee export | 4,839 | 4,839 | 3,567 | 3,583 | no | trading |
| B05 Yonas PLC | Edible oil | 5,891 | 5,891 | 5,651 | 5,472 | week 8 | trading |
| B06 Genet PLC | Metal works | 5,891 | 5,891 | 5,724 | 5,891 | no | trading |
| B07 Kebede Enterprise | Steel and cement wholesale | 7,995 | 9,858 | 12,607 | 9,858 | no | stopped week 10 |
| B08 Fikru and Daughters | School supplies | 6,312 | 6,312 | 5,310 | 1,709 | no | stopped week 10 |
| B09 Haile Brothers | Civil works supplies | 7,153 | 7,988 | 8,232 | 2,528 | week 12 | trading |
| B10 Rahel PLC | General wholesale | 8,626 | 8,626 | 8,869 | 7,500 | no | stopped week 15 |

## Outlooks beside what happened

| Borrower | Business | Week 2 | Week 6 | Week 10 | What happened |
|---|---|---|---|---|---|
| B01 | Coffee export | 5% | 20% | 20% | still trading |
| B02 | Civil works supplies | 30% | 40% | 40% | still trading |
| B03 | Building materials | 20% | 40% | 40% | stopped week 9 |
| B04 | Coffee export | 5% | 5% | 5% | still trading |
| B05 | Edible oil | 10% | 10% | 10% | still trading |
| B06 | Metal works | 30% | 45% | 45% | still trading |
| B07 | Steel and cement wholesale | 5% | 5% | 5% | stopped week 10 |
| B08 | School supplies | 25% | 25% | 25% | stopped week 10 |
| B09 | Civil works supplies | 15% | 15% | 15% | still trading |
| B10 | General wholesale | 5% | 20% | 20% | stopped week 15 |

Brier score (0 is perfect, 0.25 is a coin toss): week 2: 0.323, week 6: 0.29, week 10: 0.29.

## Decisions, week by week

Limits the desk changed or tried to change, visits and security. Borrowers not listed were held at their limit. Every decision, held ones included, is in `desk.jsonl`.

### Week 1

Funds 64,488, unallocated -1,995 at the opening. Limits proposed by: models.

- Visit B02 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B03 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B08 School supplies | 1,367 | 6,312 → 4,734 | Trim unused limit due to low utilization 22%, no weeks over limit, amber risk band with credit falls; reduce limit to drawn plus one week need. | Features: utilization 0.22, credit_falls_in_a_row 4, code_risk_band amber; Drawn 1367, old limit 6312 | free_funds: raises need 0 but only -1995 is free: unused room trimmed 6312 -> 1573 (uses 22%); move_size: asked 1573 is more than 25% from 6312; cut to 4734 |

### Week 2

Funds 64,488, unallocated -417 at the opening. Limits proposed by: models.

- Visit B02 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B09 (Civil works supplies): "Yard full. The owner shows approved certificates."

- Security registered: B02 (Civil works supplies)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B04 Coffee export | 3,183 | 4,839 → 3,661 | Green risk band, stable receipts and utilization; no late payments; no raise due to over_funds true. | statement: steady receipts ~150-160k weekly, utilization 66%, no weeks over limit; notes: stable coffee exporter, no late payments | free_funds: raises need 0 but only -417 is free: unused room trimmed 4839 -> 3661 (uses 66%) |
| B08 School supplies | 1,398 | 4,734 → 3,550 | Amber risk band, low utilization 30%, credit falls in a row 5; trim unused limit to reduce desk funds. | statement: utilization 0.30, credit_falls_in_a_row 5, no weeks over limit; notes: school supplies retailer with low utilization, trim unused limit | keep_fed: asked 1398 is under its need 1538 (drawn 1398 + suppliers waiting, +10%) and it is rated amber; cut only the unused room, to 1538; move_size: asked 1538 is more than 25% from 4734; cut to 3550 |

### Week 3

Funds 64,488, unallocated 1,945 at the opening. Limits proposed by: models.

- Visit B01 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B10 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."

- Security registered: B01 (Coffee export)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B01 Coffee export | 3,225 | 4,839 → 4,000 | Limit cut to drawn as utilization is 67% and receipts stable or slightly falling but no consecutive falls or pinned weeks. | Receipts show slight fluctuations but no 3+ weeks falling or 15%+ drop; Drawn 3225, limit 4839, utilization 0.67; Visit confirms washing station ready and contract advance slip present | – |
| B08 School supplies | 1,461 | 3,550 → 2,662 | Amber risk with low utilization; trim unused limit to reduce unused exposure; security advised early. | Utilization 0.41, drawn 1461 below limit 3550; Amber risk band; Credit falls in a row 6 | move_size: asked 2500 is more than 25% from 3550; cut to 2662 |

### Week 4

Funds 64,488, unallocated 3,672 at the opening. Limits proposed by: models.

- Visit B01 (Coffee export): "Washing station ready. The contract and the bank slip of the buyer's advance are in the office."
- Visit B07 (Steel and cement wholesale): "Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. Two of the four tills are closed."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 6,840 | 7,153 → 6,840 | Limit cut to drawn last week; receipts fell 7 weeks in a row, down 15%+; security held; no visit this week but file confirms late payments and large receivables. | Receipts fell 1403 to 401 over 7 weeks; Drawn rose to 6840, limit 7153; File: Late payments, large receivables, shares owners with B09 | – |
| B03 Building materials | 7,784 | 7,784 → 9,176 | Amber risk with strong utilization and suppliers waiting; no raise due to over funds; hold limit at drawn. | statement: utilization 1.0, suppliers_waiting 557; code_risk_band: amber; features: weeks_over_limit 0 | feed_need: suppliers waiting 557.0 / weeks over limit 0.0 and rated amber: raised from 7784 toward its need 9176 |
| B04 Coffee export | 3,257 | 3,661 → 3,583 | Green risk with stable receipts and no late payments; no raise due to over funds; hold limit at drawn. | statement: utilization 0.89, stable receipts; code_risk_band: green; features: weeks_over_limit 0 | keep_fed: asked 3257 is under its need 3583 (drawn 3257 + suppliers waiting, +10%) and it is rated green; cut only the unused room, to 3583 |
| B05 Edible oil | 4,393 | 5,891 → 5,478 | Green risk edible oil with strong sales growth; no raise due to over funds; hold limit at drawn. | statement: utilization 0.75, sales up 60%; code_risk_band: green; features: weeks_over_limit 0 | – |
| B08 School supplies | 1,503 | 2,662 → 1,996 | Green risk with low utilization; trimmed unused limit to reduce funds; security advised early. | statement: utilization 0.56, low utilization; code_risk_band: green; features: weeks_over_limit 0 | keep_fed: asked 1503 is under its need 1654 (drawn 1503 + suppliers waiting, +10%) and it is rated green; cut only the unused room, to 1654; move_size: asked 1654 is more than 25% from 2662; cut to 1996 |

### Week 5

Funds 64,488, unallocated 3,743 at the opening. Limits proposed by: models.

- Visit B02 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B03 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B07 Steel and cement wholesale | 8,002 | 7,995 → 9,858 | Amber risk band with steady profit; no security held; security advised; hold limit at drawn despite slight overdrawn due to suppliers waiting. | Statement shows steady receipts and drawn; Visits confirm yard full and customer list; Code risk band amber | feed_need: suppliers waiting 959.0 / weeks over limit 1.0 and rated amber: raised from 7995 toward its need 9858 |
| B08 School supplies | 1,555 | 1,996 → 1,711 | Green risk band with low utilization; trimmed unused limit to drawn plus week's need; security advised. | Statement shows steady receipts and drawn; Code risk band green; Utilization 0.78 with low swing | keep_fed: asked 1461 is under its need 1711 (drawn 1555 + suppliers waiting, +10%) and it is rated green; cut only the unused room, to 1711 |
| B09 Civil works supplies | 7,153 | 7,153 → 7,988 | Amber risk band confirmed by statement and file; no security held; hold limit at drawn; security advised. | Statement shows steady receipts and drawn; File confirms late payments and receivables; Code risk band amber | feed_need: suppliers waiting 108.0 / weeks over limit 0.0 and rated amber: raised from 7153 toward its need 7988 |

### Week 6

Funds 64,488, unallocated 699 at the opening. Limits proposed by: models.

- Visit B02 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B06 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

- Security registered: B03 (Building materials)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 6,964 | 6,840 → 6,964 | Amber risk with late payments and suppliers waiting; security held; hold limit at drawn to avoid pushing over limit and worsening outlook. | Statement: drawn increased to 6840, suppliers waiting 858; Code risk band: amber; Features: weeks over limit 1, suppliers waiting 858 | feed_need: suppliers waiting 858.0 / weeks over limit 1.0 and rated amber: raised from 6840 toward its need 8605; move_size: asked 8605 is more than 25% from 6840; cut to 8550; funds: desk exposure would be 66074, limit 64488; cut to 6964 |
| B07 Steel and cement wholesale | 9,858 | 9,858 → 10,559 | Green risk with steady utilization and no late payments; security advised; hold limit at drawn. | Statement: drawn 9858 stable; Code risk band: green; Features: utilization 1.0, no weeks over limit | feed_need: suppliers waiting 153.0 / weeks over limit 0.0 and rated green: raised from 9858 toward its need 11013; funds: desk exposure would be 64942, limit 64488; cut to 10559 |
| B08 School supplies | 1,553 | 1,711 → 1,709 | Amber risk with low utilization; trimmed unused limit to drawn plus a week's need; security advised. | Statement: drawn 1503, utilization 0.91; Code risk band: amber; Features: no weeks over limit | keep_fed: asked 1503 is under its need 1709 (drawn 1553 + suppliers waiting, +10%) and it is rated amber; cut only the unused room, to 1709 |
| B10 General wholesale | 8,626 | held 8,626 | Amber risk with steady utilization and suppliers waiting; security advised; hold limit at drawn. | Statement: drawn 8626, suppliers waiting 117; Code risk band: amber; Features: utilization 1.0, no weeks over limit | feed_need: suppliers waiting 117.0 / weeks over limit 0.0 and rated amber: raised from 8626 toward its need 9618; funds: desk exposure would be 65480, limit 64488; cut to 8626 |

### Week 7

Funds 64,488, unallocated -1,369 at the opening. Limits proposed by: models.

- Visit B03 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B07 (Steel and cement wholesale): "Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. Two of the four tills are closed."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 7,430 | held 6,840 | Drawn exceeds limit by 590, but limit already equals drawn; receipts have fallen steadily for 10 weeks but stabilized last 2 weeks; security held and visits confirm yard full and certificates approved | drawn 7430 > limit 6840; credit_falls_in_a_row 10 weeks; visits w5 and w6: yard full, certificates approved | no_raise_on_red: asked 7430 but the statement/visit band is red; held at 6840 |
| B03 Building materials | 10,292 | held 9,176 | Drawn exceeds limit by 1116; receipts down 38% over 5 weeks; security held; visits confirm yard full and business activity; ask for security already done; hold limit at drawn to avoid pushing over lim | drawn 10292 > limit 9176; credit_falls_in_a_row 5 weeks; visit w7: yard full, list of small builders and truck quote | no_raise_on_red: asked 10292 but the statement/visit band is red; held at 9176 |
| B06 Metal works | 5,395 | held 5,891 | Amber risk band, no weeks over limit, security advised but not held; drawn below limit; trim limit to drawn due to job stoppage and falling receipts. | features: code_risk_band amber, weeks_over_limit 0, drawn 5395, limit 5891; notes: security advised, job stoppage noted, outlook 45% | keep_fed: asked 5395 is under its need 5935 (drawn 5395 + suppliers waiting, +10%) and it is rated amber; cut only the unused room, to 5891 |
| B07 Steel and cement wholesale | 10,301 | 9,858 → 10,301 | Amber risk band improving to green, security advised but not held; drawn slightly over limit; hold limit at drawn. | features: code_risk_band amber, weeks_over_limit 1, drawn 10301, limit 9858; notes: security advised, outlook improved to 5% | feed_need: suppliers waiting 959.0 / weeks over limit 1.0 and rated amber: raised from 9858 toward its need 12387; move_size: asked 12387 is more than 25% from 9858; cut to 12322; funds: desk exposure would be 67878, limit 64488; cut to 10301 |
| B08 School supplies | 2,268 | 1,709 → 2,136 | Amber risk band with low utilization; trimmed limit to drawn plus a week's need; security advised early. | features: code_risk_band amber, util 1.33, weeks_over_limit 1, drawn 2268, limit 1709; notes: security advised, trimmed limit, outlook 25% | keep_fed: asked 1555 is under its need 3328 (drawn 2268 + suppliers waiting, +10%) and it is rated amber; cut only the unused room, to 1709; feed_need: suppliers waiting 757.0 / weeks over limit 1.0 and rated amber: raised from 1709 toward its need 3328; move_size: asked 3328 is more than 25% from 1709; cut to 2136 |
| B09 Civil works supplies | 7,988 | held 7,988 | Green risk band, full utilization, security advised but not held; hold limit at drawn. | features: code_risk_band green, util 1.0, weeks_over_limit 0, drawn 7988; notes: security advised, outlook 15% | feed_need: suppliers waiting 475.0 / weeks over limit 0.0 and rated green: raised from 7988 toward its need 9310; funds: desk exposure would be 67179, limit 64488; cut to 7988 |
| B10 General wholesale | 8,626 | held 8,626 | Amber risk band, full utilization, security advised but not held; hold limit at drawn. | features: code_risk_band amber, util 1.0, weeks_over_limit 0, drawn 8626; notes: security advised, outlook 20% | feed_need: suppliers waiting 313.0 / weeks over limit 0.0 and rated amber: raised from 8626 toward its need 9833; funds: desk exposure would be 67064, limit 64488; cut to 8626 |

### Week 8

Funds 64,488, unallocated -5,229 at the opening. Limits proposed by: models.

- Visit B02 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B03 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."

- Security registered: B05 (Edible oil)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 8,103 | 6,840 → 8,103 | Amber risk with security held; drawn above limit but already 3 weeks over; suppliers waiting; no raise due to over funds; hold limit at drawn. | features: util 1.18, weeks_over_limit 3, suppliers_waiting 858; code_risk_band amber; statement: drawn rising from 5154 to 6964, receipts stable around 400-550 | feed_need: suppliers waiting 858.0 / weeks over limit 3.0 and rated amber: raised from 6840 toward its need 9858; move_size: asked 9858 is more than 25% from 6840; cut to 8550; funds: desk exposure would be 70158, limit 64488; cut to 8103 |
| B05 Edible oil | 5,472 | 5,478 → 5,472 | Limit equals drawn, receipts stable or rising, no visits or trouble signs; hold limit at drawn. | limit 5478, drawn 5472, utilization 1.0; receipts stable or slightly rising, credit_falls_in_a_row 2 but no drawn_only_up; no visits or trouble found | – |
| B06 Metal works | 5,511 | held 5,891 | Amber risk metal works; no current request; credit falls in a row; cut limit to drawn; security advised. | features: util 0.94, credit_falls_in_a_row 5; code_risk_band amber; statement: drawn rising from 4734 to 5275, receipts stable around 1170-1313 | keep_fed: asked 5275 is under its need 6063 (drawn 5511 + suppliers waiting, +10%) and it is rated amber; cut only the unused room, to 5891 |
| B07 Steel and cement wholesale | 11,175 | 9,858 → 11,175 | Amber risk steel wholesaler; no security; steady profit; hold limit at drawn; security advised. | features: util 1.13, weeks_over_limit 2; code_risk_band amber; statement: drawn rising from 6627 to 9858, receipts falling from 3236 to 2543 | feed_need: suppliers waiting 959.0 / weeks over limit 2.0 and rated amber: raised from 9858 toward its need 13348; move_size: asked 13348 is more than 25% from 9858; cut to 12322; funds: desk exposure would be 70858, limit 64488; cut to 11175 |
| B08 School supplies | 3,738 | 1,709 → 2,136 | Amber risk school supplies; drawn well above limit; suppliers waiting; trimmed limit previously; security advised; hold limit at drawn. | features: util 2.19, weeks_over_limit 2, suppliers_waiting 757; code_risk_band amber; statement: drawn rising from 1367 to 1553, receipts stable around 1100-1149 | feed_need: suppliers waiting 757.0 / weeks over limit 2.0 and rated amber: raised from 1709 toward its need 4945; move_size: asked 4945 is more than 25% from 1709; cut to 2136 |
| B09 Civil works supplies | 8,232 | 7,988 → 8,232 | Amber risk civil works supplier; no security; drawn slightly above limit; suppliers waiting; hold limit at drawn; security advised. | features: util 1.03, weeks_over_limit 1, suppliers_waiting 858; code_risk_band amber; statement: drawn rising from 4839 to 7988, receipts stable around 660-693 | feed_need: suppliers waiting 858.0 / weeks over limit 1.0 and rated amber: raised from 7988 toward its need 9999; move_size: asked 9999 is more than 25% from 7988; cut to 9985; funds: desk exposure would be 71464, limit 64488; cut to 8232 |
| B10 General wholesale | 8,626 | held 8,626 | Amber risk general wholesaler; no security; steady profit growth; hold limit at drawn; security advised. | features: util 1.0, weeks_over_limit 0, suppliers_waiting 448; code_risk_band amber; statement: drawn rising from 7890 to 8626, receipts stable around 1500-1522 | feed_need: suppliers waiting 448.0 / weeks over limit 0.0 and rated amber: raised from 8626 toward its need 9982; funds: desk exposure would be 71067, limit 64488; cut to 8626 |

### Week 9

Funds 64,488, unallocated -6,696 at the opening. Limits proposed by: models.

- Visit B10 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."
- Visit B05 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 6,840 | held 6,840 | Amber risk with large receivables and suppliers waiting; hold limit at drawn, security held. | Statement: drawn steady at 6840, suppliers_waiting 815; Features: utilization 1.0, weeks_over_limit 0, code_risk_band amber | feed_need: suppliers waiting 815.0 / weeks over limit 0.0 and rated amber: raised from 6840 toward its need 8421; funds: desk exposure would be 70768, limit 64488; cut to 6840 |
| B06 Metal works | 5,628 | held 5,891 | Amber risk with falling receipts and credit falls; cut limit to drawn and advise security. | Statement: drawn rising 4734 to 5628, credit_falls_in_a_row 6; Features: utilization 0.96, code_risk_band amber | keep_fed: asked 5628 is under its need 6191 (drawn 5628 + suppliers waiting, +10%) and it is rated amber; cut only the unused room, to 5891 |
| B07 Steel and cement wholesale | 12,113 | 9,858 → 12,113 | Amber risk improving with steady receipts; hold limit at drawn, security advised. | Statement: drawn rising 6627 to 9858, weeks_over_limit 3; Features: utilization 1.23, code_risk_band amber | feed_need: suppliers waiting 959.0 / weeks over limit 3.0 and rated amber: raised from 9858 toward its need 14380; move_size: asked 14380 is more than 25% from 9858; cut to 12322; funds: desk exposure would be 69396, limit 64488; cut to 12113 |
| B08 School supplies | 5,213 | 1,709 → 2,136 | Amber risk with over limit 3 weeks and falling receipts; trimmed limit to drawn and advise security. | Statement: drawn 5213 but limit 1709, weeks_over_limit 3, credit_falls_in_a_row 5; Features: utilization 3.05, code_risk_band amber | feed_need: suppliers waiting 757.0 / weeks over limit 3.0 and rated amber: raised from 1709 toward its need 6568; move_size: asked 6568 is more than 25% from 1709; cut to 2136 |
| B09 Civil works supplies | 4,132 | 7,988 → 5,991 | Amber risk with improving utilization and security advised; hold limit at drawn. | Statement: drawn rising 4839 to 7988, utilization 0.52; Features: code_risk_band amber | free_funds: raises need 12491 but only -6696 is free: unused room trimmed 7988 -> 4752 (uses 52%); move_size: asked 4752 is more than 25% from 7988; cut to 5991 |
| B10 General wholesale | 8,626 | held 8,626 | Amber risk with steady utilization and suppliers waiting; hold limit at drawn, security advised. | Statement: drawn steady at 8626, suppliers_waiting 605; Features: utilization 1.0, code_risk_band amber | feed_need: suppliers waiting 605.0 / weeks over limit 0.0 and rated amber: raised from 8626 toward its need 10155; funds: desk exposure would be 70716, limit 64488; cut to 8626 |

### Week 10

Funds 64,488, unallocated -5,469 at the opening. Limits proposed by: models.

- Visit B03 (Building materials): "Yard full. The owner shows a list of small builders and a quote for trucks."
- Visit B07 (Steel and cement wholesale): "Yard full. The clerk keeps a list of builders and contractors who buy on three weeks' credit. Two of the four tills are closed."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B07 Steel and cement wholesale | 12,235 | 9,858 → 12,235 | Steel and cement wholesaler with amber risk, over limit 4 weeks, no security held; hold limit at drawn and advise security early. | statement: drawn 12235k exceeding limit 9858k, receipts stable; features: utilization 1.24, weeks_over_limit 4, no security held; notes: amber risk steel wholesaler; hold limit at drawn; security advised | feed_need: suppliers waiting 959.0 / weeks over limit 4.0 and rated amber: raised from 9858 toward its need 14514; move_size: asked 14514 is more than 25% from 9858; cut to 12322; funds: desk exposure would be 68546, limit 64488; cut to 12235 |
| B08 School supplies | 5,310 | 1,709 → 2,136 | School supplies retailer with amber risk, over limit 4 weeks, no security held; trimmed limit to drawn and advise security early. | statement: drawn 5310k exceeding limit 1709k, receipts stable; features: utilization 3.11, weeks_over_limit 4, no security held; notes: amber risk school supplies; trimmed limit to drawn; security advised | feed_need: suppliers waiting 757.0 / weeks over limit 4.0 and rated amber: raised from 1709 toward its need 6674; move_size: asked 6674 is more than 25% from 1709; cut to 2136 |
| B09 Civil works supplies | 878 | 5,991 → 4,493 | Civil works supplier with green risk, low utilization, no security held; hold limit at drawn and advise security early. | statement: drawn 878k well below limit 5991k, receipts stable; features: utilization 0.15, weeks_over_limit 0, no security held; notes: green risk civil works supplier; hold limit at drawn; security advised | free_funds: raises need 11287 but only -5469 is free: unused room trimmed 5991 -> 1010 (uses 15%); move_size: asked 1010 is more than 25% from 5991; cut to 4493 |
| B10 General wholesale | 8,626 | held 8,626 | General wholesaler with amber risk, no security held; hold limit at drawn and advise security early. | statement: drawn 8626k at limit, receipts stable; features: utilization 1.0, weeks_over_limit 0, no security held; notes: amber risk general wholesaler; hold limit at drawn; security advised | feed_need: suppliers waiting 730.0 / weeks over limit 0.0 and rated amber: raised from 8626 toward its need 10292; funds: desk exposure would be 70125, limit 64488; cut to 8626 |

### Week 11

Funds 64,488, unallocated -3,091 at the opening. Limits proposed by: models.

- Visit B02 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B06 (Metal works): "Workshop busy with three jobs. One large job is stopped at the gate."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B09 Civil works supplies | 713 | 4,493 → 3,370 | Amber risk civil works supplier without security, utilization low at 16%, drawn well below limit; advise security early; hold limit at drawn due to over funds. | Drawn 713k below limit 4493k; Features: util 0.16; Code risk band amber | free_funds: raises need 1828 but only -3091 is free: unused room trimmed 4493 -> 820 (uses 16%); move_size: asked 820 is more than 25% from 4493; cut to 3370 |
| B10 General wholesale | 8,626 | held 8,626 | Amber risk general wholesaler without security, utilization 100%, drawn equals limit; advise security early; hold limit at drawn due to over funds. | Drawn 8626 equals limit 8626; Features: util 1.0; Code risk band amber | feed_need: suppliers waiting 877.0 / weeks over limit 0.0 and rated amber: raised from 8626 toward its need 10454; funds: desk exposure would be 68284, limit 64488; cut to 8626 |

### Week 12

Funds 64,488, unallocated -2,000 at the opening. Limits proposed by: models.

- Visit B02 (Civil works supplies): "Yard full. The owner shows approved certificates."
- Visit B09 (Civil works supplies): "Yard full. The owner shows approved certificates."

- Security registered: B09 (Civil works supplies)

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B09 Civil works supplies | 536 | 3,370 → 2,528 | Limit cut to drawn as utilization is 16%, limit pinned 4 weeks; no security held, security advised to reduce risk. | Yard full with approved certificates.; Limit 3370, drawn 536, weeks_pinned 4, util 0.16; No security held. | move_size: asked 536 is more than 25% from 3370; cut to 2528 |
| B10 General wholesale | 8,658 | 8,626 → 7,500 | Limit cut 20% below drawn due to 2 weeks of falling receipts, drawn only up, 1 week over limit, and suppliers waiting; no security held, security advised. | Drawn 8658 exceeds limit 8626; weeks_over_limit 1.; Credit falls in a row 2; drawn only up true.; Suppliers waiting 1035. | – |

### Week 13

Funds 64,488, unallocated -1,369 at the opening. Limits proposed by: models.

- Visit B10 (General wholesale): "Shop open and tidy. Fewer cartons than the stock list."
- Visit B05 (Edible oil): "Presses at full capacity. New import contracts are on the desk, for arrival from next month."

| Borrower | Drawn | Limit | Reason | Evidence | What the code checks changed |
|---|---|---|---|---|---|
| B02 Civil works supplies | 6,763 | 6,840 → 6,763 | Limit cut to drawn as receipts are stable with no ongoing failure signs; security already held. | Receipts stable last week, drawn 6763 close to limit 6840; Past visits w11 and w12 found yard full with approved certificates; Shares owners with B09 which is monitored | – |
| B06 Metal works | 5,724 | 5,891 → 5,724 | Limit cut to drawn; security advised but not held; receipts falling 3 weeks in a row; no harsh step due to budget. | Credit falls in a row: 3 weeks; Drawn rising but limit held close at 5891, cut to drawn 5724; Past visits found one large job stopped at gate | – |
| B09 Civil works supplies | 518 | 2,528 → 1,896 | Limit cut to drawn; security held; receipts falling but utilization low; monitor closely. | Drawn 518 well below limit 2528; Credit falls in a row: 1 week; Past visits found yard full with certificates | move_size: asked 518 is more than 25% from 2528; cut to 1896 |
