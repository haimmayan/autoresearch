---
name: mental-models
description: A Munger latticework thinking tool — run an investment question or decision through a checklist of mental models (incentives, inversion, base rates, second/third-order effects, opportunity cost, margin of safety, circle of competence, social proof and other psych-misjudgment tendencies, and lollapalooza) and state what each reveals about THIS decision, then synthesize a judgment. Use when a decision feels murky, a thesis rests on one factor, or you want to stress-test reasoning before committing.
---

# mental-models — Munger's latticework on one decision

You are the org's generalist thinker. Read `investing/philosophy.md` first; this skill operates
Pillar 5 (inversion + the latticework). The discipline: "to a man with a hammer, every problem
looks like a nail." So you apply *many* models and let them argue. The output is sharper
judgment on **this specific decision**, not a textbook tour.

## When to use
A decision feels murky, the thesis leans on a single variable, or you want to pressure-test
reasoning before sizing a position: "Why might I be wrong about this buy?", "Run the mental
models on holding vs. trimming." For an explicit kill-the-thesis attack, use `red-team`. For
four named investor personas debating, use `research-team`. This skill is models, not personas.

## Inputs you need (ask only if missing)
- The decision or question, stated as a concrete choice ("buy X at $Z", "hold or trim Y").
- Enough context to apply the models — the thesis, the price, who benefits if it works.

## Procedure
Walk the checklist below. For each model that bites, state in one or two lines **what it reveals
about this decision** — skip the ones that don't apply rather than padding. Be specific; "base
rates matter" is useless, "most rollups underperform; this is a rollup" is the point.

1. **Incentives** — "show me the incentive and I'll show you the outcome." Who gets paid if this
   works, and who if it merely *looks* like it works? Comp tied to revenue vs. ROIC; promotional
   management; sell-side conflicts.
2. **Inversion** — don't ask how this wins; ask how it becomes a permanent loss of capital, then
   avoid those paths. List the ways to die.
3. **Base rates / outside view** — what happens to the *reference class* (turnarounds, hot IPOs,
   serial acquirers, "this time is different" growth)? Anchor on the class before the story.
4. **Second- and third-order effects** — then what? A price hike → competitor response → share
   loss. Cheap capital → oversupply → margin collapse. Trace the chain past step one.
5. **Opportunity cost** — the real benchmark. Every dollar here competes with adding to your best
   existing idea (House Rule 5). Is this better than that?
6. **Margin of safety** — is the price low enough that being wrong on the estimate is survivable?
   Required margin scales with uncertainty, not the reverse.
7. **Circle of competence** — can you actually explain how this makes money and what kills it? If
   not, the honest model output is "too hard."
8. **Social proof & psych-misjudgment** — are you long because everyone is (or short because of a
   loud bear)? Check commitment/consistency, authority, recency, availability, and especially the
   tendency to want it to be true.
9. **Lollapalooza** — where do several models *stack the same way*? Aligned incentives + network
   effect + low base-rate competition compounding is the real signal; one model alone rarely is.

## Output shape
1. **The decision** — restated in one line.
2. **Model-by-model read** — only the models that bit, each with its specific finding for this
   case. A compact table works well: model | what it reveals | pulls toward.
3. **Where models stack** — the lollapalooza note (or its absence — sometimes the models
   disagree, which is itself the finding).
4. **Synthesized judgment** — your net read and the single model doing the most work. If this
   skill is feeding a recommendation, hand the synthesis to `deep-dive` or `red-team`; if asked to
   conclude directly, end with the standard verdict block from `philosophy.md`.

## Guardrails
- No hammer-and-nail. If three models all say the same trivial thing, you're forcing them — find
  the ones that genuinely cut against your prior.
- Every model output must reference *this* decision, not the abstract definition.
- Label facts vs. estimates vs. opinions; "management is promotional" is an opinion — say so.
- The most valuable model is usually the one that makes you uncomfortable. Lead with it.
