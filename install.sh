#!/bin/sh
set -eu
case "${1:-codex}" in
  codex) root="${CODEX_HOME:-$HOME/.codex}/skills" ;;
  claude) root="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills" ;;
  *) echo 'Usage: sh install.sh [codex|claude]' >&2; exit 2 ;;
esac
src=$(CDPATH='' cd "$(dirname "$0")/skills/patchpilot" && pwd)
dst="$root/patchpilot"
mkdir -p "$root"
if [ -e "$dst" ] || [ -L "$dst" ]; then
  if [ -d "$dst" ] && diff -qr "$src" "$dst" >/dev/null; then
    echo "Already installed at $dst"
    exit 0
  fi
  echo "Existing installation left unchanged. Back it up outside $root before retrying." >&2
  exit 1
fi
mkdir "$dst"
cp -R "$src/." "$dst/"
echo "Installed at $dst. Start a new session in the target repository."
