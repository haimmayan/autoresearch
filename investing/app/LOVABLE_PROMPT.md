# Lovable build prompt — "Compounder"

Paste everything in the box below into Lovable as your first message. Then iterate
("make the tables prettier", "add a chart", etc.). The **Formulas** section is the important
part — it makes the financial math come out correct.

---

Build a polished, single-page web app called **Compounder** — an offline-feeling
value-investing research dashboard. No login, no backend required (store any user-created
reports in the browser with localStorage). Tech: React + Tailwind. Mobile-responsive. Support
light and dark mode (respect the OS setting, with a manual toggle).

## Concept
"An AI value-investing research org, in one dashboard." It does two things: (1) lets you read
formatted research reports, and (2) runs a set of exact valuation calculators. Tagline in the
header: *"disciplined value-investing research · runs in your browser."*

## Branding & design
- Name: **Compounder**. Logo: a rounded square with a small ascending bar chart, emerald
  gradient, the tallest bar gold. Use it as the favicon too.
- Colors: primary emerald gradient from deep green `#0B5E3E` to `#10B981`; gold accent `#F2C14E`
  for the single most important highlight; neutral backgrounds. Clean, calm, "fintech but not
  flashy." Rounded cards (radius ~14px), soft borders, subtle hover lift.
- Typography: system UI font. Generous line height. Tables are first-class citizens — style them
  cleanly (header row shaded, 1px borders, comfortable padding, horizontal scroll on mobile).
- A top header bar with the logo + name, and a sticky nav with tabs: **Reports**,
  **Valuation tools**, **New report**, **About**.
- A persistent small footer: "Runs in your browser · not investment advice."

## Page 1 — Reports
- A responsive grid of report cards. Each card: title, a small category badge
  (e.g. "deep-dive", "vehicles", "red-team"), and the filename/date.
- Clicking a card opens a clean reader view that renders the report's Markdown (headings, tables,
  bold, code blocks, blockquotes, links) with the styling above.
- Seed it with these 7 example reports (create realistic Markdown placeholder content in the same
  structure — a verdict block at top, then sections for circle of competence, business model,
  moat table, quality, valuation table, bear case, tripwires):
  1. "NVIDIA — deep dive" (deep-dive) — verdict HOLD/PASS, no margin of safety at a high price.
  2. "Berkshire Hathaway — deep dive" (deep-dive) — roughly fairly valued.
  3. "Alphabet — deep dive" (deep-dive) — HOLD/PASS, wide moat, full price.
  4. "Costco — deep dive" (deep-dive) — PASS, wonderful business, brutal price.
  5. "Copper — investment vehicles" (vehicles) — compares ETFs/producers/royalty.
  6. "Uranium — investment vehicles" (vehicles) — physical trust vs producers vs ETFs.
  7. "Uranium — red-team" (red-team) — adversarial bear case, thesis fails as a buy-now call.
- Every report reader shows a standard "verdict block" styled as a highlighted callout at the top:
  VERDICT, Conviction, Intrinsic value range, Current price, Margin of safety, one-line reason,
  key risk, what would change the view.

## Page 2 — Valuation tools
A grid of calculator cards. Each card = a small form + a Compute button that shows the result
inline (no page reload). All money math must be precise — use a decimal-safe approach (e.g. round
to sensible precision; avoid float display noise). **Percent inputs are decimals: 0.08 means 8%.**
Cards (with their inputs and the formula in the Formulas section):
1. **Market cap** — inputs: price per share, shares outstanding. Output: market cap (also shown
   with thousands separators).
2. **Owner earnings** — inputs: net income, D&A, maintenance capex, Δ working capital.
3. **DCF value** — inputs: base cash flow, growth, discount rate, years, terminal growth.
4. **Reverse DCF** — inputs: price (or market cap), base cash flow, discount, years, terminal.
   Output: the annual growth the price implies (this is the headline "what's priced in?" tool).
5. **Margin of safety** — inputs: intrinsic value, price. Output: a percentage (green if positive,
   red if negative).
6. **Graham number** — inputs: EPS, book value per share.
7. **Quality score** — inputs: ROIC, gross margin, net margin, 5y revenue CAGR, debt/equity,
   interest coverage, positive-FCF years (0–5). Output: score 0–100, a letter grade, and a
   breakdown bar for each component.
8. **Benford screen** — input: a textarea of numbers (space/comma/newline separated). Output: the
   MAD statistic and a plain-English assessment. Also render a small bar chart comparing the
   observed first-digit distribution vs. the Benford expected distribution.

## Page 3 — New report (report builder)
A form that turns numbers into a saved report. Inputs: company name, ticker, current price,
diluted shares, (optional reported market cap for a sanity check), base annual owner earnings /
free cash flow, low & base growth rates, discount rate, years, terminal growth, and the optional
quality metrics from the Quality tool. On submit:
- Compute market cap (and flag if it differs from the reported figure by >5%).
- Compute a DCF intrinsic-value range (low & base growth) and convert to per-share values.
- Compute the reverse-DCF implied growth at the current price.
- Compute margin of safety vs. the low-end intrinsic value.
- Compute the quality score if metrics were given.
- Derive an objective **valuation signal**: if price ≤ low IV → "Discount to conservative value";
  else if price ≤ base IV → "Within fair-value range"; else → "Above conservative value — no
  margin of safety."
- Assemble a Markdown report (verdict block with the computed numbers + a valuation table +
  clearly-marked "TODO" placeholders for the qualitative judgment sections), save it to
  localStorage, add it to the Reports grid, and open it in the reader. Add an "Export as .md"
  button.
- Be explicit in the UI that this builds a *computed worksheet*, not a finished analysis — the
  judgment (moat, management, final BUY/HOLD) is left to the analyst.

## Page 4 — About
Short explainer: Compounder is a value-investing research dashboard; the math is exact, the
judgments that feed it are not; nothing here is investment advice; everything runs in the browser.
Include this quote as a styled blockquote: "Buy a few wonderful businesses you understand, well
below what they are conservatively worth, and mostly do nothing."

## Tone & guardrails
Decisive, senior-analyst voice. Every report ends in a clear verdict, never both-sides mush.
Show a small "Not investment advice" disclaimer on the tools and report-builder pages.

## Formulas (implement exactly)
- **Market cap** = price × shares.
- **Enterprise value** = market cap + total debt + minority interest + preferred − cash.
- **Owner earnings** = net income + D&A − maintenance capex − Δ working capital (a rising working
  capital consumes cash, so subtract it) + other non-cash.
- **Two-stage DCF**: require discount rate r > terminal growth tg. For t = 1..N:
  CF_t = CF0 × (1+g)^t;  PV = Σ_{t=1..N} CF_t / (1+r)^t  +  TerminalValue / (1+r)^N,
  where TerminalValue = CF_N × (1+tg) / (r − tg). Default terminal growth 0.025.
- **Reverse DCF**: numerically solve for the growth g that makes the DCF value equal the given
  price (bisection between g = −0.5 and g = 1.0, ~100 iterations).
- **Margin of safety** = (intrinsic − price) / intrinsic. Positive = buying at a discount.
- **Graham number** = sqrt(22.5 × EPS × BVPS); return 0 if EPS ≤ 0 or BVPS ≤ 0.
- **Quality score** (0–100), sum of capped components (missing input = 0 for that component):
  - ROIC (max 30): ≥0.08→8, ≥0.12→16, ≥0.15→24, ≥0.20→30 (award the highest threshold cleared).
  - Gross margin (max 20): ≥0.30→6, ≥0.45→13, ≥0.60→20.
  - Net margin (max 15): ≥0.05→5, ≥0.10→10, ≥0.20→15.
  - Revenue 5y CAGR (max 15): ≥0.03→5, ≥0.08→10, ≥0.15→15.
  - Balance sheet from debt/equity (max 10): ≤0.3→10, ≤0.7→7, ≤1.5→3, else 0.
  - Interest coverage (max 5): ≥3→2, ≥6→4, ≥12→5.
  - Positive-FCF years out of 5 (max 5): ≥3→2, ≥4→4, ≥5→5.
  - Grade: ≥80 A, ≥65 B, ≥50 C, ≥35 D, else F.
- **Benford**: expected proportion of leading digit d (1..9) = log10(1 + 1/d). For each number
  take the leading significant digit (ignore sign, zeros, non-finite). MAD = average over digits
  1–9 of |observed proportion − expected proportion|. Assessment: needs ≥50 values to be
  meaningful; then MAD <0.006 "close conformity", <0.012 "acceptable", <0.015 "marginal — worth a
  second look", else "nonconformity — investigate."

Start by scaffolding the four pages, the nav, the theme, and the Reports + Valuation tools pages
with the seed content. Then add the New report builder.
