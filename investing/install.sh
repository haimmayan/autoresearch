#!/usr/bin/env bash
# Expose the Compounder skills to Claude Code by symlinking them into the repo-root
# .claude/skills/ directory (where Claude Code auto-discovers project skills). This keeps
# the framework self-contained under investing/ while making the skills invocable as
# /deep-dive, /research-team, etc.
#
# Usage:
#   bash investing/install.sh           # install (symlink) all skills
#   bash investing/install.sh --copy    # copy instead of symlink
#   bash investing/install.sh --uninstall
#
# Re-running is safe (idempotent).

set -euo pipefail

# Resolve the repo root as the parent of this script's directory.
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
SRC="$SCRIPT_DIR/skills"
DEST="$REPO_ROOT/.claude/skills"

mode="symlink"
[ "${1:-}" = "--copy" ] && mode="copy"

if [ "${1:-}" = "--uninstall" ]; then
  for d in "$SRC"/*/; do
    name="$(basename "$d")"
    target="$DEST/$name"
    if [ -L "$target" ] || [ -e "$target" ]; then
      rm -rf "$target"
      echo "removed $target"
    fi
  done
  exit 0
fi

mkdir -p "$DEST"
count=0
for d in "$SRC"/*/; do
  [ -f "$d/SKILL.md" ] || continue
  name="$(basename "$d")"
  target="$DEST/$name"
  rm -rf "$target"
  if [ "$mode" = "copy" ]; then
    cp -R "$d" "$target"
  else
    ln -s "$d" "$target"
  fi
  count=$((count + 1))
done

echo "installed $count skills into $DEST ($mode)"
echo "Restart Claude Code (or reload skills) and try: /deep-dive <company>"
