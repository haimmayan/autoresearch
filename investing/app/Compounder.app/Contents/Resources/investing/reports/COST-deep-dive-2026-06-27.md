# Costco Wholesale Corporation (COST) — Investment Research

*Analyst: deep-dive · Date: 2026-06-27 · Price at analysis: $945*

> Produced with the Compounder `deep-dive` skill. Business facts are sourced to Costco's
> FY2025 results (fiscal year ended Aug 31, 2025) and market data as of 2026-06-29 (see Sources).
> Every dollar/valuation figure was computed with the offline `investing/tools/` CLI so the math
> is exact and checkable. **Not investment advice.**

---

## Verdict

```
VERDICT: HOLD if owned · PASS for new capital (watchlist — a wonderful business at a brutal price)
Conviction: high
Intrinsic value (conservative): $374 – $628 per share
Current price: $945   →   Margin of safety: negative (≈ -50% even vs. the most generous case)
One-line reason: One of the best retail businesses ever built — a ~90%-renewal membership
  flywheel that earns most of its profit on dues, not goods — but at ~52x earnings and a 1.9%
  FCF yield the price already demands ~20%/yr FCF growth for a decade. Quality is not the
  question; price is, and there is no margin of safety.
Key risk that would break the thesis: the multiple, not the business — a de-rating from ~52x
  toward a still-rich ~30x is a ~40% price hit with the franchise fully intact.
What I'd need to see to change my mind: a price near $500–$630 (implied growth back to a
  defensible low-double-digits), OR durable evidence the warehouse/membership runway compounds
  FCF >15% for a decade (international box growth + fee hikes + e-comm leverage).
```

---

## 1. Circle of competence
**Inside the circle.** This is a simple, legible business: a membership warehouse club that sells
a tightly curated assortment of goods at razor-thin markups and makes its money on the annual
membership fee. There is no technology curve to forecast, no patent cliff, no platform risk. The
only genuinely hard variables are (a) how long international unit growth runs and (b) what the
market is willing to pay for it. **(a)** is underwritable; **(b)** is the entire problem. Proceed.

## 2. Business model
Costco operates ~900 warehouses worldwide, selling a deliberately limited SKU count (~4,000 vs.
30,000+ at a supermarket) at gross margins around ~12–13% — a fraction of normal retail. The
model is to sell merchandise at close to cost and earn the profit on the **membership fee**.
- *(Fact, FY2025)* Net sales **$269.9B** (+8.1% YoY); **membership fee income $5,323M** (+10.3%);
  operating income **$10,383M** (~3.85% of net sales); net income **$8,099M**; diluted EPS **$18.21**.
- *(Fact, FY2025)* Operating cash flow **~$13.3B**, capex **$5,498M** → **free cash flow ≈ $7.8B**.
- *(Fact, FY2025)* **~81M paid memberships** (+6.3%); renewal rate **~92.4% US/Canada**, **~90.5%
  worldwide**.
- *(Estimate/Fact)* Membership fees are **~51% of operating income** ($5,323M / $10,383M) — i.e.
  the merchandise operation roughly breaks even after costs and the **dues are the profit engine**.
- *(Opinion)* This is the cleanest expression of a flywheel in retail: low prices → more members →
  more buying power → lower prices. The fee is a near-pure annuity with ~90% retention.

## 3. Moat — **wide**, and it shows where it should (returns and renewal), not in gross margin

| Source | Grade | Evidence |
|---|---|---|
| Intangibles | Narrow | Trusted brand + Kirkland Signature private label; not a patent/license moat |
| Switching costs | **Wide (behavioral)** | ~90% global / ~92% US renewal; the $65/$130 fee is sunk → members self-justify by shopping more |
| Network effects | Narrow | Scale-driven, not a true user-to-user network; buying power improves with members |
| Cost advantage | **Wide** | Structural low-cost producer: limited SKUs, high volume per item, lean overhead, supplier leverage — durable and hard to copy at scale |
| Efficient scale | Narrow | Club retail is concentrated (Costco / Sam's / BJ's), but not a one-player market |

Proof in the numbers: the moat shows up as **~25% ROIC** *(estimate)* on a low-margin business —
extraordinary capital efficiency — plus a **~90% renewal rate** that has held for years and
**pricing power** (the recent fee increase to $65/$130 stuck, with renewal barely moving). A
~3.8% operating margin looks unremarkable until you see it compounds at high returns on a fast
inventory turn. **The moat is real because it produces durable high returns and pricing power,
exactly as the philosophy requires — even though it deliberately does *not* show up as a fat
gross margin.**

## 3a. Financial quality — read the score with care
```
python3 -m investing.tools.cli quality --json '{"roic":"0.25","gross_margin":"0.128","net_margin":"0.030","revenue_cagr_5y":"0.10","debt_to_equity":"0.27","interest_coverage":"50","fcf_positive_years":5}'
→ score: 60  grade: C
```
**The numbers and the narrative disagree here — and per house rule, I say so.** The generic
quality model scores margin lines and hands Costco a **C (60)** because its gross (~12.8%) and net
(~3.0%) margins are structurally thin — *which is the entire point of the model, not a weakness.*
The model can't see that those thin margins ride on a ~90%-renewal annuity and a ~25% ROIC. On the
metrics that actually capture this business — **ROIC (full 30/30), net-cash-leaning balance sheet,
and consistent FCF** — it scores top marks. Adjusting for the membership-annuity reality, this is
an **A-/A business wearing a C-grade margin profile**. Balance sheet: **~$14.2B cash vs. ~$5.7B
long-term debt** → effectively net cash; the franchise is fortress-financed.

## 4. Management & capital allocation
*(Opinion, well-supported)* A disciplined, low-ego, promote-from-within culture with a long record
of putting the member first (famous self-imposed markup caps, the $1.50 hot dog) — which is
precisely what protects the renewal rate that is the whole thesis. Capital allocation is
conservative and shareholder-friendly: a modest, growing regular dividend; opportunistic buybacks;
and a habit of paying large **special dividends** (e.g., the $15.00/share special in Jan 2024,
~$6.7B) when cash builds — a sane way to return capital without overpaying for its own richly
valued stock. *(Fact)* Debt is minimal and well-covered. The one watch item is the same as
everywhere: buybacks at ~52x earnings are value-neutral-to-destructive, so management's preference
for specials over aggressive repurchase at these levels is the *right* instinct. Run `mgmt-review`
before sizing.

## 5. Valuation — the crux

All figures via the tools. Market cap in $M; ~444.8M diluted shares; per-share = total DCF value ÷ shares.

| Item | Command | Result |
|---|---|---|
| Market cap | `market-cap --price 945 --shares 444.8e6` | **$420,336M** (≈ reported ~$426B, within ~1.4% ✓) |
| Owner earnings | `owner-earnings --ni 8099 --da 2300 --maint-capex 3500 --wc-change 0` | **~$6,899M** (vs. reported FCF ~$7.8B — same ballpark ✓) |
| Implied growth @ r=10% (FCF $7.8B) | `reverse-dcf --price 419911 --cf 7800 --discount 0.10 --years 10 --terminal 0.03` | **≈ 20.5% / yr for 10 yrs** |
| Implied growth @ r=10% (OE $6.9B) | `reverse-dcf --price 419911 --cf 6900 --discount 0.10 --years 10 --terminal 0.03` | **≈ 22.2% / yr** |
| DCF @ 8% growth | `dcf --cf 7800 --growth 0.08 --discount 0.10 --years 10 --terminal 0.03` | $166.1B → **$374/sh** |
| DCF @ 10% growth | `dcf --cf 7800 --growth 0.10 ...` | $192.8B → **$433/sh** |
| DCF @ 12% growth | `dcf --cf 7800 --growth 0.12 ...` | $223.7B → **$503/sh** |
| DCF @ 15% growth (generous) | `dcf --cf 7800 --growth 0.15 ...` | $279.4B → **$628/sh** |
| MOS vs $628 (most generous) | `mos --intrinsic 628 --price 945` | **-50%** |
| MOS vs $503 (12% base) | `mos --intrinsic 503 --price 945` | **-88%** |

**Read:** at $945 the stock trades at **~52x EPS** and a **~1.9% free-cash-flow yield**. The
reverse-DCF says the price already bakes in **~20% annual FCF growth for a decade** at a 10%
discount — for a mature, ~3.8%-margin retailer growing high-single-digit sales, that is a heroic
embedded assumption, not upside. Run the DCF forward at *defensible* growth (8–15%) and the
business is worth **$374–$628/share**. The current quote sits **above the top of that range**, so
on the framework's own arithmetic there is **no margin of safety — the gap is roughly -50% even
against the most generous case.** This is the NVDA situation in a different costume: a genuinely
wonderful business whose price has run far ahead of any conservative estimate of value.

## 6. Bear case (inversion)
What must go wrong for a *permanent* loss of capital from $945 — note most of the risk is in the
**multiple**, not the franchise:
- **Multiple de-rating.** The dominant risk. A drift from ~52x toward a still-premium ~30x is a
  ~40% drawdown with sales, members, and renewals all perfectly intact. You can be 100% right on
  the business and still lose meaningfully.
- **Growth math hits the wall.** ~20% FCF growth for 10 years requires the international box count
  to keep compounding *and* repeated fee hikes *and* margin/e-comm leverage — all at once. Any
  shortfall un-justifies the price.
- **Renewal/fee fatigue.** The thesis is the ~90% renewal annuity. A consumer downturn, a
  fee-hike too far, or a credible value competitor that nicks retention attacks the profit engine
  directly.
- **Reinvestment runway shortens.** A mature US, slower unit growth, or club-format saturation
  caps the long-duration compounding the terminal value assumes.
None of these is imminent — the business is firing on all cylinders — but each attacks the ~20%
growth the *price* assumes. Recommend a `red-team` pass before committing capital.

## 7. Thesis tripwires (for `thesis-tracker`)
- [ ] **Worldwide renewal rate below ~89%** for two consecutive quarters (annuity cracking)
- [ ] **Comparable-sales (ex-fuel/FX) below ~3%** for two quarters (the demand flywheel slowing)
- [ ] **Membership fee income growth below ~6%** absent a fee hike (member or pricing power fade)
- [ ] **Net debt/EBITDA rising above ~1x** or buybacks executed aggressively at >50x earnings
- [ ] Price falls below **~$630** (implied growth back to ≤15%) → **re-rate toward BUY**; below
      **~$500** is a fat pitch

---

### How to read this verdict
The framework working exactly as designed: Costco is a wide-moat, ~90%-renewal, net-cash,
high-ROIC compounder run by people who protect the moat — *and* the disciplined answer is still
**not a buy at $945**, because the price offers no margin of safety and embeds a decade of ~20%
FCF growth. **Hold if you own it; wait if you don't**, with pre-committed levels (~$630 / ~$500)
where the math swings back to the buyer. The C-grade quality score is an artifact of a generic
margin model meeting a deliberately low-margin business — the real business is A-class. None of
that changes the decision: a wonderful company is not the same as a wonderful investment, and the
gap between them is price.

---

## Sources
- Price / market cap / shares (as of 2026-06-24/29): [MacroTrends — COST market cap](https://www.macrotrends.net/stocks/charts/COST/costco/market-cap),
  [MacroTrends — COST price history](https://www.macrotrends.net/stocks/charts/COST/costco/stock-price-history),
  [public.com — COST market cap](https://public.com/stocks/cost/market-cap)
- FY2025 results (net sales, membership fees, net income, EPS): [Costco IR — Q4 & FY2025 results](https://investor.costco.com/news/news-details/2025/Costco-Wholesale-Corporation-Reports-Fourth-Quarter-and-Fiscal-Year-2025-Operating-Results/default.aspx),
  [GlobeNewswire — FY2025 results press release](https://www.globenewswire.com/news-release/2025/09/25/3156696/0/en/costco-wholesale-corporation-reports-fourth-quarter-and-fiscal-year-2025-operating-results.html),
  [Nasdaq — Costco membership income growth](https://www.nasdaq.com/articles/costcos-membership-income-growth-reinforces-recurring-revenues)
- Operating income / cash flow / capex / FCF: [stock-analysis-on.net — COST cash flow statement](https://www.stock-analysis-on.net/NASDAQ/Company/Costco-Wholesale-Corp/Financial-Statement/Statement-of-Cash-Flows),
  [StockTitan — COST financials](https://www.stocktitan.net/financials/COST/)
- Membership renewal rate / paid members: [24/7 Wall St. — renewal metric](https://247wallst.com/investing/2026/02/03/nine-out-of-ten-costco-members-renew-inside-the-metric-that-powers-a-14b-profit-engine/),
  [Supermarket News — Q4 renewal rate](https://www.supermarketnews.com/grocery-trends-data/costco-s-q4-member-renewal-rate-slows-and-is-expected-to-continue-to-decline)
- Balance sheet (cash / debt) and special dividend history: [StockTitan — COST financials](https://www.stocktitan.net/financials/COST/),
  [Costco IR](https://investor.costco.com/)
