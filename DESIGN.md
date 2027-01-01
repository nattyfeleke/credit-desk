# Design

## Shape
One Python service (`desk/service.py`) on a VPS answers Sim Hours over the relay (`endpoint_inbox_next` → `endpoint_reply`). Each weekly tick runs one pass of a LangGraph `StateGraph` (`desk/graph.py`) that reads the desk through the `credit_*` MCP tools, decides, checks in code and writes. State (book, visits, season, outlooks, stage of requests) is saved per run in `var/runs/<run>/state.json`, so a restart picks up where it stopped.

```
START → open_week → read_statements → plan_visits → analyst ─┬─► workout ─┐
                                                              └───────────┴─► reviewer → apply_checks → outlooks → END
```

| Node | Kind | Job | Context it gets |
|---|---|---|---|
| open_week | code | read the desk, funds, `unallocated`, book | desk tools |
| read_statements | code | statement features per borrower; last year's season (cached) | statements, files |
| plan_visits | code | one visit: unseen first, then longest ago; store warning signs | visit notes, exposure |
| analyst | gpt-4.1-mini | proposes limit, reason, evidence, outlook for every borrower | features, raw files, visits, closed-file lessons, funds |
| workout | gpt-4.1-mini | red borrowers only: cut path and security | red borrowers' features and files |
| reviewer | gpt-4.1-mini | approves / amends / rejects each change | numbers and evidence only, never the analyst's reasoning |
| apply_checks | code | keep-fed rules, staged requests, funds, move size, single limit, harsh steps; writes limits and checks each result | the desk's answers |
| outlooks | code + model | weeks 2, 6, 10: calibrated chances | bands, visits, weeks over |

Why this split: the model is good at reading files and notes, and bad at arithmetic and at remembering constraints. Everything that can be computed (needs, seasons, funds, harshness) is code; the model gets those numbers, not the raw ledger.

## Reliability
- **Relay:** one MCP client long-polls the inbox; a second client sends replies and acks. With a single client behind one lock, replies waited behind the 20-second poll and missed deadlines (`no_answer`) — found in practice run P11.
- **Early ticks:** a tick that arrives before its run's `start_session` waits up to 15 s instead of being refused.
- **Duplicates:** a tick is keyed by run and event id and worked once; a second delivery gets the first answer.
- **Week 1:** if the desk refuses the token before any week is done, the service writes a redo note and exits; the tmux loop restarts it and it redoes week 1 from a fresh process.
- **Refused writes:** every `credit_set_limit` result is checked; `over_the_desk_funds` is recorded as refused, not as set, and `unallocated` is taken from the answer.
- **Model failure:** each role falls back (workout → analyst, reviewer → code checks only, whole decision → `policy.fallback_decision`).

## Models and cost
OpenRouter with the cohort key: gpt-4.1-mini for decisions and review, gpt-4.1-nano for small steps; Gemini free tier as fallback. Tokens and cost are logged per call; a quarter costs a few cents. Langfuse traces one run, one span per week (`docs/TRACING.md`).

## Records and the run viewer
Every fact and move goes to `desk.jsonl` with its trace link: proposal, reviewer verdict, each check, final limit, evidence. `python -m desk.archive` copies a finished practice run into `runs/<name>/` with what changed before it and what it taught; `python -m desk.report` builds `runs/report.html`: borrower × week grid, a click opens the full decision chain, plus limit/drawn lines, outlooks against outcomes, and an estimated book value per run.

## Tests
`uv run pytest`: checks, duplicate ticks, a whole quarter on a made-up desk (`desk/fake_desk.py`), runway and season, funds hold, red freeze, staged request, MCP client (JSON and SSE, refused-token retry), week-1 redo.
