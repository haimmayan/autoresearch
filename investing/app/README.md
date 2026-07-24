# Compounder desktop app (macOS)

A double-clickable, **fully offline** dashboard for the Compounder framework. It renders the
research reports and runs the valuation tools (market cap, DCF, reverse-DCF, quality, Benford)
in your browser. No AI, no network, no dependencies beyond the Python 3 that ships with macOS.

![what it does] It opens a small local web app at `http://127.0.0.1:8765` — everything runs on
your own machine.

## Install (2 minutes)

1. **Get the repo onto your Mac** (once):
   ```bash
   git clone https://github.com/haimmayan/autoresearch.git
   cd autoresearch
   git checkout claude/ai-berkshire-3fpe7w
   ```
   (Or if you already have it: `git pull`.)

2. **Put it wherever you like.** `Compounder.app` is **fully self-contained** — it carries the
   tools and reports inside the bundle, so you can **drag it to your Desktop, into Applications,
   or onto the Dock**. It no longer needs to stay inside the repo.

3. **Launch it.** Double-click `Compounder.app` (in `investing/app/`, or wherever you moved it).
   - A Terminal window opens showing the address, and your browser opens the dashboard.
   - First time only: if macOS says *"unidentified developer"*, **right-click `Compounder.app` → Open → Open**. (This only happens if you downloaded a ZIP; a `git clone` won't trip it.)

The custom icon is already built in (`Contents/Resources/AppIcon.icns`) — no setup needed.

> **Self-contained snapshot:** the app bundles a copy of the reports as of download time. The
> canonical, always-current framework lives in the repo; re-download to refresh the app's copy.

## Using it
- **Reports** tab — click any report to read it, nicely formatted.
- **Valuation tools** tab — fill a form, hit *Compute*. Percentages are decimals (`0.08` = 8%).
- **To stop:** press **Ctrl-C** in the Terminal window, or just close it.

## Requirements
- macOS with **Python 3** (preinstalled on modern macOS). If it's missing, the launcher tells
  you to run `xcode-select --install`, then try again.

## Prefer no app bundle?
Just double-click **`run_dashboard.command`** in `investing/app/` — same dashboard, plain script.

## How it's wired (for the curious)
- `Compounder.app/Contents/MacOS/Compounder` — tiny launcher; opens Terminal running the script below.
- `run_dashboard.command` — `cd`s to the repo root and runs `python3 -m investing.app.dashboard`.
- `dashboard.py` — the local web server (Python standard library only).
- `make_icon.py` — regenerates `AppIcon.icns` in pure Python (run it if you want to restyle the icon).

Not investment advice.
