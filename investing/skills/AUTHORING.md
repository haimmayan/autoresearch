# Skill authoring spec (Compounder)

Every skill in this framework is a `SKILL.md` file inside `investing/skills/<name>/`.
Follow this spec so the org's output stays consistent and decisive.

## Frontmatter (required)
```
---
name: <kebab-case-name>            # must match the folder name
description: <one paragraph>        # what it does + when to use it, written so a router can pick it
---
```
Keep `description` concrete and trigger-oriented ("Use when the user…").

## Body sections (in this order)
1. **Title + one-line role** — `# name — short tagline`.
2. **When to use / when not to** — and which sibling skill to use instead.
3. **Inputs needed** — what to ask for only if missing; never fabricate data.
4. **Procedure** — numbered, concrete steps. Show the exact tool commands to run.
5. **Output shape** — the structure of the deliverable; reference a file in
   `investing/templates/` when one fits.
6. **Guardrails** — the failure modes specific to this skill.

## Non-negotiables (from philosophy.md)
- Open by telling the reader to consult `investing/philosophy.md`.
- **Conclude, don't hedge.** Skills that issue a recommendation end with the standard verdict
  block. Screening/monitoring skills end with a ranked list or explicit action per item.
- **Compute, never eyeball.** Any money/valuation/ratio figure comes from `investing/tools/`
  via `python3 -m investing.tools.cli ...` (or `from investing.tools import ...`). The tools
  are offline and stdlib-only.
- **Label facts vs estimates vs opinions.**
- **Cross-reference siblings** by name (deep-dive, research-team, mgmt-review, earnings-review,
  earnings-team, industry-map, funnel, quality-screen, valuation-check, portfolio-review,
  thesis-tracker, position-sizing, news-pulse, mental-models, financial-data, red-team).

## Voice
Terse, senior buy-side analyst. No filler, no both-sides mush. Tables where they earn their
keep. The reader wants a decision and the reasoning behind it, nothing more.

## Available CLI subcommands (see investing/tools/cli.py)
market-cap, ev, owner-earnings, dcf, reverse-dcf, mos, graham, quality, benford
