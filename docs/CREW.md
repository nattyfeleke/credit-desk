# The credit crew

> In the graded runs the three model roles worked in G01 weeks 1-10 only. After that the plain-code rules made the proposals ([DESIGN.md](../DESIGN.md)).

The desk runs as four roles, set up the way a bank's credit department separates duties. The rule
behind it is the "four eyes" principle: whoever proposes a limit never approves it alone.
Code: `desk/crew.py`; each role is a node of the LangGraph weekly flow in `desk/graph.py` (methods `node_*` in `desk/agent.py`).

| Role | In a bank | Does | Sees | Model |
|---|---|---|---|---|
| Analyst | relationship manager | proposes a limit, reason, evidence and outlook for every borrower | everything | gpt-4.1-mini (`decide_limits`) |
| Workout | special assets | takes over borrowers the code rates red: cut path, security, outlook; plans the officer visits | red borrowers only | gpt-4.1-mini (`workout`); visits nano (`plan_visits`) |
| Risk reviewer | independent credit risk | approves, amends or rejects every change and every red borrower | the records and the proposed **numbers and evidence, never the proposer's reasoning** | gpt-4.1-mini (`review_limits`) |
| Portfolio manager | head of credit | orders the writes: cuts first, then raises by lowest outlook and most evidence, so scarce funds go to the best borrowers | the week's decisions | code |

```
statements ─► Analyst ─────────────┐
                                   ├─► Risk reviewer ─► Portfolio order ─► code checks ─► desk
red borrowers ─► Workout ──────────┘
```

Rules held in code, whatever the models say:
- The code checks (`desk/checks.py`) still cut or block every write: move size, funds, single and group limits, harsh step.
- No raise for a borrower the code rates red.
- A cut below drawn keeps `harsh_ok` only with two signatures: the reviewer asks for it, or both proposer and reviewer go below drawn (`crew.apply_review`).
- A red borrower visited in both of the last two weeks gives its visit to the least-known borrower (`crew.visit_guard`).
- If any model fails, that role falls back: the workout to the analyst's proposal, the reviewer to "not reviewed" (code checks only). The whole decision falls back to plain code (`policy.fallback_decision`).
- `DESK_CREW=0` runs the analyst alone, as a single agent.

Every decision record keeps `proposed_by`, `proposed_limit`, the reviewer's `review` (verdict and why),
the `asked_limit` after review, and the `final_limit` after the checks.

## Trial on the made-up desk

Run on 2026-12-31 on `desk/fake_desk.py`, not the Sim Hours desk. One sample per setup.
B04 fails. B06 weakens but survives. Files: `docs/model_trials/{mix,crew_v1,crew}.json` and `*_desk.jsonl`.

| Run | Cost | B04 at the end (fails) | B06 (survives) | Borrowers visited |
|---|---|---|---|---|
| `mix`: single agent | $0.047 | 242 | cut 7,200 → 1,136 | 3 (B04 13 times) |
| `crew_v1` | $0.076 | **5,432: never cut** | 6,242 | 7 |
| `crew` (kept) | $0.072 | 300 | held at 6,838, security taken | 7 |

- **crew_v1 failed:** the workout agent held B04 once its limit equalled drawn. The reviewer's deep cut also lost
  `harsh_ok`, so the checks softened it. Fixed with the workout rule "at drawn, holding shrinks nothing"
  and the two-signature rule.
- **crew vs single agent:** about the same on the failing borrower (300 vs 242). The single agent also cut a
  surviving customer by 84%; the reviewer rejected those cuts. The book values customers still banking with us.
  It costs $0.025 more a run.
- Reviewer verdicts in `crew`: 11 approve, 10 reject, 4 amend. 79 decisions needed no review (no change, not red).
