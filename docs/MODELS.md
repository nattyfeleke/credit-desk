# A model per step

The desk asks the model six things. Each question goes to its own OpenRouter model
(`STEP_MODELS` in `desk/models.py`). Override any one in `.env` with `DESK_MODEL_<STEP>`.

| Step | How often | Model | Why |
|---|---|---|---|
| `digest_pages`: the handbook, closed files and market page | once a run | gpt-4.1-mini | caps and rules must be read right (`parse_caps` backs it up in code) |
| `digest_files`: summarise each borrower's file | once a run | gpt-4.1-nano | plain summary |
| `plan_visits`: pick 2 borrowers for the officers | weekly | gpt-4.1-nano | picks from risk bands the code already computed |
| `decide_limits`: the analyst's limit, reason and outlook per borrower | weekly | gpt-4.1-mini | the credit judgement |
| `workout`: red borrowers only | weekly | gpt-4.1-mini | cut path, security ([CREW.md](CREW.md)) |
| `review_limits`: changes and red only | weekly | gpt-4.1-mini | the independent reviewer |

Steps not listed use `OPENROUTER_MODEL`. If OpenRouter refuses a step's model (unknown id, no
access), the call falls back to `OPENROUTER_MODEL` on the same provider. The refused model is then
skipped for an hour. Gemini, when set, is the last fallback for every step.

## Trial: three full quarters on the made-up desk

Run on 2026-12-31 on `desk/fake_desk.py`: 8 borrowers, and B04 fails. This is not the Sim Hours
desk. Each run is one sample. Script: `docs/model_trials/compare.py`. Results: `docs/model_trials/*.json`
(cost and calls per step) and `*_desk.jsonl` (every decision).

| Run | Decide with | Read and plan with | Cost | B04, the failing borrower | Left on B04 when it failed |
|---|---|---|---|---|---|
| `mini` | gpt-4.1-mini | gpt-4.1-mini | $0.064 | cut from week 3 | 380 |
| `steps` | **gpt-4.1** | nano / mini | $0.225 | **held at 5,600 all 13 weeks** | 5,600 |
| `mix` (kept) | gpt-4.1-mini | nano / mini | **$0.047** | cut from week 2 | 242 |

What it showed:
- **The larger model was worse here.** gpt-4.1 held all 104 limits. It wrote "red band, receipts
  falling 4 weeks" and still kept B04's limit. It cost 3.5× as much.
- **Cheap models are enough for reading and planning.** Moving those steps to nano cut cost by 27%,
  and the decisions on B04 did not get worse.
- **Watch item:** nano sent an officer to B04 nearly every week. A visit to a borrower already
  known to be failing adds little; the second visit is where new evidence comes from.
