#!/bin/sh
# Adds sync-toolkit.sh to ~/.claude/settings.json as a SessionStart hook, so
# every new or resumed Claude Code session first brings the toolkit checkout
# up to date with origin/main. Safe to run again: it adds the hook once.
set -e

SETTINGS="$HOME/.claude/settings.json"
HOOK="${DAVIDS_TOOLS:-$HOME/Projects/davids-tools}/hooks/sync-toolkit.sh"

command -v jq >/dev/null || { echo "jq is missing; add the hook by hand (see README.md, Install)."; exit 1; }
[ -f "$SETTINGS" ] || echo '{}' > "$SETTINGS"

if jq -e '[.hooks.SessionStart[]?.hooks[]?.command // empty] | any(test("sync-toolkit\\.sh"))' "$SETTINGS" >/dev/null; then
  echo "The toolkit sync hook is already in $SETTINGS."
  exit 0
fi

tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
jq --arg cmd "$HOOK" '.hooks.SessionStart += [{
  "matcher": "startup|resume",
  "hooks": [{"type": "command", "command": $cmd, "timeout": 20}]
}]' "$SETTINGS" > "$tmp"
cat "$tmp" > "$SETTINGS"   # keeps a symlinked settings file a symlink
echo "Added the toolkit sync hook to $SETTINGS; new sessions pick it up."
