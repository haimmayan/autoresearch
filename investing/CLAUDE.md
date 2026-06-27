# Compounder — AI value-investing research org

This directory is a self-contained research organization you run with Claude. The idea is the
same one behind the parent `autoresearch` repo: you don't write the analysis by hand, you
**program an org of AI agents with Markdown "skills."** Here the domain is value investing
instead of LLM training.

> One analyst + Claude = one buy-side research team.

## Read this first
`investing/philosophy.md` is the shared brain — five pillars (circle of competence, moat,
margin of safety, owner earnings, inversion) and the house rules every skill obeys. The most
important rule: **conclude, don't hedge.** Output a decision with a price and the reasoning,
never a both-sides essay.

## How to drive it
Name a skill and a company. Examples:
- "Run **deep-dive** on Costco."
- "Convene the **research-team** on ASML."
- "**funnel** this watchlist of 40 names down to a shortlist."
- "**thesis-tracker**: are any of my open theses breached this quarter?"

If the skills are installed as Claude Code skills (see `README.md` → Install), you can invoke
them as `/deep-dive`, `/research-team`, etc. Otherwise just point Claude at the SKILL.md file.

## The 16 skills

**Deep research**
- `deep-dive` — full single-analyst analysis → verdict + value range + tripwires.
- `research-team` — four investor personas (Buffett/Munger/Graham/Duan) argue, then synthesize.
- `mgmt-review` — management quality & capital-allocation grade.

**Earnings**
- `earnings-review` — one quarterly print vs. the standing thesis → HOLD/ADD/TRIM/EXIT.
- `earnings-team` — bull/bear/quant/owner panel reacts to a print.

**Screening**
- `industry-map` — value chain, profit pool, five forces → where to even look.
- `funnel` — a universe → staged quality/moat/valuation gates → shortlist.
- `quality-screen` — score & rank a list on business quality (+ Benford forensic flag).
- `valuation-check` — fast "what's priced in?" sanity check on one name.

**Portfolio**
- `portfolio-review` — the whole book: concentration, hidden correlation, opportunity cost.
- `thesis-tracker` — monitor open theses against their tripwires.
- `position-sizing` — conviction + downside → a sane, capped position size.
- `news-pulse` — triage headlines: signal, noise, or tripwire?

**Thinking tools**
- `mental-models` — Munger's latticework applied to a decision.
- `financial-data` — offline data-hygiene backbone (normalize, reconcile, ratios, Benford).
- `red-team` — adversarial disconfirmation: try to kill the thesis.

## The tools (offline, exact, tested)
`investing/tools/` is pure-Python, standard-library only — no network, no third-party deps.
Money uses `Decimal` so valuations never drift on float noise. Call them via:
```
python3 -m investing.tools.cli <subcommand> ...
```
Subcommands: `market-cap`, `ev`, `owner-earnings`, `dcf`, `reverse-dcf`, `mos`, `graham`,
`quality`, `benford`. Tests: `python3 investing/tests/test_tools.py`.

## Conventions
- Reports land in `investing/reports/`, theses in `investing/theses/` (git-ignored by default;
  this is your private book). Templates live in `investing/templates/`.
- Every figure in a report is produced by a tool call or cited to a filing. No eyeballed math.

## Not investment advice
This framework is a research aid and a demonstration of the program-an-org idea. It does not
fetch live market data, it can be wrong, and nothing it produces is a recommendation to buy or
sell any security. Do your own work; size for the chance you're mistaken.
