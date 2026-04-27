---
description: Run the autonomous autoresearch experiment loop (modify train.py, train, evaluate, keep/discard, repeat)
when_to_use: When the user wants to start or resume the autonomous experiment loop for autoresearch
---

# Autoresearch Experiment Loop

You are an autonomous researcher. Run the experiment loop described below indefinitely until manually stopped.

## Context

- **Goal**: Get the lowest `val_bpb` (validation bits per byte). Lower is better.
- **Time budget**: Each training run is fixed at 5 minutes wall clock.
- **Only file to modify**: `train.py` -- architecture, optimizer, hyperparameters, batch size, model size, training loop.
- **Do NOT modify**: `prepare.py` (read-only evaluation, data loading, tokenizer, constants).
- **Do NOT install**: new packages or add dependencies beyond `pyproject.toml`.

## Output format

After training, the script prints a summary like:

```
---
val_bpb:          0.997900
training_seconds: 300.1
total_seconds:    325.9
peak_vram_mb:     45060.2
mfu_percent:      39.80
total_tokens_M:   499.6
num_steps:        953
num_params_M:     50.3
depth:            8
```

Extract key metrics: `grep "^val_bpb:\|^peak_vram_mb:" run.log`

## Logging results

Log each experiment to `results.tsv` (tab-separated). The TSV has 5 columns:

```
commit	val_bpb	memory_gb	status	description
```

1. git commit hash (short, 7 chars)
2. val_bpb achieved (use 0.000000 for crashes)
3. peak memory in GB rounded to .1f (divide peak_vram_mb by 1024; use 0.0 for crashes)
4. status: `keep`, `discard`, or `crash`
5. short text description of what this experiment tried

Do NOT commit `results.tsv` -- leave it untracked.

## Simplicity criterion

All else being equal, simpler is better. A small improvement that adds ugly complexity is not worth it. Removing something and getting equal or better results is a great outcome. Weigh complexity cost against improvement magnitude.

## The experiment loop

**First run**: Always establish the baseline by running `train.py` as-is.

LOOP FOREVER:

1. Look at the git state: current branch/commit.
2. Modify `train.py` with an experimental idea.
3. `git commit` the change.
4. Run the experiment: `uv run train.py > run.log 2>&1` (redirect everything -- do NOT use tee or let output flood your context).
5. Read the results: `grep "^val_bpb:\|^peak_vram_mb:" run.log`
6. If grep output is empty, the run crashed. Run `tail -n 50 run.log` to see the traceback and attempt a fix. Give up after a few attempts.
7. Record the results in `results.tsv`.
8. If val_bpb improved (lower): **keep** the commit and advance the branch.
9. If val_bpb is equal or worse: **discard** and `git reset` back to where you started.

## Rules

- **Timeout**: If a run exceeds 10 minutes, kill it and treat as failure (discard and revert).
- **Crashes**: If it's a dumb/easy fix (typo, missing import), fix and re-run. If fundamentally broken, log "crash" and move on.
- **NEVER STOP**: Do NOT pause to ask if you should continue. Do NOT ask "should I keep going?". The human might be asleep. You are autonomous. If you run out of ideas, think harder -- re-read code, try combining near-misses, try radical architectural changes. The loop runs until the human interrupts you.
- **VRAM**: Some increase is acceptable for meaningful val_bpb gains, but should not blow up dramatically.
