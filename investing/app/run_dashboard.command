#!/bin/bash
# Compounder offline dashboard — double-click me (or launch Compounder.app).
# Runs a local web app on 127.0.0.1 and opens it in your browser. Nothing leaves
# your machine. Press Ctrl-C in this window to stop.
DIR="$(cd "$(dirname "$0")" && pwd)"     # investing/app
REPO="$(cd "$DIR/../.." && pwd)"          # repo root
cd "$REPO" || { echo "Could not find the repo root."; exit 1; }

PY="$(command -v python3 || true)"
if [ -z "$PY" ]; then
  echo "Python 3 is required but was not found."
  echo "Install Apple's command-line tools with:   xcode-select --install"
  echo "Then double-click this file again."
  echo "Press Return to close."; read -r _
  exit 1
fi

exec "$PY" -m investing.app.dashboard
