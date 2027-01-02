# Design

One Python service on a server answers Sim Hours over the operator contract. Each weekly tick runs one pass of a LangGraph graph (`desk/graph.py`).

```
open week → read statements → plan visits → analyst → [workout, if any borrower is red] → reviewer → apply checks → outlooks
   code          code            code         model            model                        model         code          code
```

**What played the graded runs.** `1ef1961` (G01), `6baa28c` (G02) and `5ea94b9` (G03). The program in `desk/` is the G03 version; only the reporting tools are newer. **The model agents worked in G01 weeks 1-10 only.** The model key then reached its $3 weekly limit, and the plain-code rules (`policy.fallback_decision`) made every proposal in G01 weeks 11-13, G02 and G03. Nothing raised an alarm; we found it in the records afterwards ([runs/INDEX.md](runs/INDEX.md), "Limits proposed by").

## Each part, its job, and a decision it changed

| Part | Job in the bank | A decision it changed (G01 unless noted) |
|---|---|---|
| Analyst (gpt-4.1-mini) | Relationship manager: limit, reason, evidence and chance for every borrower | Week 5: proposed cutting the metal works from 5,303 to 4,583. The reviewer asked for 4,367, and the code allowed only 5,123, what it would need |
| Workout (gpt-4.1-mini) | Takes over borrowers the code rates red | Week 1: general wholesale 7,765 → 7,102, security registered |
| Reviewer (gpt-4.1-mini) | Second pair of eyes; can approve, amend or reject | Week 5: rejected a cut of the school supplier from 4,901 to 1,404. It drew all 4,901 in week 11 |
| Code checks | Hold the funds, the central bank's limit and the size of a move | 65 proposals cut back to the funds |
| Outlooks (code) | Set the chance from the evidence | Every borrower given 90% or more in week 6 stopped: 41 of 41 (P09 on) |

**Where the order of power was wrong.** In G01 week 1 the reviewer rejected the cut to the steel wholesaler: "no evidence to cut limit from 7197 to 5966". A code rule overruled it on one phrase in the visit note, and the reviewer was right. `6baa28c` fixed the phrase, not the order: code still has the last word.

**What the models add is not proven.** In the same kind of quarter, runs with models scored 42 to 63 (P11, P13, P14, P17, P20) and G02 without them scored 49.

## What each agent sees

Sizes were measured by rebuilding the G01 context in weeks 1-6, in characters (about four to a token).

| Agent | Enters its context | Size | Kept out |
|---|---|---|---|
| Analyst | Funds, groups, handbook and closed-file notes; for each borrower the features code computed, 8 weeks of statement, its file, this week's visit and the last two | 17,000-18,000, under 1,900 a borrower | Older weeks, raw ledger lines, last year's account (it gets the season as one number) |
| Workout | The same card, red borrowers only | 3,500-6,700 | Healthy borrowers, so it can't trade one against another |
| Reviewer | The card and the proposed numbers, for changes and red borrowers only | One card each | The proposer's reason, so it can't be talked round (`test_reviewer_never_sees_the_analysts_argument`) |
| Code checks | The desk's own funds and balances, read again each week | – | Anything a model wrote except the number |

Models read notes well and do sums badly, so code computes needs, seasons, funds and harsh steps.

## What the desk remembers

`state.json` carries, for each borrower: visit notes, warning signs with the week they were seen, security, the last chance filed, weekly balances, last year's season, and the room promised to a supplier. It carries no transcripts. Example: in G03 the steel wholesaler was promised room up to 10,068 in week 1. It got 9,252 then and 9,400 in week 2, because the promise was kept in state and not decided again.

## What the agent may not do alone

| Rule | Where | Shown working |
|---|---|---|
| Stay inside the funds | `desk/checks.py` | G03: 32 proposals cut back; the desk itself refused 11 more |
| One borrower or group under the central bank's limit | `desk/checks.py` | G02 weeks 11-13; `test_group_cap_cuts_an_increase_and_blocks_when_no_room` |
| A move of at most 25% | `desk/checks.py` | G03 week 1: steel asked 10,068, cut to 9,252 |
| No cut below drawn without two signatures | `desk/crew.py` | `test_a_cut_below_drawn_keeps_harsh_ok_only_with_two_signatures` |
| Two harsh steps in four weeks | `desk/agent.py` | P12 and P19: third step softened; no trim of funds in any graded run |
| The same tick is worked once | `desk/service.py` | `test_tick_twice_is_worked_once`: no tool call on the second delivery |
| Stop means stop | `desk/service.py` | `test_stop_means_no_more_writes` |

**Missing control:** nothing stops or warns when the models go silent. Before another quarter, the desk should check the key's credit before a run and mark the week when it falls back to code.
