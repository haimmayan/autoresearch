# Compounder

**An AI value-investing research org you run with Claude.**
*One analyst + Claude = one buy-side research team.*

Compounder is a set of Markdown "skills" plus a handful of exact, offline financial tools that
turn Claude into a disciplined value-investing research team. It is built in the spirit of the
parent [`autoresearch`](../README.md) project: you don't hand-write the analysis, you
**program an org of AI agents with Markdown.** Here the domain is investing instead of LLM
training.

The design is inspired by frameworks like [ai-berkshire](https://github.com/xbtlin/ai-berkshire)
but is an independent, from-scratch implementation with its own philosophy, skills, and tooling.

> ⚠️ **Not investment advice.** This is a research aid and a demonstration. It does not fetch
> live market data, it can be wrong, and nothing it produces is a recommendation to buy or sell
> any security.

## What makes it different from "ask the chatbot"

1. **It concludes.** The cardinal rule (see [`philosophy.md`](philosophy.md)) is *conclude,
   don't hedge.* Every research skill ends in a decision — BUY / HOLD / SELL / PASS / TOO HARD
   — with a price range and the single most important reason.
2. **The math is exact.** All money runs through `Decimal`-based tools in `tools/`, so a wrong
   market cap or a float-drifted DCF can't quietly poison a thesis. There's even a Benford's-Law
   forensic screen.
3. **It argues with itself.** `research-team` runs four investor personas in parallel; `red-team`
   exists purely to kill your thesis before your capital does.
4. **Theses are falsifiable.** Every BUY ships with tripwires that `thesis-tracker` monitors.

## The 16 skills

| Category | Skills |
|---|---|
| **Deep research** | `deep-dive`, `research-team`, `mgmt-review` |
| **Earnings** | `earnings-review`, `earnings-team` |
| **Screening** | `industry-map`, `funnel`, `quality-screen`, `valuation-check` |
| **Portfolio** | `portfolio-review`, `thesis-tracker`, `position-sizing`, `news-pulse` |
| **Thinking tools** | `mental-models`, `financial-data`, `red-team` |

See [`CLAUDE.md`](CLAUDE.md) for one-line descriptions and how the org fits together.

## Quick start

```bash
# 1. Run the tool tests (no dependencies — pure standard library)
python3 investing/tests/test_tools.py

# 2. Try the tools directly
python3 -m investing.tools.cli market-cap --price 150 --shares 1e9
python3 -m investing.tools.cli reverse-dcf --price 12000 --cf 1000 --discount 0.10 --years 10
python3 -m investing.tools.cli quality --json '{"roic":"0.2","gross_margin":"0.6","net_margin":"0.2","fcf_positive_years":5}'
```

Then point Claude at a skill:

> "Run **deep-dive** on Costco."
> "Convene the **research-team** on ASML."
> "**funnel** this watchlist down to a shortlist."

### Desktop app (macOS)

Want a clickable, fully-offline dashboard to read the reports and run the valuation tools?
Double-click `investing/app/Compounder.app` (or `investing/app/run_dashboard.command`). It opens
a local web app at `http://127.0.0.1:8765` — no AI, no network, standard-library Python only.
See [`app/README.md`](app/README.md) for the "add to Dock/Desktop" steps.

### Install as Claude Code skills (optional)

To invoke the skills as `/deep-dive`, `/research-team`, etc., symlink them into the repo's
`.claude/skills/`:

```bash
bash investing/install.sh            # symlink all 16 skills
bash investing/install.sh --copy     # or copy instead of symlink
bash investing/install.sh --uninstall
```

The canonical source always stays under `investing/skills/`; install just exposes it to Claude
Code's skill discovery.

## Layout

```
investing/
├── philosophy.md         # the shared brain: five pillars + house rules
├── CLAUDE.md             # org router: which skill, when
├── install.sh           # expose skills to Claude Code (.claude/skills)
├── skills/<name>/SKILL.md   # 16 skills (+ AUTHORING.md spec)
├── tools/               # offline, Decimal-exact financial tools + CLI
│   ├── market_cap.py  ratios.py  valuation.py  quality.py  benford.py  cli.py
├── templates/           # research-report, thesis, earnings-note
├── examples/            # a worked end-to-end report
└── tests/test_tools.py  # 23 stdlib unittests
```

## Tools at a glance

| Command | What it computes |
|---|---|
| `market-cap` / `ev` | Decimal market cap & enterprise value (+ sanity check vs reported) |
| `owner-earnings` | Buffett owner earnings |
| `dcf` / `reverse-dcf` | two-stage DCF value / the growth the price already implies |
| `mos` | margin of safety |
| `graham` | Graham number (deep-value rail) |
| `quality` | transparent 0–100 business-quality score with breakdown |
| `benford` | Benford's-Law first-digit anomaly screen (forensic flag) |

All pure standard-library Python — no network, no third-party packages.

## License

MIT (same as the parent repo).
