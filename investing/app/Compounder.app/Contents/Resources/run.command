#!/bin/bash
# Self-contained Compounder launcher. Everything it needs lives inside this app
# bundle (Contents/Resources/investing), so the app works no matter where you put
# it — Desktop, Applications, anywhere. Press Ctrl-C to stop.
DIR="$(cd "$(dirname "$0")" && pwd)"     # .../Contents/Resources
cd "$DIR" || exit 1

PY="$(command -v python3 || true)"
if [ -z "$PY" ]; then
  echo "Python 3 is required but was not found."
  echo "Install Apple's command-line tools with:   xcode-select --install"
  echo "Then launch Compounder again."
  echo "Press Return to close."; read -r _
  exit 1
fi

export PYTHONPATH="$DIR"
echo "Starting the Compounder dashboard…"
exec "$PY" -m investing.app.dashboard
