---
description: Set up a new autoresearch experiment (branch, data check, results.tsv)
when_to_use: When the user wants to start a new autoresearch experiment from scratch
---

# Autoresearch Setup

Set up a new autoresearch experiment. Follow these steps:

1. **Agree on a run tag**: Propose a tag based on today's date (e.g. `mar5`). The branch `autoresearch/<tag>` must not already exist -- this is a fresh run.
2. **Create the branch**: `git checkout -b autoresearch/<tag>` from current master.
3. **Read the in-scope files**: The repo is small. Read these files for full context:
   - `README.md` -- repository context.
   - `prepare.py` -- fixed constants, data prep, tokenizer, dataloader, evaluation. Do not modify.
   - `train.py` -- the file you modify. Model architecture, optimizer, training loop.
4. **Verify data exists**: Check that `~/.cache/autoresearch/` contains data shards and a tokenizer. If not, tell the human to run `uv run prepare.py`.
5. **Initialize results.tsv**: Create `results.tsv` with just the header row:
   ```
   commit	val_bpb	memory_gb	status	description
   ```
6. **Confirm and go**: Confirm setup looks good, then kick off the experimentation by running `/autoresearch`.
