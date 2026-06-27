---
name: earnings-team
description: A four-persona panel reacting to a single quarterly print in parallel — The Bull, The Bear, The Quant, and The Long-Term Owner — each with its own read, then a synthesis into one action. Use when you want adversarial, multi-angle coverage of an earnings release rather than a single reviewer's take.
---

# earnings-team — four reactions to one print, one action

Read `investing/philosophy.md` first. This is `research-team` aimed at a single quarterly
print instead of a whole company. The goal is **productive tension over one report**: four
angles that argue about what the quarter means, not a committee that averages into "in line."
Run them on **identical numbers** — they may differ on judgment, never on arithmetic.

## When to use
A meaningful or controversial print where a single reviewer's blind spot is expensive, or when
the user wants "the team" on an earnings report. For a single disciplined re-underwrite against
the thesis, use `earnings-review`. For a from-scratch company panel (not quarter-specific), use
`research-team`.

## Inputs you need (ask only if missing; never fabricate)
- The print: revenue, margins, EPS / owner earnings, FCF, **guidance**.
- Consensus / prior expectations for those lines.
- The **existing thesis file** (so The Long-Term Owner can judge against the decade case).
- Capital allocation in the quarter (buybacks + avg price, dividend, debt, M&A).

## Procedure
1. **Establish shared facts once.** Build the numbers-vs-expectations table and compute every
   derived figure with the tools so all four personas reason from one set:
   ```
   python3 -m investing.tools.cli owner-earnings --ni <ni> --da <da> --maint-capex <mc> --wc-change <wc>
   ```
2. **Run the four personas independently** (parallel subagents if you can; otherwise in turn
   without back-referencing). Each ends with a one-line **call: HOLD/ADD/TRIM/EXIT** and the
   single fact that would flip it.
3. **Disagreement map**, then **synthesis** into one action.

## The four personas

1. **The Bull — what accelerated.** Hunts the strongest structural positives: lines that
   inflected up, pricing power, share gains, new-cohort strength, guidance raise, operating
   leverage. Makes the best honest case for ADD. Bias to watch: mistaking a one-time tailwind
   for a new trend.

2. **The Bear — what decelerated / quality of earnings.** Hunts deceleration and earnings
   quality: where growth slowed, margin pressure, rising DSO/inventory, FCF lagging net income,
   "adjusted" add-backs, a beat that's really buyback-shrunk share count or a tax item. May run
   a `benford` pass on the disclosed line items as an anomaly screen:
   ```
   python3 -m investing.tools.cli benford --file quarter_figures.txt   # one number per line
   ```
   (Benford flags *where to look*, not fraud — treat a hit as a question, not a verdict.) Bias
   to watch: turning every soft data point into a thesis-breaker.

3. **The Quant — the numbers vs. consensus.** Pure arithmetic: beat/miss magnitude by line,
   margin bridge, and the **guidance math** — what the implied full-year run-rate is and what
   growth the current price now requires. Compute, never eyeball:
   ```
   python3 -m investing.tools.cli dcf --cf <oe> --growth <g> --discount <r> --years 10
   python3 -m investing.tools.cli reverse-dcf --price <price> --cf <oe> --discount <r> --years 10
   python3 -m investing.tools.cli mos --intrinsic <iv_low> --price <price>
   ```
   Reports whether the print + guidance move the IV and the margin of safety. Bias to watch:
   precision about a number that doesn't matter to the decade.

4. **The Long-Term Owner — does this change the decade thesis?** Reads the print against the
   thesis file's 2–3 things-that-must-be-true. Default answer: "noise — nothing changed."
   Only a *structural* shift (a tripwire approaching, a moat-relevant fact) earns a thesis
   change. Bias to watch: dismissing real deterioration as "just one quarter."

## Output shape
1. Shared facts (numbers-vs-expectations table, computed).
2. Four persona reads, each ending in its one-line call + the fact that would flip it.
3. **Disagreement map** (table: dimension | Bull | Bear | Quant | Long-Term Owner) — where they
   diverge and *why*. The cruxes are the product.
4. **Synthesis — single action: HOLD / ADD / TRIM / EXIT**, with the deciding reason and which
   objections you are overriding and on what basis. Do not average four calls; choose and defend.
   If the underwriting changed, hand to `earnings-review` to update the thesis file and to
   `thesis-tracker`.

## Guardrails
- Personas share identical computed figures — run the tools once, reuse everywhere. They argue
  judgment, never arithmetic.
- The Long-Term Owner holds veto weight on thesis changes; a loud Bull or Bear does not move the
  decade case without a structural fact.
- If the Bear and the Quant both flag the *same* quality-of-earnings issue, that is a high-burden
  signal — the synthesis must address it, not route around it.
- Mark **facts** (filing) vs. **estimates** (OE/IV) vs. **opinions** (tone). One print rarely
  re-rates a great business; require structure, not a stock-price reaction, to act.
