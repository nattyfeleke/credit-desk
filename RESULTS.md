# Results

Amounts are thousand birr. Every figure comes from a run folder in `runs/`, [runs/INDEX.md](runs/INDEX.md) or [docs/replay.md](docs/replay.md). "Estimated loss" is our own sum (`desk/report.py`: balance owed, less 30% recovered, or 40% with security registered in time). It is not the grader's figure.

## The short version

- **Graded runs: 0, 49, 0. The mean of the best two is 24.5.**
- The desk scored above 0 in one kind of quarter only: steel failing, and both contractors' certificates approved. It did so in 6 of 10 such quarters, and in none of the other 14.
- So our good scores came partly from the quarter we drew. In the other kinds, a healthy business needs more room or a contractor is failing, and the desk handled neither well enough.
- No model answered in G02, G03 or the last three weeks of G01, because the model key had reached its weekly limit. The code rules decided.

## The general agent's quarter beside ours

The brief's 28-point quarter beside G02 (49). Each figure is the limit at the end of the week, divided by the opening limit. They are different books, and the brief doesn't say who stopped, so this compares choices, not outcomes.

| Business | General agent, week 1 → 6 | Ours (G02), week 1 → 6 | The decision that separates them |
|---|---|---|---|
| Building materials | 1.07 → **1.30** | 1.00 → 1.00 | It kept lending more. Our raises were refused, and this borrower has stopped in all 24 of our runs |
| Edible oil | 0.89 → **0.02** | 1.07 → 1.07 | It cut a borrower owing 4,508 to a limit of 120. We kept ours, and it was still trading at the valuation, as in all 24 runs |
| Contractors | 0.72 → **0.68** with security; 0.85 → 1.02 | 1.00 → 1.00; 1.14 → 1.14 | It cut one below what it owed. We carried both, and both were paid by week 9. When we cut and secured one (P07), it stopped in week 7 |
| Steel | 1.00 → 1.06 | 0.83 → 0.83, security | It trusted the yard. We froze ours because two tills were closed, and it stopped in week 8 |

**What the general agent did as well or better**
- **It secured general wholesale in week 1 at what was drawn.** We did the same. It is the right move: that borrower stopped in all 24 runs.
- **It freed idle money at once.** It cut the school supplier from 5,520 to 1,450 in week 1. We left about 3,700 idle until the season. Its way risks the season: our school supplier later needed 4,949.
- **It backed one coffee house over its twin** (2.17 against 0.69 in week 6). We never gave the house with the buyer's advance more than 1.25, and in G02 neither house could fit a purchase.
- **It scored better on average.** Its six quarters were 66, 0, 0, 46, 28 and 93, a mean of 39. Our three graded runs average 16. It reached 93; our best is 63 (P13).

## The two decisions that cost the most

**1. G03: no margin for a contractor whose payer was late. Estimated loss 6,786, plus a business valued at 2,922.**
- The visit in week 2 showed approved certificates. The desk kept the limit at 6,623 and judged the risk at 10%.
- In the 23 runs before, the bureau's payment showed by week 9. Here it showed in week 11. The contractor went over its limit in week 6, each raise was refused because the desk was over its funds, and it stopped in week 9. Its twin went over one week later, was paid, and survived.
- About 580 more by week 3 would have put it on its twin's path. Each coffee house had more than 600 unused all quarter.
- It was also steel's largest buyer, at 633 a week. Steel stopped in week 14 (estimated loss 7,666), though we had raised it to 1.27 times its opening limit. We think the first stop helped cause the second. One run can't prove it.

**2. G01: freezing a healthy steel wholesaler. Estimated loss 3,526, plus a business valued at 3,977.**
- The officer saw a busy yard selling on three weeks' credit. Our code read "weeks' credit" as a warning and cut the limit from 7,197 to 5,966. The reviewer had rejected that cut, and the code overruled it.
- Counter sales fell from 834 to 635 that week, and the business stopped in week 9.
- All seven practice runs with a busy yard from P09 on made the same cut, and steel stopped in week 9 in each. Not cutting wasn't enough either: in P06 and P07 steel kept about its opening limit and stopped in week 8. It needed more room, early.

## What we changed, and the runs before and after

| Change | Before | After | Verdict |
|---|---|---|---|
| Replies get their own connection, so they arrive on time | P10: 0 | P11: 49 | Kept. A fault in the program, not in the credit judgement |
| A raise needs a need, not just steady receipts | P12: 0, four raises in week 2 | P14: 56 | Kept in P14-P22, left out of the graded version. P12 was a different kind of quarter, so this isn't proven |
| Cut idle room to today's need | P17: 42 | P18: 0. A seasonal borrower was cut in week 2 and ran over its limit | Undone |
| Leave a limit alone when 75% of it is used (was 85%) | P23: metal works cut, stopped in week 16 | G01, G02, G03: still trading in all three | Kept. It had stopped in 9 of 21 practice runs |
| Selling on credit is not a warning; a busy yard gets room early | G01: steel stopped in week 9 | G02: tills closed, so not tested. G03: steel lasted until week 14 | Half worked. In the replay it changes the limit in all 11 busy quarters and none of the 11 with closed tills |
| Building materials: no new money, security in week 1 | G02: no security, 10,005 owed when it stopped | G03: security, 9,309 owed | Smaller estimated loss (5,585 against 7,004). One live run, and the replay shows the same move in all 22 books |

The replay runs each version's rules over 22 recorded books. It shows what a version would do, not who would survive. Replayed on the run each version played, it matches 11 of 12 limits we compared.

## What carries over, and what held only for a while

**Likely to hold next quarter**
- A lost main customer, or fewer goods than the stock list, ends in a stop: 24 of 24 runs each.
- Raises must be made in weeks 1-3. Later the desk is over its funds.
- A season comes back on last year's dates, so idle room can be promised room.
- Our chances were well set where a warning was seen: all 41 borrowers given 90% or more in week 6 stopped.

**Held for the quarters we saw, then broke**
- "An approved contractor is paid by week 9" held in 23 runs and failed in the 24th.
- "The steel wholesaler is failing" was true only with closed tills.
- "Early weeks right, late weeks wrong", our first reading of the scores, was wrong. The score follows who has stopped by week 27.

**Where our chances were wrong.** In G03 we gave the contractor and steel 8-10% in week 6, and both stopped. In week 10 we gave the surviving contractor 92%. The Brier score was 0.175 in week 6, against 0.016 in G02.

## What we would do next

None of this is built or tested.
1. Give each approved contractor room for two extra weeks by week 3, paid for from idle coffee limits.
2. Compare the steel yard's counter sales with last year's before reading anything into its credit sales.
3. Check the model key's credit before a run, and mark any week decided without a model.
