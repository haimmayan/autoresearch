---
name: earnings-review
description: Analyze one quarterly print against an existing thesis — actuals vs. expectations, signal vs. noise, the thesis tripwire check, capital allocation in the quarter — and end with a HOLD/ADD/TRIM/EXIT action. Use when a company you already own (or track) reports and you need to know whether the thesis still holds.
---

# earnings-review — one print, against the thesis you already wrote

Read `investing/philosophy.md` first. This is **not** a fresh analysis. You own (or are
tracking) this business with a written thesis; a quarter just dropped. The only question that
matters: **did this print change the multi-year underwriting, or is it noise?** Default to
"mostly noise" and make the quarter prove otherwise.

## When to use
A held/tracked name reports and you want a disciplined re-underwrite of *that quarter*.
For a full from-scratch analysis, use `deep-dive`. For a panel of personas reacting to the
print, use `earnings-team`. For across-portfolio monitoring of all tripwires, use
`thesis-tracker`.

## Inputs you need (ask only if missing; never fabricate)
- The **existing thesis file** (`investing/templates/thesis.md` format) — the 2–3 things that
  must be true and the **tripwires**. If there is no written thesis, stop and write one first;
  you cannot review a print against a thesis that does not exist.
- The **press release / 10-Q**: revenue, margins, EPS or owner earnings, FCF, guidance.
- **Consensus / your prior expectations** for those lines.
- Capital-allocation actions in the quarter: buybacks (shares + avg price), dividend, debt, M&A.

## Procedure

### 1. Actuals vs. expectations (compute, don't eyeball)
Fill the template's table. Verify any derived figure with the tools rather than trusting the
headline:
- Owner earnings for the quarter, if you want a cleaner number than reported EPS:
  ```
  python3 -m investing.tools.cli owner-earnings --ni <ni> --da <da> --maint-capex <mc> --wc-change <wc>
  ```
- If guidance moves the IV, re-run a conservative DCF and the margin of safety vs. today's price:
  ```
  python3 -m investing.tools.cli dcf --cf <oe> --growth <g> --discount <r> --years 10
  python3 -m investing.tools.cli mos --intrinsic <iv_low> --price <price>
  ```
A beat that is all below-the-line (tax, buyback-shrunk share count, one-timers) is not a beat
of the business. Decompose it.

### 2. Signal vs. noise
For every metric that moved, classify it: **structural** (mix shift, pricing power gained/lost,
unit economics, cohort behavior, share gain/loss) or **transient** (FX, weather, a pull-forward,
a comp artifact, a single large customer). Only structural items touch the thesis. Spell out
which is which — this is the core value of the skill.

### 3. Tripwire check (from the thesis)
Walk the thesis file's tripwire list one by one and mark each **clear / approaching / tripped**,
with the number that decides it. A tripped tripwire is not automatically EXIT, but it forces an
explicit re-underwrite and shifts the burden of proof onto staying. This is the non-negotiable
step — never skip it.

### 4. Capital allocation this quarter
What did they do with cash? Buybacks done at sane prices or chasing the stock? Check the
quarter's average repurchase price against your conservative IV:
```
python3 -m investing.tools.cli mos --intrinsic <conservative_iv> --price <avg_buyback_price>
```
Dividend sustainable from FCF? New debt prudent? Any M&A underwritten sensibly? A great quarter
paired with value-destructive capital allocation is a downgrade, not an upgrade. (For a full
management pass, see `mgmt-review`.)

### 5. Action
One decision, one reason.

## Output shape
A filled-in `investing/templates/earnings-note.md`:
- One-line read: **thesis-on-track / thesis-wobbling / thesis-broken** — and why.
- Numbers-vs-expectations table (computed figures).
- What changed in the business (signal, not noise).
- Tripwire check (each item: clear / approaching / tripped).
- Capital allocation this quarter.
- **Action: HOLD / ADD / TRIM / EXIT**, with the single deciding reason.

If the underwriting changed, **update the thesis file** (IV range, tripwires, what-we're-betting-on)
and note it for `thesis-tracker`.

## Guardrails
- The thesis is the yardstick. Do not silently move the goalposts to make a held name look fine —
  if the IV fell, say the IV fell and re-derive the margin of safety.
- One quarter rarely makes or breaks a decade thesis. Resist both panic-EXIT and cheerleader-ADD;
  require a *structural* change to move off HOLD.
- Mark **facts** (filing) vs. **estimates** (your OE/IV) vs. **opinions** (management tone read).
- A reaction in the stock price is not a result of the business. Review the print, not the tape.
