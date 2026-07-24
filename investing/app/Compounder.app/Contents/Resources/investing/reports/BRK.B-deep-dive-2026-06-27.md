# Berkshire Hathaway Inc. (BRK.B) — Investment Research

*Analyst: deep-dive · Date: 2026-06-27 · Price at analysis: $498.66*

> Produced with the Compounder `deep-dive` skill. Business facts are sourced to Berkshire's
> FY2025 annual report / 8-K, the Q1 2026 release, and market data as of 2026-06-29 (see Sources).
> Every dollar/valuation figure was computed with the offline `investing/tools/` CLI so the math is
> exact and checkable. Note: Berkshire's **GAAP net income is distorted by mark-to-market swings on
> its ~$274B equity portfolio** (a 2018 accounting rule Buffett repeatedly warns against reading as
> performance). This report underwrites **operating earnings** and a **two-column / sum-of-the-parts**
> value, which is how the business should be valued. **Not investment advice.**

---

## Verdict

```
VERDICT: HOLD if owned · PASS for new capital (fairly valued; revisit on a ~10-15% pullback or a clear buyback signal)
Conviction: medium-high
Intrinsic value (conservative): $478 – $519 per share
Current price: $498.66   →   Margin of safety: ≈ 0% (-4% vs. the low end, +4% vs. base)
One-line reason: A fortress conglomerate trading at ~1.50x book and ~24x operating earnings — right
  on top of a sum-of-the-parts value (~$300/sh of investments + ~$180/sh of capitalized operating
  businesses). It is a wonderful, durable business at a fair-to-full price, not a bargain.
Key risk that would break the thesis: the post-Buffett transition under Greg Abel — capital
  allocation discipline (the real engine) is now an unproven hand on a $397B cash pile.
What I'd need to see to change my mind: BUY near ~$420-$450 (a >1.3x book entry), OR evidence Abel
  is deploying the cash hoard into acquisitions/buybacks at returns that beat the T-bills it now sits in.
```

---

## 1. Circle of competence
Mostly **inside the circle — with one honest caveat.** Berkshire is two understandable things stacked:
(1) a collection of cash-generative wholly-owned operating businesses (insurance, the BNSF railroad,
Berkshire Hathaway Energy, plus dozens of manufacturing/service/retail units), and (2) a large
marketable-equity and T-bill portfolio. Both are valuable in ways you can count. What is genuinely
*hard* to underwrite is the thing that made Berkshire Berkshire: **jockey-dependent capital
allocation.** For 60 years the compounding came from one person's deployment decisions. As of
**Jan 1, 2026 that person (Buffett) is no longer CEO** *(fact)*. We can value the assets; we are
underwriting a **new allocator** on the most important variable. Proceed, with that front of mind.

## 2. Business model
Berkshire collects insurance premiums, holds the **float** (policyholder money it invests before
claims are paid) at a near-zero or negative cost, and compounds it alongside retained earnings from
wholly-owned operating businesses and a concentrated equity portfolio.
- *(Fact, FY2025)* **Operating earnings $44.49B**, down ~6% from $47.44B in 2024 — softer insurance
  underwriting and investment income. GAAP **net earnings $66.97B** (down from $88.99B), depressed by
  lower investment gains and equity impairments; this figure is noise, not signal.
- *(Fact, FY2025)* **Insurance float ≈ $176B** (up ~$5B YoY); full-year insurance **combined ratio 87.1%**
  — i.e., underwriting was *profitable* (you got paid to hold the float).
- *(Fact, FY2025)* **Cash & U.S. Treasury bills $373.3B** at year-end; **$397B** by Q1 2026 — a record,
  and the central fact of the thesis.
- *(Fact, FY2025)* Segment color: insurance-underwriting **$7.26B**, insurance investment income **$12.51B**,
  **BNSF** net earnings **$5.47B** (op earnings +7.8%), Berkshire Hathaway Energy up slightly; equity
  portfolio **~$274B** (Apple, American Express, Bank of America, Coca-Cola, Chevron — top 5 ≈ 70%).
- *(Opinion)* The real product is **disciplined capital allocation funded by zero-cost float** — a money
  machine whose output depends on the operator.

## 3. Moat — **wide at the structural level**, narrower per-unit

| Source | Grade | Evidence |
|---|---|---|
| Intangibles | **Wide** | The "Berkshire" brand — the seller-of-choice for family businesses wanting a permanent home; GEICO brand; AAA-grade balance sheet |
| Switching costs | Narrow | Per operating unit, modest; insurance is somewhat sticky |
| Network effects | None–Narrow | Not a network business; some scale-of-reputation deal flow |
| Cost advantage | **Wide** | **Zero/negative-cost float (~$176B)** + lowest-cost-of-capital balance sheet in corporate America; BNSF/BHE have efficient-scale moats |
| Efficient scale | **Wide** (railroad/utility) | BNSF is one of a handful of Western Class-I railroads; BHE's regulated utilities are natural monopolies |

Proof in the numbers: the moat shows up as **durable underwriting profit** (combined ratio <100 across
cycles), a float that **grows for free**, and a fortress balance sheet that lets Berkshire buy when
others can't. What it does *not* show up as is a single eye-popping ROIC — a $1T conglomerate sitting
on $397B of T-bills *structurally* earns a modest blended return on equity (~9-10%). That is the honest
trade-off of the model: unmatched durability and optionality, in exchange for diluted returns on capital.

## 4. Financial quality
```
python3 -m investing.tools.cli quality --json '{"roic":"0.10","gross_margin":"0.30","net_margin":"0.12","revenue_cagr_5y":"0.08","debt_to_equity":"0.20","interest_coverage":"15","fcf_positive_years":5}'
→ score: 54  grade: C
```
**The score is a feature, not a bug — and must be read with judgment.** The `quality` tool rewards
capital-light, high-ROIC compounders (NVDA scored 100/A on the same rubric). Berkshire is the opposite
*by design*: a diversified, capital-intensive holding company deliberately carrying a vast low-yielding
cash buffer, which mathematically caps ROIC and margins. The C grade reflects the **model**, not
weakness. On the metrics that actually matter for *this* business — balance-sheet strength (effectively
unkillable), cash generation (positive every year for decades), and float quality (underwriting-profitable)
— Berkshire is **A-grade**. Do not force the conglomerate into the compounder rubric; read it honestly.

## 5. Management & capital allocation — **the whole ballgame, and it just changed hands**
*(Fact)* **Warren Buffett stepped down as CEO; Greg Abel took over Jan 1, 2026.** Buffett remains
Chairman. *(Fact)* Berkshire did **zero buybacks in 2025** (down from ~$3B in 2024, ~$9B in 2023) —
Buffett's discipline: repurchase only well below intrinsic value, a bar the stock didn't clear.
*(Fact)* Under **Abel, Berkshire resumed share repurchases in early 2026** — the first since 2024 — and
Abel personally bought Berkshire stock, framed as a confidence signal.

*(Opinion, well-supported)* This is the crux of the entire thesis. Berkshire's 60-year record is a
*capital-allocation* record, not an operating one. The assets will keep earning; the question is what the
new allocator does with **$397B of dry powder** and the daily decision of buyback-vs-acquire-vs-hold.
Early evidence is *encouraging but thin*: resuming buybacks and inside buying suggests Abel will act on
value rather than hoard indefinitely. But one quarter is not a track record. The watch item is whether
Abel earns more than the ~4-5% the T-bills pay — anything less is value-destructive optionality.
*(Opinion)* Insider alignment and candor remain strong; the culture and decentralized structure are the
most durable assets and the least likely to break quickly.

## 6. Valuation — the crux (Berkshire is valued by parts and by book, not by one DCF)

All figures via the tools (~2.157B Class-B-equivalent shares = 1,437,903 Class-A × 1,500):

| Item | Command | Result |
|---|---|---|
| Market cap | `market-cap --price 498.66 --shares 2.156854e9` | **$1,075.5B** (= reported ~$1.076T ✓) |
| Book value / B-share | $717.4B equity ÷ 2.157B sh | **$332.62** |
| **Price-to-book** | 498.66 ÷ 332.62 | **1.50x** (vs. ~1.0-1.1x where Buffett historically bought) |
| Price / operating earnings | 498.66 ÷ (44.49B/2.157B) | **~24.2x** |
| **Two-column — investments/sh** | (cash $373.3B + equities $274B) ÷ 2.157B | **~$300/sh** ($311 using Q1 cash) |
| **Two-column — operating biz/sh** | op earnings ex-investment-income ($31.98B) × 12-15x | **~$178-$222/sh** |
| **Sum-of-the-parts IV (low)** | YE cash + ops @ 12x | **≈ $478/sh** |
| **Sum-of-the-parts IV (base)** | Q1 cash + ops @ 14x | **≈ $519/sh** |
| MOS vs $478 (low) | `mos --intrinsic 478 --price 498.66` | **-4%** |
| MOS vs $519 (base) | `mos --intrinsic 519 --price 498.66` | **+4%** |
| Reverse-DCF (look-through ~$51B, r=9%) | `reverse-dcf --price 1075.5 --cf 51 --discount 0.09 --years 10` | **implies only ~6.3%/yr growth** |

**Read:** the right lens here is **two-column** (Buffett's own: investments per share *plus* the
capitalized earning power of the operating businesses) and **price-to-book**, not a single DCF — a
DCF on a holding company double-counts the marketable securities and mis-frames a balance-sheet
machine as a cash-flow stream. By that lens, Berkshire is worth **~$478-$519/share**: roughly **$300
of investments** you can mark today plus **~$180-$220 of operating businesses** capitalized at a sane
12-15x. The **$498.66 quote sits squarely inside that range** — about fair value, **no margin of
safety**. The cross-checks agree: **1.50x book** is full (Buffett's buyback bar was nearer 1.1-1.2x),
**24x operating earnings** is not cheap for ~mid-single-digit growth, and the **reverse-DCF demands
only ~6% look-through growth** — undemanding, which is what keeps this a HOLD rather than a SELL. You
are paying a fair price for a fortress; you are not being handed a discount.

## 7. Bear case (inversion)
What must go wrong for a *permanent* loss of capital from $498.66:
- **Succession failure.** Abel mis-allocates the $397B — overpays for a large acquisition, or lets cash
  rot at sub-inflation real returns for years. The premium-to-book the market grants Berkshire is a
  *Buffett-trust* premium; it can compress toward 1.2x book (~$400) if confidence in the allocator fades.
- **The cash drag becomes structural.** $397B earning ~4-5% pre-tax is a permanent anchor on returns
  if it is never deployed; a multi-year "do-nothing" drifts Berkshire toward a closed-end bond fund.
- **Insurance shock.** A mega-catastrophe (or reserve deficiency) hits underwriting and float; the 87.1%
  combined ratio is a good-year figure, not a guarantee.
- **Portfolio concentration.** ~70% of equities in five names (Apple-heavy); a de-rating of mega-cap
  tech marks down Column 1 directly.
- **Conglomerate/cyclical exposure.** BNSF (volume-flat, profitability flagged by Abel himself as needing
  improvement) and BHE (wildfire liabilities) are real, capital-hungry, cyclical businesses.
None implies *catastrophe* — the balance sheet makes permanent impairment unlikely — but each attacks
either the operating earnings or the **premium to book** the price assumes. The downside here is dead
money / mild de-rating, not a zero. That asymmetry is precisely why it's a HOLD, not a PASS-with-prejudice.

## 8. Thesis tripwires (for `thesis-tracker`)
- [ ] **Abel makes a large acquisition** — judge price/return discipline; a value-destructive deal is exit-worthy
- [ ] **Cash & T-bills stay >$350B with no buybacks/deals for >12 months** (capital sitting idle = structural drag)
- [ ] **Price-to-book falls below ~1.3x (~$430)** → re-rate toward **BUY** (margin of safety appears)
- [ ] **Insurance combined ratio >100%** for a full year (underwriting moat eroding / float turns costly)
- [ ] **Buybacks resume aggressively near/above ~1.6x book** (Abel abandoning Buffett's price discipline)

---

### How to read this verdict
This is the framework working as intended. Berkshire is a wide-moat, fortress-balance-sheet, honestly-run
machine — and the disciplined answer is **HOLD if you own it, wait if you don't**, because at 1.50x book
and ~24x operating earnings the price sits right on top of a $478-$519 sum-of-the-parts value. There is no
discount to buy. The one variable that can move this from "fairly-valued bond-proxy" to "compounder again"
is **Greg Abel's capital allocation** — and that is now the entire thesis. A wonderful company is not the
same thing as a wonderful investment; here they are about equal, and the gap you'd want — the margin of
safety — isn't on offer at $498.66.

---

## Sources
- Price / market cap / shares (2026-06-29): [Yahoo Finance — BRK-B](https://finance.yahoo.com/quote/BRK-B/),
  [Macrotrends — BRK.B market cap](https://www.macrotrends.net/stocks/charts/BRK.B/berkshire-hathaway/market-cap),
  [companiesmarketcap — BRK shares outstanding](https://companiesmarketcap.com/berkshire-hathaway/shares-outstanding/),
  [public.com — BRK.B market cap](https://public.com/stocks/brk.b/market-cap)
- FY2025 results (operating/net earnings, float, cash, combined ratio):
  [CNBC — Berkshire Q4/FY2025 earnings](https://www.cnbc.com/2026/02/28/berkshire-hathaway-brka-q4-2025-earnings.html),
  [Insurance Business — 2025 operating earnings / float $176B](https://www.insurancebusinessmag.com/us/news/breaking-news/berkshire-hathaways-2025-operating-earnings-slip-as-float-climbs-to-176-billion-566943.aspx),
  [Agency Checklists — combined ratio 87.1%](https://agencychecklists.com/2026/03/02/berkshire-reports-lower-2025-operating-earnings-insurance-combined-ratio-at-87-1-80260/),
  [Berkshire 2025 Annual Report (PDF)](https://www.berkshirehathaway.com/2025ar/2025ar.pdf)
- Shareholders' equity / book value:
  [Dr. David Kass — 2025 annual report highlights](https://blog.umd.edu/davidkass/2026/02/28/6-highlights-of-berkshire-hathaways-2025-annual-report/)
- Q1 2026 (cash $397B, BVPS, Abel's first quarter):
  [Forbes — Q1 2026 as Greg Abel takes the wheel](https://www.forbes.com/sites/bill_stone/2026/05/10/berkshire-hathaway-q1-2026-earnings-as-greg-abel-takes-the-wheel/),
  [Investing.com — Q1 profit +18%, cash near $400B](https://www.investing.com/news/earnings/berkshire-hathaway-posts-18-jump-in-q1-profit-as-cash-pile-nears-400-billion-4654772),
  [CNN — record cash in Abel's first quarter](https://www.cnn.com/2026/05/02/business/berkshire-hathaway-earnings-buffett)
- BNSF / segment detail:
  [Railway Age — BNSF 2025 revenue/volume](https://www.railwayage.com/freight/class-i/for-bnsf-2025-revenue-volume-flat/),
  [Trains.com — Abel: BNSF must improve profitability](https://www.trains.com/pro/freight/class-i/new-berkshire-ceo-bnsf-needs-to-improve-its-profitability/)
- Equity portfolio / top holdings:
  [Seeking Alpha — Berkshire portfolio Q4 2025](https://seekingalpha.com/article/4871863-tracking-warren-buffetts-berkshire-hathaway-portfolio-q4-2025-update)
- Buybacks (none in 2025; resumed 2026 under Abel):
  [NAI 500 — Berkshire resumes buybacks](https://nai500.com/blog/2026/03/berkshire-hathaway-resumes-buybacks-for-first-time-since-2024-signaling-confidence-to-investors/),
  [US News — Abel buys Berkshire stock, buybacks resume](https://money.usnews.com/investing/news/articles/2026-03-05/berkshire-hathaway-resumes-stock-buybacks-ceo-abel-says-they-help-create-value)
