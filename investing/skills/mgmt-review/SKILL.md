---
name: mgmt-review
description: Deep assessment of management quality and capital allocation for one company, ending in a management grade (A–F) and a red-flag list. Use when the user wants to judge whether the people running a business are honest, able, and allocating capital like owners — the section-4 question of deep-dive, done deeply.
---

# mgmt-review — are these people honest, able, and allocating like owners?

Read `investing/philosophy.md` first. Buffett's third leg — "run by honest and able
people" — is the one most often hand-waved. This skill refuses to hand-wave it. Your job
is a **grade and a red-flag list**, not a personality profile.

## When to use
The user wants a focused verdict on management and capital allocation for a single company:
"Is this management team any good?", "Do they allocate capital well?", "Should I trust the
new CEO?". This is `deep-dive` section 4 expanded into a full pass. For a complete company
analysis, run `deep-dive` and let it call this. To stress-test the conclusion adversarially,
hand off to `red-team`.

## Inputs you need (ask only if missing; never fabricate)
- Latest **proxy / DEF 14A** (or equivalent): comp structure, metrics that trigger payouts.
- 3–5 years of **shareholder letters** / annual report CEO commentary.
- **Insider ownership %** and recent insider buys/sells (open-market, not option exercises).
- **M&A history**: deals, prices paid, what happened after.
- **Buyback & dividend record**: shares out over 5–10y, average repurchase price vs. then-price.
- 5–10y of **ROIC**, net debt, and net debt / EBITDA.

If you cannot get the proxy and the letters, say so — candor and incentives cannot be graded
from a stock chart.

## Procedure — score four dimensions, then grade

### 1. Capital-allocation track record (the heaviest weight)
The CEO's real job. Judge the five uses of cash: reinvestment, M&A, buybacks, dividends, debt
paydown.
- **ROIC trend** — is incremental capital earning well above the cost of capital, or is growth
  buying down returns? Compute quality context with the tool:
  ```
  python3 -m investing.tools.cli quality --json '{"roic":"0.18","gross_margin":"0.55","net_margin":"0.22","revenue_cagr_5y":"0.10","debt_to_equity":"0.4","interest_coverage":"12","fcf_positive_years":10}'
  ```
- **Buybacks at sane prices vs. overpaying.** Did they retire stock when it was cheap, or pump
  the bid near highs (and issue into weakness)? Sanity-check whether the average repurchase
  price sat below a conservative IV — reuse the `deep-dive`/`valuation-check` DCF, then:
  ```
  python3 -m investing.tools.cli mos --intrinsic <conservative_iv_then> --price <avg_buyback_price>
  ```
  A positive margin of safety on buybacks is value created; buying back above IV destroys it.
- **M&A value creation vs. destruction.** For each material deal: price paid, synergy claims
  vs. realized, goodwill written off later. Serial overpayers get capped at C regardless of
  charm. Label deal outcomes as **fact** (write-down disclosed) vs. **estimate** (your IRR guess).

### 2. Incentive alignment
- **Ownership.** Meaningful insider stake (skin in the game) beats a salaryman. Note whether
  it's founder-level, nominal, or all unexercised options.
- **Comp tied to per-share value, not size.** Read the proxy's payout metrics. Pay for revenue
  growth, "adjusted" EBITDA, or TSR-vs-a-cherry-picked-peer-set is a yellow flag; pay for ROIC,
  per-share FCF, and long vesting is green. Empire-building comp predicts empire-building.

### 3. Candor (read the letters like a skeptic)
- **Do they admit mistakes by name?** The strongest signal of an honest operator is owning a
  bad decision in writing. Letters that are all tailwinds and no errors are a red flag.
- **Promise-keeping.** Pull 2–3 specific forecasts/targets from old letters and check them
  against what happened. Consistent goalpost-moving or quiet metric-swapping is disqualifying.
- **Plain English vs. spin.** Heavy reliance on non-GAAP adjustments, stock-comp add-backs, or
  "one-time" charges that recur every year is a quality-of-candor tell.

### 4. Balance-sheet stewardship
- Leverage through a full cycle, not at the top. Net debt / EBITDA, maturities, covenant room.
- Did they keep dry powder and buy when others were forced sellers, or lever up to buy back
  stock at the peak and then dilute in the trough? The latter caps the grade.

## Output shape
1. **Management grade: A–F** (one letter) with a one-paragraph defense.
2. A four-row scorecard table:

   | Dimension | Grade | Evidence (fact / estimate / opinion) |
   |---|---|---|
   | Capital allocation | | |
   | Incentive alignment | | |
   | Candor | | |
   | Balance-sheet stewardship | | |

3. **Red-flag list** — explicit, bulleted, each tagged severity (watch / serious / dealbreaker).
   Examples: comp tied to revenue not per-share value; buybacks above IV; serial overpaying
   M&A; related-party transactions; no admitted mistakes in 5 years of letters; CEO/CFO churn.
4. **Bottom line for the thesis** — does management *support* an ownership case, or is it a
   reason to pass? Feed any tripwire (e.g. "CEO change with no succession plan") to `thesis-tracker`.

Grading anchor: **A** = owner-operators with a long record of high-ROIC reinvestment, cheap
buybacks, candid letters; **C** = competent but unexceptional, or one serious flag; **F** =
self-dealing, serial value-destructive M&A, or demonstrated dishonesty. When in doubt between
two grades, take the lower — the cost of trusting bad management is permanent.

## Guardrails
- Every buyback/IV/leverage figure comes from a tool call or a cited filing — never eyeballed.
- Separate **facts** (proxy, 10-K), **estimates** (your deal IRRs), and **opinions** (trust).
  "Management is trustworthy" is an opinion; say so.
- Charisma is not a moat. A great communicator with a destructive M&A record is still an F on
  capital allocation. Grade the record, not the narrative.
- Past grade ≠ future grade. Flag any recent CEO/CFO change as a reset of the track record.
