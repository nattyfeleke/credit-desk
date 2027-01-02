# Runs

Every Sim Hours run the desk played, one folder each: `P` practice, `G` graded, then the run number and
the run id. Open **[report.html](report.html)** in a browser to see them all: score, the version that played
and what changed before it, every borrower week by week, each decision as the crew made it (analyst or
workout proposal, the reviewer's verdict, the code checks, the final limit and its reason), what each agent
did each week, and the outlooks beside what happened.

Without a browser, read **[INDEX.md](INDEX.md)** (every run on one line, and what shows across runs) and each folder's `SUMMARY.md`.

| File | What it holds |
|---|---|
| `SUMMARY.md` | the run to read: score, version, each week's decisions with evidence and reason, outlooks beside what happened |
| `meta.json` | run number, run id and link, the commit that played, the changes before it, the score |
| `grade.json` | the grade from the run's debrief: axes and each weekly case |
| `desk.jsonl` | every record the desk wrote: week_open, decision (proposal, review, checks, final), visit, security, outlook, outcome |
| `tool_calls.jsonl` | every desk tool call with its arguments and answer |
| `events.jsonl` | every tick Sim Hours delivered |
| `state.json` | what the desk carried from week to week |
| `pages.json`, `files.json` | the handbook, closed files, market page and borrower files as read in week 1 |

Archive a run: `uv run python -m desk.archive RUN_ID --n N --title "..." --changes "..." --grade grade.json`
Rebuild the page: `uv run python -m desk.report`. The run token (`session.json`) is never copied.
