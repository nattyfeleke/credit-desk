# Credit desk: an operator agent for Debre Selam Bank's business credit desk

Runs the TRP2 Week 4 credit desk in Sim Hours. Each week it reads the desk, the statements, the files and the pages; sends the officer to at most two borrowers; sets every limit with a reason; asks for security; and files outlooks in weeks 2, 6 and 10. Funds, the NBE single and group limit, the size of a move and harsh steps are checked in code before any limit is set.

## Run it

Python 3.12 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync                      # add --extra trace for Langfuse
uv run pytest                # checks, duplicate tick, stop, a whole quarter on a made-up desk
uv run python -m desk.service              # serve Sim Hours runs over the relay (needs .env)
uv run python -m dashboard.server --state var/runs/<run id>   # watch a run
```

`.env` is never committed. It holds:
- `DESK_RELAY_URL` and `DESK_RELAY_KEY` (or the Week 3 `KESTREL_RELAY_*` names; it is the same relay endpoint)
- `OPENROUTER_API_KEY`, plus an optional `OPENROUTER_MODEL` (default `openai/gpt-4.1-mini`). Each step has its own model, set with `DESK_MODEL_<STEP>` ([docs/MODELS.md](docs/MODELS.md))
- optionally `LANGFUSE_*`, to turn on tracing ([docs/TRACING.md](docs/TRACING.md))
- `DESK_TAG=graded` for graded runs

## What answered the runs

| Part | File | Job |
|---|---|---|
| Front door | `desk/service.py` | operator@1.0.0 over the Sim Hours relay; a tick arriving twice is worked once |
| Agent | `desk/agent.py` | reader → planner (visits) → decider → checks → recorder, one week per tick |
| Crew | `desk/crew.py` | analyst, workout, independent risk reviewer, portfolio order: four eyes on every change ([docs/CREW.md](docs/CREW.md)); `DESK_CREW=0` for a single agent |
| Checks | `desk/checks.py` | funds, NBE single/group limit, move size, harsh step (outside the model) |
| Policy | `desk/policy.py`, `policy/lessons.json` | statement features in code, prompts, plain-code fallback, lessons carried across quarters |
| Tools | `desk/tools.py` | the `credit_*` tools; arguments fitted to each tool's schema; every call logged |
| Model | `desk/models.py` | OpenRouter (cohort key), then Gemini free tier; tokens and cost per call |
| Records | `desk/records.py` → `var/runs/<run>/desk.jsonl` | every fact and move, with its trace link |
| Tracing | `desk/tracing.py`, `desk/export_traces.py` | Langfuse: one trace per run, one span per week |

## Credit

The relay loop, the MCP client and the model client are reused from my Week 3 operator agent (`kestrel/`).
