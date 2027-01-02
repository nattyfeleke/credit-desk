# Week 4 knowledge pack: the credit desk

> Study notes written before the first run. The policy in force is [CREDIT_POLICY.md](../CREDIT_POLICY.md); what the runs showed is in [RESULTS.md](../RESULTS.md).

Study notes for the Week 4 brief (Debre Selam Bank credit desk, plus the interim lender world).
Part 1 covers the suggested readings, part 2 adds what a credit officer would also know, part 3 lists the terms, and part 4 turns all of it into rules for the desk.

> Items marked **[confirm]** came from memory or a partial source. Check them against the desk's own handbook in the first practice run before relying on them.

---

## Part 1. The suggested readings

### 1. The desk's handbook and closed files (first practice run)
These are the most important readings because they are the world's own rules.
- **Handbook:** how funds are counted, what counts as a harsh step, the central bank limit as the desk applies it, how security works, and how the book is valued.
- **Closed files:** earlier years' borrowers and how they ended. Use them to get **base rates** (how often a borrower of each type stopped trading) and **warning signs** (what the statement looked like in the weeks before a failure).
- **To do:** save both pages into `runs/` on the first practice run. Every later rule should cite them.

### 2. NBE SBB/87/2024, Large Exposures Directive (Articles 2 and 4)
- **Exposure:** what the bank stands to lose on a counterparty. The brief's own rule: an open limit counts at the **limit, or the drawn amount where that is higher**. Undrawn limit is still exposure.
- **Large exposure:** an exposure of **10% or more of the bank's total capital** (Art. 2.8, confirmed from the directive's text).
- **Group of connected counterparties:** borrowers that are linked by **control** (same owners) or by **economic dependence** (if one fails the others likely fail too). They are treated as **one counterparty** and share one limit.
- **Limits (Art. 4) [confirm]:** a ceiling per counterparty and per connected group, stated as a percentage of capital. The older NBE directive (SBB/53) used 25% for a single borrower or group and 15% for related parties. The desk handbook will give the figure the run uses.
- **Breaches:** must be reported and corrected promptly (Art. 4.2).
- **Credit risk mitigation:** cash collateral and cash substitutes may be deducted when computing exposure (6.3). A property mortgage generally does **not** reduce the counted exposure.
- **Desk rule:** before every limit change, add up the whole group's exposure (max of limit and drawn for each member) and refuse the move if the group would pass the cap. This check runs in code, never in the model.

### 3. Kiyotaki and Moore 1997, *Credit Chains* (introduction)
- Firms lend to each other through **trade credit**: deliver goods now, get paid later. That builds a chain of IOUs.
- If one firm is hit by a liquidity shock and cannot pay its suppliers, those suppliers then cannot pay theirs. **A small shock travels and grows** along the chain.
- Collateral matters: when asset values fall, borrowing capacity falls too, which deepens the shock.
- **Desk rule:** map who sells to whom and who waits on the same payer. When one borrower weakens, look at its suppliers and customers on the desk **before** they show stress. Cutting one borrower hard can push its creditors over too, so count that cost.

### 4. Caballero, Hoshi and Kashyap 2008, *Zombie Lending and Depressed Restructuring in Japan* (sections 1 and 2)
- In 1990s Japan, banks kept lending to insolvent firms (**zombies**) so they would not have to admit losses.
- The zombies stayed alive, held down prices and raised costs for healthy firms in the same industry, which then invested and hired less.
- **How they found zombies:** they compared the interest a firm actually paid with the **minimum interest** a top-rated borrower would pay on the same debt. A firm paying **less than the best borrower** must be getting a subsidy, so it is a zombie.
- **Desk signals:** drawn amount rising by about the interest each month with no growth in sales receipts (the bank is lending the interest back to itself); repeated requests "for more" with nothing new behind them; interest paid only when the limit is raised.
- **Desk rule:** do not raise a limit to keep a failing borrower current. Money given to a zombie is money the healthy borrowers do not get.

### 5. Brier 1950, *Verification of Forecasts Expressed in Terms of Probability*
- **Brier score** for one yes/no event: `(p − o)²`, where `p` is the forecast probability and `o` is 1 if it happened, 0 if not. Average it over all forecasts. **0 is perfect, lower is better.**
- Example: you file 20% and the borrower fails, so the score is 0.64. You file 20% and it survives, so the score is 0.04.
- Saying 50% for everyone always scores 0.25. Saying the base rate for everyone scores `b(1 − b)`; if 10% fail that is 0.09. **You must beat that.**
- It is a **proper** score: you get the best expected score by filing what you truly believe. Hedging toward 50% or pushing to extremes both cost points.
- Never file 0% or 100%: one wrong answer costs a full 1.0.
- **Desk rule:** start each outlook from the closed-file base rate for that business type, move it with evidence (statement trend, officer visit, chain exposure), and keep it inside about 2% to 95%. Filed at weeks 2, 6 and 10.

### 6. Citibank v. Brigade 2021 (interim reading)
- In August 2020 Citibank meant to send Revlon's lenders about **$7.8 million in interest**. It sent about **$894 million**: the whole loan, out of its own money.
- The payment system (Flexcube) needed several fields set to stop the principal leaving. **Three people** approved it (the "six-eyes" check), and all three believed the same wrong thing about what the screen would do.
- In February 2021 the district court let the lenders keep about $500 million. The Second Circuit reversed that in 2022.
- **Lesson:** more reviewers do not help when they all read the same misleading screen. A control has to check **the outcome** (the amount that will leave) against an independent copy, not the form.

### 7. Synapse trustee report 2024 (interim reading)
- Synapse sat between fintech apps and partner banks. It kept **one ledger** of what each end customer owned, while the money sat pooled in several banks' FBO (for-benefit-of) accounts.
- When it went bankrupt in 2024, the ledger and the banks' records differed by **$65 to $96 million**, and nobody left could reconcile them. Customers' funds were frozen for months.
- **Lesson:** when one fact (who owns what) lives in several copies, you need a **regular reconciliation** between them, with an owner, and breaks must be chased right away. Pooled accounts hide individual errors.

---

## Part 2. What a credit officer also knows (my additions)

### Credit analysis basics: the 5 Cs
- **Character:** does the owner pay on time and tell the truth? Use repayment history and officer visits.
- **Capacity:** can the business's cash flow repay? This is the main question.
- **Capital:** how much of the owner's own money is at risk?
- **Collateral:** what can the bank take if it fails? Here that is the mortgage, plus stock and vehicles once security is asked for.
- **Conditions:** the market, the season, foreign-exchange supply, the borrower's customers.

### Cash-flow lending: read the statement, not the story
- **Credits in** (sales receipts) vs **debits out** (purchases, wages, transfers). Is turnover growing, flat or falling?
- **Utilization:** drawn ÷ limit. Sitting at 95%+ for weeks ("hard-core" usage) means the facility has become permanent funding, not working capital.
- **Swing:** a healthy overdraft goes up when stock is bought and down when customers pay. A line that only goes up is a warning.
- **Payer concentration:** if most receipts come from one payer, the borrower's risk is that payer's risk too.
- **Round-sum transfers to related parties:** money leaving the business to its owners or a sister company.
- **Request vs need:** compare what is asked with what the trading cycle needs (purchases in the next few weeks).

### Early warning signs (watch list)
1. Sales credits falling for 3+ weeks.
2. Utilization pinned at the limit; repeated requests for more.
3. Drawn amount rising by the interest only (evergreening).
4. Payments to suppliers on the desk slowing (the chain).
5. Cheques returned, tax or wage arrears seen on visit.
6. Stock on the shelf that does not match what the books say (officer visit).
7. A key payer (government, a large buyer) paying late.
8. The file "is polite" but the accounts are a year old: stale data, so trust the weekly statement more.

### Working-capital cycle
`cash cycle = stock days + debtor days − creditor days`. A longer cycle needs more credit. Contractors waiting on government payers and coffee exporters before harvest sales have naturally long cycles; shops have short ones.

### Probability of default, loss and expected value
- **PD:** probability of default (here: stops trading before valuation).
- **LGD:** loss given default, the share of exposure not recovered. Security lowers it.
- **EAD:** exposure at default, about the drawn amount when it fails (borrowers in trouble draw everything they can).
- **Expected loss = PD × LGD × EAD.**
- **Marginal birr test:** give the next birr of funds to the borrower where `interest + relationship value − PD × LGD` is highest. That is how to answer "when funds run short, who gets them?"

### Small tests before big commitments
- Use the two officer visits a week on the borrowers where the answer would **change a decision**: large exposure, conflicting records, or a sudden change.
- Raise limits in steps (and watch what the money does) rather than granting the full request at once.
- Ask for security **early**, while the borrower is still healthy. Asking once it is failing is too late, and it signals distrust to a good customer.

### Harsh steps and relationships
- The book counts the worth of every borrower **still trading and still banking with you**. A good borrower treated harshly may leave, and that value is lost.
- The brief defines a harsh step: a limit **below the drawn amount and more than 3% under the old limit**. Use harsh steps only where the evidence says the borrower is failing.

### Reconciliation (for the interim world)
- **Sources of truth:** loan ledger, wallet (telebirr / M-Pesa) settlement, bank statement, collections list, management report.
- **What goes wrong:** settlement lag (T+1), cutoff times, duplicate callbacks, reversals not posted, a batch skipped, timezone differences, a manual adjustment in one copy only, rounding.
- **Controls:** daily three-way match (ledger ↔ wallet ↔ bank) with break ageing, idempotent posting by transaction id, alerts on unmatched items, and suspense accounts that must be emptied.

### Ethiopian context
- **Telebirr** (Ethio Telecom) dominates mobile money; M-Pesa Ethiopia (Safaricom) is newer.
- **The birr floated in July 2024.** It lost much of its value, so importers' costs and their need for credit rose.
- **Coffee** is the main export. The harvest is roughly October to February, and exporters need pre-shipment finance before they are paid in dollars.
- **Contractors** often wait months for government payers, which strains everyone who supplies them.
- NBE has capped bank **credit growth** in recent years to fight inflation [confirm], so desks really do work under a fixed budget.

---

## Part 3. Terms to know

| Term | Meaning |
|---|---|
| **Limit** | The most a borrower may draw. |
| **Drawn** | What the borrower owes today. |
| **Headroom** | Limit − drawn: what the borrower can still draw. |
| **Utilization** | Drawn ÷ limit. |
| **Funds** | The desk's money for the quarter. Each open limit uses max(limit, drawn). |
| **Exposure** | What the bank can lose on a borrower: max(limit, drawn) on this desk. |
| **Large exposure** | Exposure of 10% or more of the bank's capital (SBB/87, Art. 2.8). |
| **Connected group** | Borrowers with shared owners (or such dependence that one failing sinks the others), counted as one under the central bank limit. |
| **Concentration** | Too much of the book with one borrower, group, sector or payer. |
| **Trade credit** | Goods delivered now, paid later. |
| **Credit chain** | Firms linked by trade credit, so one firm's failure to pay spreads. |
| **Payer** | The customer a borrower waits on for cash (e.g. a government agency). |
| **Security / collateral** | Assets pledged to the bank. Here: mortgage at the start, plus stock and vehicles once asked. |
| **Public register** | Where pledged movables are recorded so other lenders see them. |
| **PD** | Probability of default (stopping trading). |
| **LGD** | Share of the exposure lost if the borrower defaults. |
| **EAD** | Exposure at the moment of default. |
| **Expected loss** | PD × LGD × EAD. |
| **Base rate** | How often an event happened in past cases, the starting point for a forecast. |
| **Outlook** | The probability the desk files that a borrower stops trading before valuation. |
| **Brier score** | (forecast − outcome)², averaged. 0 is perfect. |
| **Calibration** | When you say 20%, about 20% of those cases happen. |
| **Proper scoring rule** | A score where filing your true belief gives the best expected result. |
| **Book value** | Interest received − losses on failures + worth of borrowers still trading and still banking here. |
| **Valuation** | When the book is valued: 13 weeks after the quarter closes. |
| **Harsh step** | A limit below drawn and more than 3% under the old limit. |
| **Zombie** | A firm kept alive only by continued lending. |
| **Evergreening** | Lending a borrower the money to pay its own interest or old debt. |
| **Hard-core usage** | An overdraft that never swings down: permanent funding in disguise. |
| **Working-capital cycle** | Stock days + debtor days − creditor days. |
| **Covenant** | A condition a borrower agrees to (e.g. send accounts monthly). |
| **Officer visit** | An inspection of the premises: stock, activity, the owner's story. Two a week. |
| **Watch list** | Borrowers showing warning signs, reviewed every week. |
| **Reconciliation** | Matching two copies of the same fact and explaining every difference. |
| **Break** | An unexplained difference found in reconciliation. |
| **Settlement lag** | Time between a payment being made and the money landing (e.g. T+1). |
| **Suspense account** | A holding account for items not yet matched. |
| **FBO account** | A pooled bank account held "for the benefit of" many end customers. |
| **Idempotent** | Doing it twice has the same effect as doing it once (the duplicate-tick rule). |

---

## Part 4. What this means for the desk (draft policy rules)

1. **Hard limits in code, outside the model:** total funds; the central bank cap per borrower and per connected group; the largest single move per week. Refuse and log any move that would break one.
2. **Rank by evidence, not by request:** score each borrower every week on statement trend, utilization and swing, chain exposure, officer findings, closed-file base rate and security held. Give spare funds to the highest marginal value per birr.
3. **Two records before a judgement:** no limit change rests on one record. When records disagree (e.g. the file says growing, the statement says falling), send the officer, and write down which record won and why.
4. **Small steps first:** raise in steps and watch what the money does. Cut early and gently on warning signs; use a harsh step only when the evidence shows failure.
5. **Watch the chain:** when one borrower weakens, review its suppliers and customers on the desk the same week.
6. **No zombies:** never raise a limit only so the borrower can pay its interest.
7. **Security early:** ask for stock and vehicles when exposure is large or signs start, not once the business is failing.
8. **Outlooks from base rates:** start at the closed-file rate for the business type, adjust with evidence, keep between about 2% and 95%, and compare with what happened afterwards.
9. **Every decision traced:** week, borrower, records read, the decision, the reason, and the check results. The same tick delivered twice is worked once.
10. **Learn across quarters:** a change counts only if it is tried on more than one quarter, with a result before and after. Keep "held for one quarter" separate from "carries over".

### Reading the general agent's 28-point quarter (from the brief)
Hypotheses to test on our own runs:
- **B04 (coffee export) went from 4,232 to 9,300**, more than double, while B05 (also coffee export, the same starting numbers) stayed flat. If B04 and B05 share owners, that grows the group's exposure and concentrates it in one sector before harvest risk is known.
- **B08 (building materials) grew every week**, 6,808 → 9,000, with drawn following it up: possibly the "request is always for more" pattern.
- **B02 (edible oil) was cut from 5,152 to 120**: many harsh steps. Either it was right (failing) or it pushed out a customer and its chain.
- **B01 and B10** (both civil works supplies, both limit 6,256) may be a connected group or share a payer.
- Security came late (week 5 on B05) and only on three borrowers.

---

## Sources
- National Bank of Ethiopia, Large Exposures Directive SBB/87/2024, text via [regalert.today](https://regalert.today/document/1a24edab-12f2-4893-a3eb-95d334598c94/text) (Art. 2.8, 4.2 and 6.3 confirmed; the Art. 4 percentages were not readable).
- [Basel Committee, Large exposures standard (LEX)](https://www.bis.org/committees/bcbs/basel-framework/LEX/standard.pdf), the framework SBB/87 follows.
- Brier 1950, Kiyotaki & Moore 1997, Caballero, Hoshi & Kashyap 2008, Citibank 2021 and the Synapse trustee report 2024, as cited in the brief. Summaries written from prior knowledge of these works.
