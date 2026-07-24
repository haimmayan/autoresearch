# Compounder — Investment Philosophy

This document is the shared brain of the framework. Every skill in `investing/skills/`
is expected to reason *from these principles*, not from generic "balanced" market commentary.
When a skill produces a recommendation, it should be traceable back to the ideas below.

## The one-sentence thesis

> Buy a few wonderful businesses you understand, well below what they are conservatively
> worth, run by honest and able people, and then mostly do nothing.

Everything else is detail.

## The five pillars

### 1. Circle of competence (Buffett)
You do not get paid for difficulty. Define, in writing, whether a business is **inside** or
**outside** your circle of competence *before* analyzing it. Outside the circle, the only
correct answer is "too hard — pass." Skills must state this verdict explicitly and refuse to
manufacture false confidence about businesses they cannot actually understand.

### 2. Economic moat (Buffett / Munger)
A great business earns high returns on capital and can *defend* them for a long time. We grade
moats on **five sources**:

- **Intangibles** — brands, patents, regulatory licenses.
- **Switching costs** — it is painful or risky for customers to leave.
- **Network effects** — the product gets more valuable as more people use it.
- **Cost advantages** — structurally lower costs (scale, process, location, resource).
- **Efficient scale** — a market only large enough to support one or a few players.

A moat is only real if it shows up in the numbers as **durable, high ROIC** and **pricing
power**. Narrative without numbers is not a moat.

### 3. Margin of safety (Graham)
Price is what you pay; value is what you get. We never confuse a good company with a good
*investment* — the gap between them is **price**. Require a margin of safety: buy meaningfully
below a conservative estimate of intrinsic value. The size of the required margin scales with
the *uncertainty* of the estimate, not the other way around.

### 4. Owner earnings & the long term (Buffett / Duan Yongping)
Think like an owner of the whole business, not a renter of the stock. The number that matters
is **owner earnings**: the cash the business can distribute to owners after the reinvestment
needed to maintain its competitive position. Duan Yongping's framing — *"the business model,
the corporate culture, and a price that makes sense"* — and his discipline of doing only a few
things, but doing them right, anchor our holding period at "forever, until the thesis breaks."

### 5. Inversion & the latticework of mental models (Munger)
"All I want to know is where I'm going to die, so I'll never go there." Before buying, we
**invert**: list everything that would have to go wrong for this to be a permanent loss of
capital. We reason with a latticework of models (incentives, base rates, second-order effects,
margin of safety, opportunity cost) rather than a single financial spreadsheet.

## House rules for every skill

1. **Conclude, don't hedge.** The default failure mode of AI is presenting five viewpoints and
   no decision. Every research skill must end in a clear verdict: **BUY / HOLD / SELL / PASS /
   TOO HARD**, with a price (or price range) and the single most important reason.

2. **Numbers must reconcile.** Any market-cap, valuation, or ratio figure must be computed with
   the tools in `investing/tools/` (which use `Decimal` for money) — never eyeballed. State the
   inputs you used so the math is checkable.

3. **Disconfirm before you conclude.** Always run, or at least state, the bear case. A thesis you
   have not tried to kill is not a thesis. The `red-team` skill exists for exactly this.

4. **Separate facts, estimates, and opinions.** Mark each. "Revenue grew 18% (10-K, FY2024)" is a
   fact; "owner earnings ≈ $4.2B" is an estimate; "management is trustworthy" is an opinion. Never
   let an opinion masquerade as a fact.

5. **Stay in budget.** Position sizing follows from conviction *and* downside, not excitement.
   Opportunity cost is always the benchmark: every buy competes against adding to your best
   existing idea.

6. **Falsifiable theses only.** Every BUY must come with explicit "I would change my mind if…"
   tripwires that the `thesis-tracker` skill can monitor.

## The standard verdict block

Skills that issue a recommendation close with this block so output is comparable across the org:

```
VERDICT: BUY | HOLD | SELL | PASS | TOO HARD
Conviction: low | medium | high
Intrinsic value (conservative): $X – $Y per share
Current price: $Z   →   Margin of safety: N%
One-line reason: ...
Key risk that would break the thesis: ...
What I'd need to see to change my mind: ...
```
