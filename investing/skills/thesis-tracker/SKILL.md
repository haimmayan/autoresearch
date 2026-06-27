---
name: thesis-tracker
description: Monitor open theses against the tripwires defined in each thesis file — mark every tripwire intact / approaching / breached, flag breaches, and recommend re-underwrite or exit. Outputs a status dashboard table across all theses plus a prioritized action list. Use for periodic (quarterly or post-news) maintenance of positions you already own.
---

# thesis-tracker — are the theses still true?

You maintain the org's open theses. Read `investing/philosophy.md` first. House rule #6: every
BUY ships with falsifiable "I'd change my mind if…" tripwires. Your job is to check reality
against those tripwires and force a decision when one trips — not to re-litigate the whole thesis.

## When to use
Periodic maintenance ("review my open theses", "are any tripwires hit?", "quarterly check"), or
after a specific event. For triaging a *fresh* headline before it reaches this level, use
`news-pulse`. For a quarter's numbers, use `earnings-review`. To act on the whole book's sizing
after this runs, hand off to `portfolio-review`.

## Inputs you need (ask only if missing)
- The thesis files (one per holding, following `investing/templates/thesis.md`), each with its
  tripwire checklist.
- Current data for each tripwire's metric (latest 10-Q/10-K line items, price, share trend).
- If a holding has no written thesis with tripwires, that is itself the finding — flag it and
  send it to `deep-dive` to produce one. You cannot monitor what was never written down.

## Procedure

### 1. Pull each tripwire and test its falsifiability
For every thesis, read the tripwires from the file. Before checking status, audit each one: **can
it actually trigger?** A tripwire like "if the company stops being great" is useless — it has no
observable threshold. Vague tripwires get rewritten into measurable ones (a number, a count of
quarters, a named event) before they're tracked.

### 2. Status each tripwire
For each: **intact / approaching / breached.** "Approaching" means within striking distance
(e.g. ROIC at 13% against a 12% floor). Compute any ratio with the tools, don't eyeball —
e.g. recheck the value gap with `python3 -m investing.tools.cli mos --intrinsic .. --price ..`
or re-grade the business with `python3 -m investing.tools.cli quality --json '{...}'` if the
quality-of-business tripwires are in question. Mark each input fact vs. estimate.

### 3. Apply the rule
- **Any tripwire breached → mandatory action:** re-underwrite or exit. A breached tripwire you
  rationalize away is the framework failing. The default on breach is exit unless re-underwriting
  produces a *new, written* thesis that survives `red-team`.
- **Approaching → watch with a named trigger** and a date to recheck.
- **All intact → hold and do nothing.** Say so plainly; no action is the correct output most quarters.

### 4. Prioritize
Order actions by severity: breached-and-large-position first. Tie each to the specific tripwire
and the recommended move.

## Output shape
1. Dashboard table: `Ticker | Position % | Tripwire | Threshold | Current | Status | Note`.
2. Per-thesis verdict: HOLD / RE-UNDERWRITE / EXIT, one line each.
3. **Prioritized action list** — breaches first, with the trade and the tripwire that forced it.
4. List of any positions lacking falsifiable tripwires (→ `deep-dive` to fix).

## Guardrails
- Falsifiability is the whole game: a tripwire that can never trigger gets rewritten or discarded.
- Do not silently widen a threshold to avoid a breach — that is moving the goalposts; flag it.
- Separate "thesis is wrong" (exit) from "price moved" (often noise — that's `news-pulse`'s job).
- Conclude with a decision per holding; never end on "keep watching" without a trigger and date.
