# Week 4: the credit desk, everything in one place

Status as of 2026-12-31. Covers what is done, how it works, the tools used, the results so far, and what is left.

---

## 1. The task

Week 4 (TRP) has two parts:

| Part | What | Status |
|---|---|---|
| **Interim** | Author a Sim Hours world and scenarios (the Medeb world). | ✅ Done. Graded **77/100** (realism 90, sealed half 60). Closed. |
| **Final** | Build an agent that runs a bank's **business credit desk** for one quarter (13 weekly ticks) in Sim Hours. It sets each borrower's credit limit every week, sends officers on visits, asks for security, and files default forecasts. The book is valued 13 weeks after the quarter. | 🟡 Agent built and tested on a practice desk. Real Sim Hours runs not done yet. |

**How the book is valued:** interest received, minus losses on borrowers that stop trading, plus the worth
of every borrower still trading *and still banking with us*. So cutting a good customer costs money too, not only lending to a bad one.

**Final deadlines (UTC)**

| What | When |
|---|---|
| Practice runs (3, not graded) | Dec 30 06:00 – Jan 2 20:00 |
| Graded runs (2, mean counts) | Jan 1 06:00 – Jan 2 20:00 (start the 2nd by **Jan 2 18:45**), then press "Submit as final" |
| Repo | **Jan 2 20:00** (late until 21:00) |
| Interview (final + repo) | by Jan 3 03:00 |

**The repo must contain:** README.md, CREDIT_POLICY.md (1 page, for the head of credit), DESIGN.md (≤2 pages),
`runs/` (per run: link, version, score, weekly decisions with evidence and reason, outlooks vs outcomes),
and RESULTS.md (the general agent's 28-point quarter vs ours, the 2 costliest decisions, changes with before/after runs).

**Repo grading rows (1/3/5):** credit judgement, reading evidence, learning across quarters, architecture
and context, control. *"A figure with no file or run behind it scores 1"*: every number needs a file.

---

## 2. What was built

Repo: https://github.com/nattyfeleke/credit-desk (Python 3.12, managed with `uv`).

```
Sim Hours ──relay──► desk/service.py ──► desk/agent.py ──► desk/crew.py (4 roles)
 (ticks)            operator contract     weekly loop         │
                                                              ▼
                                       desk/checks.py (code has the final say)
                                                              │
                                       desk/tools.py ──► credit_* tools on the desk
                                                              │
                         desk/records.py (desk.jsonl)   desk/tracing.py (Langfuse)
                                                              │
                                                  dashboard/ (watch a run)
```

### Files and their jobs

| File | Job |
|---|---|
| `desk/service.py` | The front door. Speaks the Sim Hours operator contract (`describe`, `start_session`, `deliver`, `status`, `stop`) over the relay. A tick delivered twice is worked once (SQLite answers.db). A slow week answers "accepted" after 45s and keeps working. `stop` writes `control.json`; every desk write checks it first. |
| `desk/mcp_client.py` | MCP client for the relay and the world (reused from Week 3). |
| `desk/agent.py` | `DeskAgent`: one week per tick. Read desk → read statements → plan visits → decide → crew → checks → write → outlooks. Memory in `state.json`. |
| `desk/crew.py` | The multi-agent crew: Analyst, Workout, Risk reviewer, Portfolio manager (section 3). |
| `desk/checks.py` | Code rules every write passes: sane value, max 25% move, harsh step, single-borrower cap, group cap, funds. Caps only trim increases; a cut never fails them. |
| `desk/policy.py` | Statement features, the red/amber/green risk band, prompts, the plain-code fallback decision, and `parse_caps` (regex backstop that reads caps from the handbook). |
| `desk/models.py` | One JSON chat client over OpenRouter (then Gemini free tier). A model per step, a cost cap, every call traced. |
| `desk/tools.py` | Wraps the `credit_*` desk tools: fits arguments to each tool's schema, adds idempotency keys, logs every call to `tool_calls.jsonl`, saves `world_tools.json`. |
| `desk/records.py` | Append-only `desk.jsonl` (fsync): run_start, week_open, decision, visit, security, outlook, outcome, score. |
| `desk/tracing.py` | Langfuse tracing (off unless keys are set). |
| `desk/export_traces.py` | Exports a run's traces and scores to `runs/<run>/` for the repo. |
| `desk/fake_desk.py` | A made-up 8-borrower practice desk for tests and trials (no network). |
| `dashboard/` | Read-only web dashboard to watch a run (standard library only). |
| `policy/lessons.json` | Knobs and lessons carried across quarters (version L0, from the brief). |
| `docs/` | KNOWLEDGE, TRACING, MODELS, CREW, this file, and `model_trials/` (raw trial results). |

---

## 3. How the desk decides

### Every week, for every borrower

1. **Read** the desk (limits, drawn, funds, caps) and each borrower's statement.
2. **Compute features in code:** utilisation, change in money coming in, weeks of falling receipts in a row,
   swing of the balance, "drawn only goes up", weeks pinned at the limit.
3. **Rate** each borrower in code (`policy.risk_band`):

| Rating | When |
|---|---|
| 🔴 Red | receipts fell 3 weeks in a row, or fell ≥15%, or pinned 3+ weeks while drawn only rises, or a visit found trouble |
| 🟠 Amber | pinned 2+ weeks, or receipts fell >5%, or drawn only rises |
| 🟢 Green | none of the above |

4. **Visits:** 2 officer visits a week, planned by the model, with a code guard against wasting them.
5. **Decide:** the crew proposes, reviews and orders.
6. **Check:** code checks cut or block anything unsafe.
7. **Write:** `credit_set_limit`, `credit_ask_security`, and outlooks at weeks 2, 6, 10.
8. **Record:** every decision goes to `desk.jsonl` with old, proposed, asked and final limits, the reason, evidence, the review and the checks.

### The crew (multi-agent, `desk/crew.py`)

Built like a bank's credit department, on the **four-eyes principle**: whoever proposes a limit never approves it alone.

| Role | In a bank | Job | Model |
|---|---|---|---|
| Analyst | relationship manager | proposes limit, reason, evidence, outlook for every borrower | gpt-4.1-mini |
| Workout | special assets | takes over red borrowers: cut path, security, outlook; owns visits | gpt-4.1-mini (visits: nano) |
| Risk reviewer | independent credit risk | approves / amends / rejects every change and every red borrower. Sees records and numbers, **never the Analyst's reasoning** | gpt-4.1-mini |
| Portfolio manager | head of credit | orders writes: cuts first, then raises by lowest risk and most evidence | code |

`DESK_CREW=0` runs the Analyst alone (single-agent fallback).

### Rules held in code, whatever the models say

- No move larger than 25% a week (a ceiling, not a target).
- No raise for a red borrower ("no zombie lending").
- A **harsh step** (below drawn and more than 3% under the old limit) needs `harsh_ok`, a red band, 2+ pieces of evidence, and two signatures (proposer and reviewer). Otherwise it's softened to `ceil(min(drawn, old × 0.97))`.
- Single-borrower cap, group cap (NBE SBB/87), and total funds. If no group cap is found, the default is 20% of funds, and the source is recorded.
- A red borrower visited in both of the last 2 weeks gives up its visit to the least-known borrower.
- If any model fails, that step falls back to plain code. The desk never stops deciding.

### Key terms

- **Limit:** the most a borrower may draw. **Drawn:** what they have used.
- **Exposure** = max(limit, drawn): what the bank can lose.
- **Outlook:** % chance the borrower stops trading before the valuation; scored by **Brier score** (calibration).

---

## 4. Tools and technology

| Tool | Used for |
|---|---|
| **Python 3.12 + uv** | project, dependencies, running |
| **httpx** | model API calls |
| **OpenRouter** (cohort key, allowed for Week 4) | models: `openai/gpt-4.1-mini` and `gpt-4.1-nano` |
| **Google AI Studio Gemini** (free tier, optional) | fallback model `gemini-2.5-flash-lite` |
| **Sim Hours** | operator contract `operator@1.0.0` over the relay; endpoint **natty-operator** (reused from Week 3) |
| **MCP** | the desk's `credit_*` tools: `credit_open_desk`, `credit_read_desk`, `credit_read_file`, `credit_read_statement`, `credit_read_page` (handbook / closed-files / market), `credit_set_limit`, `credit_ask_security`, `credit_send_officer` (2 a week), `credit_file_outlook` (weeks 2, 6, 10) |
| **Langfuse 5.4** (optional extra `trace`) | one trace per run, a span per week, an observation per tool/model call/check; refused checks are scored; keys masked |
| **SQLite** | first answers per event, so a repeated tick is worked once |
| **pytest** | 26 tests |
| **Git + GitHub** | https://github.com/nattyfeleke/credit-desk |

### Langfuse (from the Dec 31 class)

- One trace per run (seeded by run id), a span per tick, a `tool` / `generation` / `guardrail` observation per step.
- Session = run id; version = git commit; tags practice/graded; environment set; graded runs sampled at 100%.
- Refused checks get a `check_refused` BOOLEAN score.
- Secrets are masked (`mask=redact`), and traces flush at exit and on SIGTERM.
- `python -m desk.export_traces RUN_ID` writes `trace.jsonl`, `scores.jsonl`, `decisions.jsonl` into `runs/`.
- Details: `docs/TRACING.md`.

---

## 5. Settings (`.env`, never committed)

| Variable | Meaning |
|---|---|
| `DESK_RELAY_URL`, `DESK_RELAY_KEY` | relay endpoint (falls back to Week 3 `KESTREL_RELAY_*`) |
| `OPENROUTER_API_KEY`, `OPENROUTER_MODEL` | model key; default model `openai/gpt-4.1-mini` |
| `DESK_MODEL_<STEP>` | override one step's model, e.g. `DESK_MODEL_DECIDE_LIMITS` |
| `GEMINI_API_KEY` | optional free fallback |
| `DESK_COST_CAP_USD` | spend cap per run (default 0.50) |
| `DESK_CREW` | `0` = single agent; default crew on |
| `DESK_TAG` | `practice` or `graded` |
| `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY` | turn tracing on |

**Commands**

```bash
uv sync                                   # add --extra trace for Langfuse
uv run pytest                             # 26 tests, no network, no key
uv run python -m desk.service             # serve Sim Hours runs over the relay
uv run python -m desk.service --once      # smoke test: one relay item, then exit
uv run python -m dashboard.server --state var/runs/<run id>   # watch a run
uv run python -m desk.export_traces <run id> --out runs       # export traces for the repo
uv run python docs/model_trials/compare.py <label>            # a live quarter on the practice desk
```

---

## 6. Results so far (practice desk only, not Sim Hours)

All on `desk/fake_desk.py`: 8 borrowers. B04 (edible oil) fails; B06 weakens but survives. One run per
setup, run on 2026-12-31. Raw files are in `docs/model_trials/`.

### Model per step (`docs/MODELS.md`)

| Run | Setup | Cost | B04 (fails) at the end |
|---|---|---|---|
| mini | gpt-4.1-mini for everything | $0.064 | 380 |
| steps | **gpt-4.1** deciding | $0.225 | **5,600: never cut** |
| mix | nano reads / plans, mini decides | **$0.047** | 242 |

**Lesson:** the bigger model was worse. It saw "red, receipts falling 4 weeks" and still held the limit. It cost 3.5× as much.

### Single agent vs crew (`docs/CREW.md`)

| Run | Cost | B04 (fails) | B06 (survives) | Borrowers visited |
|---|---|---|---|---|
| mix (single agent) | $0.047 | 242 | cut 7,200 → 1,136 (−84%) | 3 |
| crew v1 | $0.076 | **5,432: never cut** | 6,242 | 7 |
| **crew v2 (kept)** | $0.072 | 300 | held, security taken | 7 |

**Lessons:**
- crew v1: the Workout agent held B04 once its limit equalled drawn ("at drawn, holding shrinks nothing" was added), and the reviewer's deep cut lost `harsh_ok` (the two-signature rule was added).
- crew v2 matches the single agent on the failing borrower and keeps the surviving customer the single agent cut. The reviewer rejected those cuts.

### Other measures

| Measure | Value |
|---|---|
| Tests | 26 passing (checks, duplicate tick, stop, whole quarter, tracing, model routing, crew) |
| Relay smoke test | authenticated, exit 0 |
| Model time per week | about 18–28 s |
| Cost per run | about $0.07 with the crew, against a $0.50 cap |

---

## 7. Lessons learned

1. **Models read limits as targets.** "Max 25% move" became "cut 25% as per policy." Fixed in the prompt ("a ceiling, not a target") and by honouring `harsh_ok` only on red.
2. **Code must have the final say.** Caps, funds and harsh steps are arithmetic. Code never gets them wrong; models sometimes do.
3. **Bigger is not better.** gpt-4.1 held a failing borrower; gpt-4.1-mini cut it.
4. **Separation of duties works.** An independent reviewer that never sees the argument stopped unneeded cuts on a surviving customer.
5. **Test the agents, not just the code.** crew v1 passed all tests and still failed the quarter. Only the live trial showed it.
6. **Cheap models are enough for reading and planning.** Moving those steps to nano cut cost 27% with no loss in decisions.

---

## 8. What is left

| # | Task | When |
|---|---|---|
| 1 | Commit and push the crew, model-per-step and docs | when you say |
| 2 | Practice run on Sim Hours (once it opens); check `world_tools.json`, `tool_calls.jsonl`, `errors.log`; fix argument/answer mismatches | before the graded runs |
| 3 | Graded run 1 with `DESK_TAG=graded` | Jan 1–2 |
| 4 | Graded run 2 | start by **Jan 2 18:45** |
| 5 | "Submit as final" | only with your OK |
| 6 | Export each run to `runs/` (`desk.export_traces`) | after each run |
| 7 | Write CREDIT_POLICY.md, DESIGN.md, RESULTS.md from real runs | by **Jan 2 20:00** |
| 8 | Parrot interview | by Jan 3 03:00 |

**Rules that stay in force:** no paid providers beyond the allowed cohort key; never commit `.env` or a key;
`interim/` stays private (git-ignored); don't share policies, or the books and results of a graded run.
