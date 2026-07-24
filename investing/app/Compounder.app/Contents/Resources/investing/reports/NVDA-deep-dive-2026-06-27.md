# NVIDIA Corporation (NVDA) — Investment Research

*Analyst: deep-dive · Date: 2026-06-27 · Price at analysis: $192.71*

> Produced with the Compounder `deep-dive` skill. Business facts are sourced to NVIDIA's
> FY2026 results and market data as of 2026-06-26 (see Sources). Every dollar/valuation figure
> was computed with the offline `investing/tools/` CLI so the math is exact and checkable.
> **Not investment advice.**

---

## Verdict

```
VERDICT: HOLD if owned · PASS for new capital (watchlist — buy on a real pullback)
Conviction: medium
Intrinsic value (conservative): $120 – $173 per share
Current price: $192.71   →   Margin of safety: negative (≈ -11% even vs. the generous case)
One-line reason: A genuinely wonderful, fortress-quality business — but at a $4.72T market cap
  the price already demands ~20% annual free-cash-flow growth for a decade. Quality is not the
  question; price is. There is no margin of safety here.
Key risk that would break the thesis: AI-capex digestion + hyperscaler custom silicon (TPU,
  Trainium, MTIA) erode either the ~70% gross margin or the growth runway the price requires.
What I'd need to see to change my mind: a price near $120–$150 (implied growth back to a
  defensible mid-teens), OR durable evidence the data-center reinvestment runway extends well
  beyond a decade at >20%.
```

---

## 1. Circle of competence
Understandable at the business level: NVIDIA designs the dominant accelerated-computing
platform (GPUs + the CUDA software stack + networking) and sells it into AI data-center
build-outs. The *demand* is harder to underwrite than the *business* — forecasting AI capex a
decade out is genuinely difficult. **Inside the circle on the business; humble on the demand
curve.** Proceed, with that caveat front of mind.

## 2. Business model
NVIDIA sells accelerated-computing systems — GPUs, full server platforms (Blackwell/Rubin-class),
and networking — overwhelmingly to data-center customers building AI infrastructure.
- *(Fact, FY2026)* Revenue **$215.9B**, up **65%** YoY; net income **$117.0B**; GAAP gross
  margin **71.1%**; diluted EPS ≈ **$4.78**.
- *(Fact, FY2026)* Operating cash flow **$102.7B**, capex **$6.0B**, **free cash flow $96.6B** —
  an extraordinarily capital-light cash machine (FCF ≈ 45% of revenue).
- *(Estimate)* Data center is now the overwhelming majority of revenue; a handful of hyperscale
  customers drive a large share of it.
- *(Opinion)* The real product is the **CUDA ecosystem lock-in**, not any single chip.

## 3. Moat — **wide**, and it shows in the numbers

| Source | Grade | Evidence |
|---|---|---|
| Intangibles | **Wide** | CUDA + libraries; the de-facto AI software standard, 15+ yrs of investment |
| Switching costs | **Wide** | Code, tooling, and talent are written against CUDA; re-porting is costly/risky |
| Network effects | **Wide** | More developers → more CUDA software → more reason to buy NVIDIA |
| Cost advantage | Narrow | Scale and TSMC priority allocation, but not a structural low-cost producer |
| Efficient scale | Narrow | Leading-edge accelerators are a near-winner-take-most market today |

Proof in the numbers: **71% gross margin**, **~50%+ ROIC** (capital-light; NOPAT dwarfs invested
capital), and FCF margins in the mid-40s. A moat that throws off these economics is real. The
open question is *durability*, not existence.

## 3a. Financial quality
```
python3 -m investing.tools.cli quality --json '{"roic":"0.50","gross_margin":"0.711","net_margin":"0.542","revenue_cagr_5y":"0.60","debt_to_equity":"0.12","interest_coverage":"100","fcf_positive_years":5}'
→ score: 100  grade: A
```
A perfect quality score: best-in-class returns on capital, ~71% gross / ~54% net margins,
explosive multi-year growth, a net-cash balance sheet, and relentless cash generation. By the
*business-quality* lens, NVIDIA is about as good as public markets offer.

## 4. Management & capital allocation
*(Opinion, well-supported)* Founder-led (Jensen Huang) with a strong multi-decade execution
record; product cadence (annual data-center architecture) is brutal on competitors. Capital
allocation is shareholder-friendly: large buybacks and a token dividend, funded entirely from
internal cash, with a **net-cash** balance sheet *(estimate: total debt ~$8–10B against far
larger cash and marketable securities)*. The watch item is buyback **price discipline** —
repurchasing near all-time highs is value-neutral-to-destructive. Run `mgmt-review` before
sizing.

## 5. Valuation — the crux

All figures via the tools (market cap in $B; ~24.5B diluted shares):

| Item | Command | Result |
|---|---|---|
| Market cap | `market-cap --price 192.71 --shares 24.5e9` | **$4,721B** (= reported $4.72T, within 0.03% ✓) |
| Owner earnings ≈ FCF | reported FCF / cross-check `owner-earnings` | **~$96.6B** ($95B cross-check ✓) |
| Implied growth @ r=10% | `reverse-dcf --price 4720 --cf 96.6 --discount 0.10 --years 10` | **≈ 19.9% / yr for 10 yrs** |
| Implied growth @ r=12% | `reverse-dcf --price 4720 --cf 96.6 --discount 0.12 --years 10` | **≈ 24.2% / yr** |
| DCF @ 15% growth | `dcf --cf 96.6 --growth 0.15 --discount 0.11 --years 10 --terminal 0.03` | $2,952B → **$120/sh** |
| DCF @ 20% growth | `dcf --cf 96.6 --growth 0.20 --discount 0.11 --years 10 --terminal 0.03` | $4,233B → **$173/sh** |
| DCF @ 25% growth | `dcf --cf 96.6 --growth 0.25 --discount 0.11 --years 10 --terminal 0.03` | $6,046B → **$247/sh** |
| MOS vs $173 (generous) | `mos --intrinsic 173 --price 192.71` | **-11%** |

**Read:** today's price requires you to underwrite **~20% annual FCF growth for a decade** and a
healthy terminal value. That is not absurd in an AI-capex supercycle — but it is the *base case
priced in*, not upside. A conservative-to-moderate set of assumptions (15–20% growth) values the
business at **$120–$173/share**, *below* the $192.71 quote. By the framework's discipline, there
is **no margin of safety** at this price: you are paying full freight for continued hypergrowth.

## 6. Bear case (inversion)
What must go wrong for a permanent loss of capital from $192.71:
- **AI-capex digestion.** Hyperscaler spending is cyclical; a pause/air-pocket after a historic
  build-out hits the most cyclical, highest-margin revenue line first.
- **Customer concentration → custom silicon.** The same hyperscalers funding the boom are
  building their own accelerators (Google TPU, Amazon Trainium, Meta MTIA). Even partial in-housing
  caps NVIDIA's unit growth and pricing.
- **Margin normalization.** 71% gross margin is a peak-cycle figure; competition (AMD), supply
  normalization, or mix shift could compress it — and the valuation has little room for that.
- **Geopolitics.** China export controls and supply-chain concentration at TSMC are real tail
  risks.
None is imminent given current demand, but each attacks the ~20% growth the price *assumes*.
Recommend a `red-team` pass before committing capital.

## 7. Thesis tripwires (for `thesis-tracker`)
- [ ] Two consecutive quarters of **flat/declining data-center revenue** (capex digestion underway)
- [ ] **Gross margin below ~65%** for two quarters (pricing power / competition eroding)
- [ ] A top hyperscaler publicly **shifting material AI training volume to in-house silicon**
- [ ] Price falls below **~$150** (implied growth back to mid-teens) → **re-rate toward BUY**
- [ ] Buybacks executed **aggressively at/near highs** (capital-allocation discipline slips)

---

### How to read this verdict
This is the framework working as intended: NVIDIA is a 100/A-quality, wide-moat, founder-led cash
machine — *and* the disciplined answer is still **not a buy at $192.71**, because the price offers
no margin of safety and bakes in a decade of ~20% growth. The decision is to **hold if you own it,
wait if you don't**, with pre-committed levels ($150 / $120) where the risk/reward swings back in
the buyer's favor. A wonderful company is not the same thing as a wonderful investment; the gap
between them is price.

---

## Sources
- Price / market cap / shares (2026-06-26): [Yahoo Finance — NVDA](https://finance.yahoo.com/quote/NVDA/),
  [Macrotrends](https://www.macrotrends.net/stocks/charts/NVDA/nvidia/stock-price-history),
  [public.com market cap](https://public.com/stocks/nvda/market-cap)
- FY2026 results (revenue, net income, margins): [NVIDIA Newsroom — FY2026 results](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-fourth-quarter-and-fiscal-2026),
  [Yahoo Finance coverage](https://finance.yahoo.com/news/nvidia-posts-record-215-billion-102845670.html)
- Cash flow / FCF: [Macrotrends — NVDA Free Cash Flow](https://www.macrotrends.net/stocks/charts/NVDA/nvidia/free-cash-flow),
  [StockTitan — NVDA financials](https://www.stocktitan.net/financials/NVDA/)
