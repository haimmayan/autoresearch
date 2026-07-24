# Copper — How to Own It (Vehicle Deep-Dive)

*Analyst: deep-dive (vehicle-comparison variant) · Date: 2026-06-27 · Copper spot ≈ $14,000/t (LME)*

> A follow-on to the "AI/data-center electrification → structural copper deficit" thesis. That
> thesis is about the *commodity*; this report is about the *wrapper*. The question here is not
> "is copper going up" — it's "given copper is already near a record, which vehicle gives the
> best risk-adjusted exposure over ~24 months for a US investor." Every market-cap figure was
> computed with the offline `investing/tools/` CLI and reconciled to reported figures. Facts,
> estimates, and opinions are labeled. **Not investment advice.**

---

## Recommendation (conclude, don't hedge)

```
BEST VEHICLE BY INVESTOR PROFILE
Lowest-risk direct exposure ...... CPER (physical/futures ETF) — commodity only, no company/
                                   jurisdiction risk. Accept ~a few % / yr of roll drag as the toll.
Best quality producer ............ SCCO (Southern Copper) — bottom-of-the-cost-curve (net cash
                                   cost ≈ $0/lb), longest reserves, quality score A (85). Pay up
                                   for it; governance (Grupo México control) is the catch.
Best US-levered producer ......... FCX (Freeport-McMoRan) — largest listed copper producer, big
                                   US asset base = a direct COMEX-tariff-premium winner. Lower
                                   quality (C, 58), Grasberg/Indonesia risk. Higher beta.
Most asymmetric upside ........... COPX or ICOP (miner ETF) for diversified operating leverage;
                                   IVN (Ivanhoe) for single-name torque if you accept DRC risk.
Best "royalty" (cost-inflation-proof) There is no clean large-cap copper royalty. Closest proxies:
                                   TFPM (Gunnison royalty+stream) and SAND (Chapada stream) — but
                                   copper is a small % of each. Honest verdict: the royalty model
                                   is superior, the copper-specific product barely exists yet.
```

**One-line house call:** For a US investor who believes the deficit thesis but respects that
~$14k copper already prices a lot in — **barbell CPER (clean commodity beta, no operating
leverage to the downside) with SCCO (best-in-class producer for the upside torque and a 2%+
dividend while you wait).** Use COPX/ICOP if you'd rather not pick a single miner. Avoid paying
for "copper royalty" exposure that isn't really there.

---

## 1. The backdrop — what is already priced in

*(Fact)* LME 3-month copper hit a record **$14,527.50/t in January 2026** and has traded around
**$14,000/t** through mid-2026, on simultaneous supply disruptions (Peru, Indonesia, Chile) plus
AI-data-center, EV and grid demand. *(Fact)* 2026 refined-market deficit estimates: **ICSG ~150kt,
J.P. Morgan ~330kt.** *(Fact / opinion)* **Goldman Sachs expects prices to *decline somewhat* from
record highs** into late 2026 — i.e., the sell-side already treats today's tape as rich.

**Priced-in read (this framework's margin-of-safety analog):** at a record price, the *commodity*
offers little margin of safety — you are underwriting that the structural deficit is real and
*durable*, not just a disruption spike. The miners' equities, by contrast, are **not** all at
records (FCX is below its June ATH; the group's multiples embed mid-cycle, not spot, copper). So
the interesting margin-of-safety question shifts from "is copper cheap" (no) to "do miner equities
discount spot copper, or a lower normalized price" (mostly the latter — which is where the
opportunity, and the trap, both live).

**The tariff overlay (US-specific, matters for vehicle choice):** *(Fact)* The Section 232 copper
review reports by **June 30, 2026**; any duty is phased — **15% (Jan 2027) → 30% (Jan 2028)**.
Front-running has pushed the **COMEX premium to >30% over LME (>$500/t)** and **COMEX inventory to
~650kt**. Implication: vehicles with **US-located production and US-priced sales (FCX)** capture the
COMEX premium; **LME-referenced futures (CPER tracks a US/COMEX-style index — check basis)** and
ex-US miners do not. This is a real, near-term, US-investor-specific edge for domestic producers.

---

## 2. Vehicle-type comparison

| Vehicle type | Example ticker(s) | What you actually own | Operating leverage | Key structural risk | Cost/drag | Dividend |
|---|---|---|---|---|---|---|
| Physical/futures ETF | **CPER** | Rolling COMEX copper futures | ~1.0x spot (none) | **Contango roll drag**; tracking error | ER ~0.80–0.88% + roll | none |
| Miner-equity ETF (equal-wt) | **COPX** | 46 global copper miners | ~2–3x spot (basket) | Company/jurisdiction (diversified) | ER 0.65% | small |
| Miner-equity ETF (cap-wt) | **ICOP** | 61 miners, majors-heavy | ~2x spot (majors dilute) | Diversified miners incl. non-pure | ER 0.47% | small |
| Large-cap producer | **FCX, SCCO** | One miner | 2–4x spot (up *and* down) | Single-asset / country / cost | none (you pay a mgmt team) | FCX ~1%, SCCO ~2.2% |
| Diversified major | **BHP, RIO, TECK** | Copper + iron ore/other | <1–1.5x copper (diluted) | Copper is a *minority* of earnings | none | 3–5% |
| Developer / junior | IVN, HBM, etc. | Ramp/greenfield optionality | 3–6x spot | Execution, funding, permitting | none | none |
| Royalty / streaming | WPM, FNV, TFPM, SAND | % of revenue/production | ~1–2x, **no cost inflation** | Precious-metal-dominated; thin Cu | none | 1–2% |

*(Opinion)* The table's punchline: **operating leverage cuts both ways.** A miner up 3x on a copper
rally is down ~3x on a copper break *and* carries strike/permit/grade risk the metal itself does
not. Physical (CPER) is the only line with no company risk; royalties are the only line immune to
**cost inflation** — the single biggest silent killer of miner margins in a high-price, high-capex
cycle.

---

## 3. Per-vehicle analysis

### 3.1 CPER — United States Copper Index Fund (lowest-risk direct exposure)
*(Fact)* Futures-based ETF, expense ratio reported **0.80–0.88%** across sources. Uses a **dynamic
roll** methodology explicitly designed to *minimize contango and seek backwardation* rather than
mechanically roll front-month.
- **Why it's the "clean" exposure:** ~1:1 to copper, **zero company/jurisdiction/cost risk.** No
  strike at a mine ruins your year.
- **The structural headwind — contango/roll drag:** *(Fact/estimate)* futures ETFs must
  continuously sell expiring contracts and buy later-dated ones. When the curve is in **contango**
  (later months pricier), each roll **sells low, buys high → a persistent negative drag** that
  compounds and makes CPER lag spot over multi-year holds. In **backwardation** the roll *adds*
  yield. *(Opinion)* CPER's dynamic roll softens but does not eliminate this; over 24 months assume
  a **low-single-digit %/yr** structural bleed vs. spot unless the curve stays backwardated. Note
  also CPER references a **US/COMEX-style** benchmark, so it partly *captures* the tariff premium —
  a plus vs. LME-based products, but it means you're also long "tariff happens."
- **Verdict:** The right tool if your view is purely "copper the metal, held cleanly." Accept the
  roll toll as the price of shedding all company risk.

### 3.2 COPX — Global X Copper Miners ETF (best diversified miner basket)
*(Fact)* ER **0.65%**, AUM **~$7.2B** (largest copper ETF), **46 holdings**, roughly equal-weighted.
Top holdings ~5% each: **KGHM 5.18%, Teck 5.18%, Antofagasta 5.17%, BHP 5.11%, Hudbay 5.01%, FCX
~5.06%.**
- *(Opinion)* Equal-weighting tilts toward **mid-caps and purer copper names** → **higher beta to
  copper** than a cap-weighted product, at the cost of more single-name/jurisdiction noise.
- **Verdict:** Best one-ticket way to own the *operating leverage* of the whole industry without
  stock-picking. This is the "most asymmetric, still diversified" choice.

### 3.3 ICOP — iShares Copper and Metals Mining ETF (cheapest, majors-heavy)
*(Fact)* ER **0.47%** (cheapest of the group), **61 holdings**, cap-weighted. Top: **Anglo American
9.12%, BHP 8.82%, Grupo México 7.88%, FCX 7.49%, Teck 5.93%.**
- *(Opinion)* Cap-weighting pulls in **diversified majors** (Anglo, BHP) whose earnings are *not*
  mostly copper → **lower pure-copper beta** than COPX, but cheaper and steadier.
- *(Note)* A newer entrant, **Sprott Copper Miners ETF (COPP)**, also exists for a purer small/mid
  tilt — smaller and less liquid; mentioned for completeness, not verified in depth here.
- **Verdict:** Pick ICOP over COPX if you want lower fees + lower volatility; COPX if you want more
  copper torque.

### 3.4 FCX — Freeport-McMoRan (best US-levered producer)
- *(Fact)* World's largest publicly traded copper producer. **2026 unit net cash cost guided
  ~$1.90/lb.** All-time-high **$72.28 on 2026-06-17**; since pulled back. Q2 FCF **$962M**.
- **Market cap (verified):** `market-cap --price 63 --shares 1.44e9` → **$90.72B** (reconciles to
  reported ~$90.3B ✓). At the June ATH ($72) → ~$100.8B.
- **Quality (estimated inputs, labeled):**
  `quality --json '{"roic":"0.13","gross_margin":"0.36","net_margin":"0.15","revenue_cagr_5y":"0.11","debt_to_equity":"0.35","interest_coverage":"10","fcf_positive_years":5}'`
  → **score 58, grade C.** A mid-cost, cyclical, capital-intensive miner — *not* a compounder by
  quality, and the score says so.
- **Moat/quality read:** Cost advantage **narrow** (mid-curve, not low); *(Fact)* big **US asset
  base** (Morenci, Bagdad, Safford) = the cleanest listed **beneficiary of the COMEX tariff
  premium.** *(Opinion)* Offsetting risk: **Grasberg (Indonesia)** is a huge, politically exposed
  single asset (resource nationalism, permitting). Balance sheet is fine, not fortress.
- **What's priced in:** *(Opinion)* FCX below its ATH trades closer to **mid-cycle** than spot
  copper — so it is the miner where the equity has *not* fully chased the metal. That's the setup
  for asymmetric upside **if** the deficit holds, and the operating-leverage trapdoor if it doesn't.
- **Verdict:** The US investor's producer of choice for tariff-premium capture and liquidity;
  own it for exposure, not quality.

### 3.5 SCCO — Southern Copper (best quality producer)
- *(Fact)* **Record Q2 2026**: sales +41% to $4.3B, net income +72%. *(Fact)* **6M26 operating cash
  cost net of by-products = −$0.03/lb** (down 104% YoY as by-product credits surged) — i.e.,
  effectively **bottom-of-the-cost-curve, near-zero cash cost.** *(Fact)* **Industry-leading
  reserves**; forward dividend yield **~2.25%** ($1.10/qtr declared).
- **Market cap (verified):** `market-cap --price 188 --shares 766e6` → **$144.0B** (reconciles to
  reported $143.95B ✓).
- **Quality (estimated inputs, labeled):**
  `quality --json '{"roic":"0.26","gross_margin":"0.55","net_margin":"0.30","revenue_cagr_5y":"0.12","debt_to_equity":"0.55","interest_coverage":"15","fcf_positive_years":5}'`
  → **score 85, grade A.** The rare miner that scores like a quality business: high ROIC, fat
  margins, long reserves.
- **Moat/quality read:** **Cost advantage wide** (lowest-cost, longest-life reserves = a genuine
  resource moat). Jurisdiction: **Peru + Mexico** — better than DRC/Indonesia but not the US;
  Peruvian community/permitting risk (Tía María) is live. *(Opinion — key catch)* **Governance:**
  Grupo México control means **minority holders ride shotgun**; capital allocation serves the
  parent. Label that a real, permanent risk, not a footnote.
- **What's priced in:** *(Opinion)* SCCO at ~$144B and a record price is the **most fully-valued**
  of the producers — you are paying up for quality with **little margin of safety.** Justifiable
  for a holder who wants the best asset base and a dividend; not a bargain.
- **Verdict:** Best producer by quality. Own for the asset, accept the governance discount and the
  full price.

### 3.6 Diversified majors — BHP / RIO / TECK / Antofagasta / Ivanhoe
- **BHP, Rio Tinto:** *(Fact)* RIO's copper profit ~**$7.4B in 2025** and **85% of exploration
  spend now goes to copper** — but copper is still a **minority** of group earnings (iron ore
  dominates). *(Opinion)* You get 3–5% dividends and diluted copper beta; **wrong vehicle if copper
  is the thesis** — too much iron-ore/aluminum ballast.
- **Antofagasta (LSE):** *(Opinion)* the purest large-cap copper major (Chile), but London-listed —
  ADR/FX friction for a US investor; already richly valued.
- **Teck:** post-coal-spinoff, cleaner copper story; a top-5 holding in both ETFs.
- **Ivanhoe (IVN) — the asymmetric single name:** *(Fact)* Kamoa-Kakula (DRC), **2026 guidance
  290–330kt**, rising to **380–420kt in 2027**; Ivanhoe attributable ~**39.6%.** *(Opinion)* Tier-1,
  low-cost, *growing* production = the highest-torque large-ish name — but **DRC jurisdiction risk**
  (power, logistics, political) is the reason it's cheap. For the "most asymmetric" sleeve only.

### 3.7 Royalty / streaming — structurally superior model, thin copper product
**Why royalty beats miners on cost-inflation risk (the framework point):** *(Fact/opinion)* a
royalty/stream owner takes a **fixed % of revenue or metal** for an up-front payment. When the
cycle drives **opex and capex inflation** (labor, diesel, reagents, sustaining capital) — exactly
what a high-price copper boom causes — the **miner's margin compresses; the royalty holder's does
not.** Royalties also get **exploration/expansion upside for free** and carry no mine-building
capital risk. In an inflationary supercycle this is the highest-quality *form* of exposure.

**The problem: there is no clean, large copper royalty.** The big names are precious-metals houses:
- **Wheaton (WPM):** *(Fact)* copper shows up only as a **by-product** (Salobo is a gold stream on a
  copper mine); 2026 pivoted *further* into silver (Antamina $4.3B silver stream). Not copper.
- **Franco-Nevada (FNV):** *(Fact)* **~90% precious metals**; base-metals/energy ~10%. Cobre Panamá
  copper stream exists but the mine has been **idled/uncertain**. Not a copper vehicle.
- **Triple Flag (TFPM):** *(Fact)* has an actual **copper royalty+stream (Gunnison, Arizona;
  3.0% GRR added Mar-2026)** — but copper was only **~$2.9M of $129.2M Q2 revenue (~2%).**
- **Sandstorm (SAND):** *(Fact)* **Chapada copper stream (4.2%, stepping down over time)**; ~30%
  base-metals overall — the **most copper-weighted** of the majors, still minority.
- *(Note)* Dedicated copper-royalty vehicles (e.g., **Horizon Copper**) exist but are small and
  illiquid — not suitable as a core US-investor holding.
- **Verdict:** *(Opinion, don't hedge)* The royalty *model* is the best answer to cost-inflation
  risk, but **the copper-specific product is not built yet.** Buying WPM/FNV "for copper" is buying
  gold. If you want the royalty *quality* with a copper tilt, **TFPM or SAND** are the only honest
  choices — and even they are minority-copper. **Do not overpay for copper royalty exposure that
  isn't there.**

---

## 4. What's priced in / kill risks (inversion)

What must go wrong for a permanent loss of capital in each wrapper:

- **Demand air-pocket (all vehicles):** A **China property/industrial** relapse or **global
  recession** cuts copper demand; the deficit narrative flips to surplus. Copper is deeply
  cyclical — at a record price the **downside is not symmetric with the upside.** Miners fall
  hardest (operating leverage); CPER falls ~1:1; royalties fall less (no cost leverage).
- **Deficit was a disruption, not structural (all):** If Peru/Chile/Indonesia supply normalizes,
  spot mean-reverts toward incentive price and the "record" evaporates. *(Opinion)* This is the
  core "priced-in" risk — you're paying record prices for a thesis that assumes the tightness is
  *durable*.
- **Contango (CPER specifically):** A persistently contangoed curve **bleeds CPER** vs. spot even
  if copper is flat-to-up. The single biggest reason not to hold a futures ETF for 24 months.
- **Tariff resolution (US vehicles):** *(Fact)* Section 232 reports **June 30, 2026.** A **softer-
  than-expected** ruling collapses the >30% COMEX premium — a headwind to **FCX** and to CPER's
  COMEX basis. A **harder** ruling is a tailwind to US producers but a demand-destruction risk.
  Either way, **binary event risk in the window this report is written.**
- **Company/jurisdiction (single miners):** Grasberg (FCX/Indonesia), Grupo México control (SCCO),
  DRC (IVN), a single strike/landslide/permit — idiosyncratic risks the **metal and the ETFs
  diversify away** but a single name concentrates.
- **You're paying full freight (SCCO, and copper spot):** At records, **margin of safety is thin.**
  The framework's discipline says: size for the chance the deficit is less structural than the
  bulls claim.

**Tripwires (for `thesis-tracker`):**
- [ ] LME copper closes **below ~$11,000/t** for a month (deficit thesis cracking) → trim miners first
- [ ] ICSG/JPM flip 2027 to a **surplus** forecast → exit operating-leverage (miners) before physical
- [ ] Copper curve **contango persists >6 months** → rotate CPER into miners or physical proxy
- [ ] Section 232 ruling **softer than 15%** → cut FCX tariff-premium premium in the thesis
- [ ] SCCO capital allocation **visibly favors Grupo México** over minorities → downgrade quality

---

## 5. How to read this

*(Opinion)* The metal is at a record and Goldman already sees it easing — so the honest framework
answer is **not "back up the truck on copper."** It's: (1) if you want copper cleanly, **CPER**,
and pay the roll toll to avoid company risk; (2) if you want the upside torque, take it through
**SCCO** (best asset, pay up, mind the governance) or the **COPX/ICOP** basket rather than betting a
single geology; (3) **FCX** is the US-tariff-premium play with real single-asset risk and only
C-grade quality; (4) the **royalty** model is the best cost-inflation hedge in a boom, but **the
copper-specific royalty barely exists** — don't buy gold miners and call it copper. Conclude with
tickers, not mush: **CPER + SCCO core, COPX/ICOP for diversification, IVN for the asymmetric
sleeve, TFPM/SAND if you insist on a royalty tilt.**

---

## Sources
- Copper price / deficit: [Goldman Sachs — prices to decline from record highs](https://www.goldmansachs.com/insights/articles/copper-prices-forecast-to-decline-from-record-highs-in-2026), [roic.ai — copper hits $14,000 LME](https://www.roic.ai/news/copper-hits-14000-a-ton-on-lme-nearing-all-time-high-05-12-2026), [FinancialContent — deficit ~330kt, >$14,500](https://markets.financialcontent.com/stocks/article/marketminute-2026-3-23-the-copper-perfect-storm-prices-breach-14500-as-global-deficit-deepens-to-330000-tonnes), [MiningVisuals — 2026 deficit forecasts](https://www.miningvisuals.com/post/copper-market-balance-a-look-at-2026-deficit-forecasts)
- Tariff / Section 232 / COMEX premium: [TradingKey — Section 232 finalized June 30, COMEX 650kt](https://www.tradingkey.com/analysis/commodities/metal/261993589-copper-inp-comex-lme-tin-tradingkey), [SMM/metal.com — what June 30 means](https://news.metal.com/newscontent/103977267-smm-analysis-section-232-copper-investigation-what-june-30-could-mean-for-global-copper-markets), [Discovery Alert — refined imports, COMEX/LME](https://discoveryalert.com.au/us-copper-tariffs-refined-imports-comex-lme-2026-stockpile/)
- CPER: [USCF Investments — CPER fund page](https://www.uscfinvestments.com/cper), [etfdb — CPER](https://etfdb.com/etf/CPER/), [TradingSim — best copper ETFs 2026](https://www.tradingsim.com/blog/what-are-the-best-copper-etfs)
- COPX: [Global X — COPX fund page](https://www.globalxetfs.com/funds/copx), [stockanalysis — COPX holdings](https://stockanalysis.com/etf/copx/holdings/), [etfdb — COPX](https://etfdb.com/etf/COPX/)
- ICOP / COPP: [iShares — ICOP fund page](https://www.ishares.com/us/products/332280/ishares-copper-and-metals-mining-etf/), [stockanalysis — ICOP holdings](https://stockanalysis.com/etf/icop/holdings/), [stockanalysis — COPP (Sprott) holdings](https://stockanalysis.com/etf/copp/holdings/)
- FCX: [stockanalysis — FCX overview](https://stockanalysis.com/stocks/fcx/), [public.com — FCX market cap](https://public.com/stocks/fcx/market-cap), [companiesmarketcap — FCX shares outstanding](https://companiesmarketcap.com/freeport-mcmoran/shares-outstanding/), [Seeking Alpha — Q2 2026 numbers](https://seekingalpha.com/article/4924888-freeport-mcmoran-a-global-copper-bull-market-presses-on-solid-q2-numbers)
- SCCO: [WallStreetZen — SCCO quote/mcap](https://www.wallstreetzen.com/stocks/us/nyse/scco), [Minichart — record Q2 2026 results](https://www.minichart.com.sg/2026/07/22/southern-copper-reports-record-q2-2026-results-net-income-soars-71-tia-maria-project-advances-and-dividend-boosts-shareholder-value/), [MarketBeat — SCCO dividend](https://www.marketbeat.com/stocks/NYSE/SCCO/dividend/), [Bloomberg — negative cash costs on by-products](https://www.bloomberg.com/news/articles/2026-05-01/copper-costs-turn-negative-for-southern-scco-vale-vale-as-byproducts-soar)
- Majors / Ivanhoe: [Rio Tinto — leans on copper](https://www.mining.com/rio-tinto-leans-on-copper-to-defend-growth/), [Ivanhoe — Kamoa-Kakula 2026/2027 guidance](https://www.ivanhoemines.com/news-stories/news-release/ivanhoe-mines-announces-kamoa-kakula-copper-production-guidance-for-2026-and-2027-as-recovery-plan-advances/)
- Royalty/streaming: [Wheaton — record Q1 2026 / Antamina silver stream](https://www.prnewswire.com/news-releases/wheaton-precious-metals-announces-record-revenue-earnings-and-cash-flow-for-the-first-quarter-of-2026-302766193.html), [Franco-Nevada — record Q1 2026, ~90% precious](https://www.prnewswire.com/news-releases/franco-nevada-reports-record-q1-2026-results-302770055.html), [Triple Flag — Gunnison copper royalty, Q2 copper ~$2.9M](https://www.stocktitan.net/sec-filings/TFPM/6-k-triple-flag-precious-metals-corp-current-report-foreign-issuer-38ffd9a29972.html), [Sandstorm — Chapada copper stream / Antamina](https://www.newswire.ca/news-releases/sandstorm-gold-royalties-completes-antamina-transaction-with-horizon-copper-and-provides-asset-updates-812551949.html)

*Market caps computed with `python3 -m investing.tools.cli market-cap`; quality scores with
`... quality`. Quality-score inputs for FCX and SCCO are **estimates** (labeled), not filings.*
