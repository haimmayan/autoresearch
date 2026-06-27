# Meridian Fastener Co. (MFC) — Investment Research

> **Illustrative example, not real.** MFC is a fictional company invented to demonstrate the
> `deep-dive` skill end to end. Every number below was produced by the `investing/tools/` CLI
> so the report is internally consistent — but the company does not exist and this is not
> investment advice.

*Analyst: deep-dive · Date: 2026-06-27 · Price at analysis: $80.00*

---

## Verdict

```
VERDICT: HOLD (watchlist — buy below ~$68)
Conviction: medium
Intrinsic value (conservative): $69 – $79 per share
Current price: $80   →   Margin of safety vs. low end: -17% (no discount)
One-line reason: A genuine high-ROIC compounder, but the market already prices in ~6% growth
  — there is no margin of safety at $80. Wonderful business, fair-to-full price.
Key risk that would break the thesis: commoditization of its fastener lines erodes the 22% ROIC.
What I'd need to see to change my mind: price below ~$68 (a real discount to conservative IV),
  or evidence the reinvestment runway is wider than 6%/yr.
```

---

## 1. Circle of competence
Industrial fasteners and engineered fastening systems is an understandable business: known
end-markets (aerospace, autos, construction), visible unit economics, slow technological change.
**Inside the circle.** Proceed.

## 2. Business model
MFC designs and manufactures specialized fasteners sold into mission-critical applications where
failure is expensive, so customers spec MFC by part number into multi-year platforms. *(Fact:
revenue $5.0B, FY2025 10-K.)* *(Estimate: ~70% of revenue is spec'd-in / recurring.)* *(Opinion:
the spec-in dynamic is the real source of pricing power.)*

## 3. Moat — **narrow-to-wide**, and it shows in the numbers

| Source | Grade | Evidence |
|---|---|---|
| Intangibles | Narrow | Qualified-supplier status on aerospace platforms; AS9100 certs |
| Switching costs | **Wide** | Re-qualifying a fastener mid-platform risks recertification; customers don't |
| Network effects | None | — |
| Cost advantage | Narrow | Scale in specialty alloys, but not a structural low-cost leader |
| Efficient scale | Narrow | Niche SKUs where one or two suppliers serve the whole market |

Proof in the numbers: **ROIC 22%**, gross margin 42%, stable for a decade. A moat that produces
durable 20%+ returns on capital is a real moat, not a story.

## 3a. Financial quality
```
python3 -m investing.tools.cli quality --json '{"roic":"0.22","gross_margin":"0.42","net_margin":"0.18","revenue_cagr_5y":"0.07","debt_to_equity":"0.4","interest_coverage":"12","fcf_positive_years":5}'
→ score: 68  grade: B
```
Quality grade **B**: outstanding returns on capital (full 30/30) and clean balance sheet, held
back from an A only by a mid-range gross margin (42%) and modest 7% growth. A durable B+ compounder.

## 4. Management & capital allocation
Ten-year ROIC consistently above 18%; buybacks concentrated in past drawdowns rather than at
peaks; net debt/EBITDA ~1.0x; CEO owns ~3% of shares. *(Opinion: capital allocation is rational
and owner-aligned.)* Hand off to `mgmt-review` for the full grade if sizing a position.

## 5. Valuation — the crux

All figures via the tools, in $millions unless noted (200M diluted shares):

| Item | Command | Result |
|---|---|---|
| Market cap | `market-cap --price 80 --shares 200000000` | **$16,000M** (= reported ✓) |
| Owner earnings | `owner-earnings --ni 900 --da 150 --maint-capex 120 --wc-change 30` | **$900M** ($4.50/sh) |
| DCF — low (4% growth) | `dcf --cf 900 --growth 0.04 --discount 0.10 --years 10` | $13,717M → **$68.58/sh** |
| DCF — base (6% growth) | `dcf --cf 900 --growth 0.06 --discount 0.10 --years 10` | $15,875M → **$79.38/sh** |
| Price-implied growth | `reverse-dcf --price 16000 --cf 900 --discount 0.10 --years 10` | **6.11%** |
| Margin of safety vs low | `mos --intrinsic 68.58 --price 80` | **-17%** |

**Read:** at $80 the market already demands ~6% perpetual-ish growth — right at the top of MFC's
historical band. You're paying full freight for a great business. No margin of safety.

## 6. Bear case (inversion)
For a permanent loss of capital: (a) a design-win cycle turns against MFC and platforms re-spec
to a cheaper qualified rival; (b) specialty-alloy input costs spike and the "pricing power"
proves weaker than the spec-in story implies; (c) an aerospace downcycle compresses the
highest-margin segment. None look imminent, but all would attack the 22% ROIC that the whole
thesis rests on. Recommend a `red-team` pass before buying.

## 7. Thesis tripwires (for `thesis-tracker`)
- [ ] ROIC falls below 15% for two consecutive years (moat erosion)
- [ ] Gross margin drops below 38% (lost pricing power)
- [ ] Net debt/EBITDA rises above 2.0x (capital-allocation discipline slips)
- [ ] Price falls below $68 → **upgrade to BUY** (margin of safety appears)

---

*This is what the framework is for: a high-quality business correctly identified, and the
discipline to still say HOLD because the price offers no margin of safety. The decision is to
wait, with a pre-committed buy level — not to rationalize a purchase.*
