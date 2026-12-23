#!/bin/sh
# Adds sync-toolkit.sh to ~/.claude/settings.json as a SessionStart hook, so
# every new or resumed Claude Code session first brings the toolkit checkout
# up to date with origin/main. Safe to run again: it adds the hook once.
# "install.sh duet" adds a second one for when the "Claude Duet" setting is On:
# after /clear or a compaction, the session hears again that it is On.
set -e

SETTINGS="$HOME/.claude/settings.json"
HOOK="${DAVIDS_TOOLS:-$HOME/Projects/davids-tools}/hooks/sync-toolkit.sh"

command -v jq >/dev/null || { echo "jq is missing; add the hook by hand (see README.md, Install)."; exit 1; }
[ -f "$SETTINGS" ] || echo '{}' > "$SETTINGS"

if [ "$1" = duet ]; then
  if jq -e '[.hooks.SessionStart[]?.hooks[]?.command // empty] | any(test("sync-toolkit\\.sh duet$"))' "$SETTINGS" >/dev/null; then
    echo "The Claude Duet hook is already in $SETTINGS."
    exit 0
  fi
  matcher="clear|compact" HOOK="$HOOK duet" what="Claude Duet"
elif jq -e '[.hooks.SessionStart[]?.hooks[]?.command // empty] | any(test("sync-toolkit\\.sh") and (test(" duet$") | not))' "$SETTINGS" >/dev/null; then
  echo "The toolkit sync hook is already in $SETTINGS."
  exit 0
else
  matcher="startup|resume" what="toolkit sync"
fi

tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
jq --arg cmd "$HOOK" --arg matcher "$matcher" '.hooks.SessionStart += [{
  "matcher": $matcher,
  "hooks": [{"type": "command", "command": $cmd, "timeout": 20}]
}]' "$SETTINGS" > "$tmp"
cat "$tmp" > "$SETTINGS"   # keeps a symlinked settings file a symlink
echo "Added the $what hook to $SETTINGS; new sessions pick it up."
