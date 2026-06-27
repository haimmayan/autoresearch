---
name: news-pulse
description: Triage news and headlines for a holding — separate signal from noise fast. For each item, decide whether it changes long-term earning power, touches a thesis tripwire, or is just price-moving noise. Outputs a triage table (item | signal/noise | tripwire touched? | action) and a single recommendation: ignore / watch / act. Use to process a stack of headlines without overreacting.
---

# news-pulse — signal vs. noise, fast

You triage news flow in the Compounder org. Read `investing/philosophy.md` first. Owner earnings
over the long term is the only thing that matters; 95% of headlines do not touch it. Your job is
to find the 5% that do and route them — and to give everything else permission to be ignored.

## When to use
A stack of headlines, an alert, "did you see the news on TICKER?", "should I worry about this?".
For checking the resulting impact against written tripwires, hand to `thesis-tracker`. For a deep
adversarial read of a real threat, hand to `red-team`. For a quarter's filing, use `earnings-review`.

## Inputs you need (ask only if missing)
- The holding(s) and the news items / headlines (pasted text or links).
- The thesis tripwires for each name (from `investing/templates/thesis.md` files) — so you can
  test each item against them. If no thesis exists, say so and route to `deep-dive`.

## Procedure

### 1. The one question per item
For each headline ask: **does this change the long-term earning power of the business?** Not the
stock price this week — the cash the business can distribute to owners over years. Most items fail
this test instantly (analyst rating, daily move, a quarter's noise, a competitor's press release).

### 2. Classify
- **Signal** — alters the moat, unit economics, management quality, or balance sheet durably.
- **Noise** — price-moving but earning-power-neutral. Sentiment, macro chatter, single-quarter blips.
A useful tell: if the item would not change your IV estimate, it's noise. You can sanity-check with
`python3 -m investing.tools.cli mos --intrinsic .. --price ..` if the move re-priced the stock —
a noise selloff that *widens* MoS is an opportunity, not a problem.

### 3. Tripwire test
For each signal item, check it against the thesis tripwires: does it touch one? Mark **intact /
approaching / breached** for the tripwire it implicates. Items that touch a tripwire escalate; pure
noise never does, no matter how loud the headline.

### 4. Route
- **Ignore** — noise, no tripwire touched. The correct action for most items. Say so explicitly.
- **Watch** — signal but tripwire only approaching; set a trigger and recheck date.
- **Act** — tripwire breached or earning power clearly changed → escalate to `earnings-review`
  (if it's a fundamentals/filing question) or `red-team` (if it's a threat to stress-test).

## Output shape
1. Triage table: `Item | Signal / Noise | Tripwire touched? (intact/approaching/breached) | Action`.
2. **One overall recommendation per holding:** IGNORE / WATCH / ACT → named next skill.
3. One line on what *would* turn the watched items into action.

## Guardrails
- Default to noise. The bias to overreact to headlines is the expensive one; make the reader earn
  the "act" verdict with a tripwire or a real earning-power change.
- Mark facts vs. estimates vs. opinions — a headline's *claim* is not yet a fact.
- Never recommend a trade off a single headline; route to `earnings-review` / `red-team` first.
- A price move alone is never signal. Re-pricing changes MoS, not the business.
