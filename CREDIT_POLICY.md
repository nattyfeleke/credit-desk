# Credit policy

What the desk does each week, in the order it does it. Every rule below is enforced in code (`desk/agent.py`, `desk/checks.py`, `desk/policy.py`); the models propose inside these rules and never outside them.

## 1. Read before deciding
- Every borrower's statement is read every week (at most 8 weeks a call), plus last year's weeks −52..−21 once, for the season.
- From the statement, in code: usage, weeks over the limit, suppliers waiting, drawn growth, receipts trend, last year's rise over the coming weeks and its peak before the valuation, purchase lot (coffee, crude and oil are bought in whole lots).
- The borrower's file is kept word for word; past visit notes are carried forward.

## 2. Visits
One borrower a week. Never-visited borrowers come first, largest exposure first; then the one seen longest ago. A borrower already showing a warning sign is not visited again, and no borrower is visited two weeks running.

## 3. Risk band
- **Red on a warning sign seen at a visit or in the file:** buyers on credit, tills closed, fewer cartons than the stock list, cash withdrawn at head office, matching sums, certificate not countersigned, projects moved, paid nothing.
- **Red on the records only:** the statement looks bad but nothing has been seen.
- **Protected:** a buyer's advance in the bank, or approved certificates with no warning sign. Never rated above amber.

## 4. Limits
| Case | Move |
|---|---|
| Red, warning seen | No new money: limit down to drawn (not a harsh step), ask for security once |
| Red, records only | Held: no raise, no cut below its need, no security (a borrower with a choice of bank leaves) |
| Short: suppliers waiting, over the limit, growing with receipts, season coming, lot due | Raised to its need = (drawn + waiting + the larger of 3 weeks' growth and last year's rise + lot) × 1.10 |
| New-buyer request | A tenth of the extra first; then a quarter more a week while the account shows the new spending |
| Everyone | Never cut below last year's peak before the valuation: room cut now is not there when the season comes |

## 5. Desk funds
The desk's `unallocated` is the truth. Nothing is raised when it is zero. When raises need more than is free, unused room moves from records-only red borrowers and borrowers using under 85% of their limit, down to their need (never below drawn). Raises go first to borrowers over their limit, then to those with suppliers waiting.

## 6. Hard limits (code, whatever the model says)
Single borrower limit; a move of at most 25% unless the borrower is short; at most two harsh steps in four weeks (each further one trims funds 1.5%); a cut below drawn needs the reviewer's signature.

## 7. Outlooks (weeks 2, 6, 10)
Stopped → 99. Warning seen → at least 90. Two or more weeks over → 60 + 8 per week. Protected → at most 10. New-buyer request → at least 60. Over or waiting → 25–60. Otherwise at most 15.
