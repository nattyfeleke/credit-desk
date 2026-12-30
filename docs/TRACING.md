# Tracing the desk with Langfuse

If you can't trace it, you can't explain it. Every graded move has to be explained from evidence, so the desk records each run as one Langfuse trace and links every decision record to it.

## Shape of a run

```
trace  run <run_id>        session_id = run id, version = git commit, tags practice|graded
└─ agent  desk-run
   └─ span  tick week N    one per weekly tick
      ├─ tool        read_desk
      ├─ tool        read_statement      (capture_input=False for whole statements)
      ├─ generation  decide_limit        model, tokens, cost (pass usage_details / cost_details)
      ├─ guardrail   check move_size | funds | group_cap   score check_refused = true/false
      └─ tool        set_limit           only when no check blocked the move
```

The code is in `desk/tracing.py`. The demo quarter (`python -m dashboard.demo`) uses it end to end.

## Turn it on (free Langfuse Cloud project)

1. Create a project at cloud.langfuse.com, then make a key pair in the project settings.
2. Install the extra: `uv sync --extra trace`. This needs Python 3.11+; older versions quietly install an old SDK.
3. Put `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY` and `LANGFUSE_BASE_URL` (the project's region) in `.env`. Never commit that file.
4. Load it before running, because the SDK reads environment variables, not the file:
   ```
   set -a; . ./.env; set +a
   ```
5. Run. The first call runs `auth_check()`, which fails loudly if the keys or the region are wrong.

Without keys, tracing is a no-op and nothing leaves the machine.

## From trace to record

- `tracer.link()` adds `trace_id` and `trace_url` to each record. The trace id is seeded from the run id, so it is known before any export.
- `python -m desk.export_traces <run_id> --state var` writes these files to `runs/<run_id>/`:
  - `trace.jsonl`: every step, with input and output
  - `scores.jsonl`
  - `decisions.jsonl`: each decision with its evidence, reason, check result and trace link
- The export retries because reads lag ingestion by 15 to 30 seconds.

## Rules kept

| Rule | How |
|---|---|
| One trace per run, one span per tick | `Tracer.run()` / `Tracer.tick()` |
| Attributes set once, at most 200 characters | `propagate_attributes` at the root; values shortened |
| Proof that each guardrail fired | `check_refused` BOOLEAN score on every check; filter on it |
| Cost per run and per change | tokens and cost on every generation |
| Practice and graded runs kept apart | `environment` and `tags`; graded runs use `sample_rate=1.0` and are never sampled |
| Secrets never sent | `mask=redact` scrubs key-like strings; keep secrets out of span names and score comments too |
| No lost traces | `flush()` at exit and on SIGTERM/SIGINT |
| Threads keep their parent | run pool work with `contextvars.copy_context().run` |
