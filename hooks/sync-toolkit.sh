#!/bin/sh
# Brings the toolkit checkout up to date with origin/main when a Claude Code
# session starts, so a PR merged on GitHub is what the next session runs.
# install.sh adds it to ~/.claude/settings.json as a SessionStart hook; a
# session can also run it by hand. It only fast-forwards a clean main. When
# it leaves the checkout alone it says why in one line, which reaches the
# session's context. It also says when the version the user last heard about,
# in context/README.md, is older than main's, or that file is missing, and,
# when the "Claude Duet" setting in context/preferences.md is On, tells the
# session to load the skill for it, with the notes Doc's link, and that today's
# tidy isn't done yet, until a session has done it (bin/duet-tidy).
# It links the user's own skills (bin/personal-skills), which speaks up only
# when one of them needs something.
# With the argument "duet" it gives the Claude Duet line and syncs nothing, for
# a session whose context was cleared or compacted (install.sh duet). Claude Code
# passes a hook its event on stdin, which says when it was a compaction.
# Otherwise it says nothing. It always exits 0, so it never holds a session up.

TOOLKIT="${DAVIDS_TOOLS:-$HOME/Projects/davids-tools}"
here=$(cd "$(dirname "$0")" 2>/dev/null && pwd)

# The top CHANGES.md heading's version, or the short commit before versions.
version() {
  v=$(git show "$1:CHANGES.md" 2>/dev/null | sed -n 's/^## \([0-9][0-9.]*\) .*/\1/p' | head -n 1)
  echo "${v:-$(git rev-parse --short "$1")}"
}
# Says when the user hasn't heard about the version that sessions now run.
news() {
  [ "$branch" = main ] || return 0
  now=$(git show HEAD:CHANGES.md 2>/dev/null | sed -n 's/^## \([0-9][0-9.]*\) .*/\1/p' | head -n 1)
  [ -n "$now" ] || return 0
  if [ ! -f context/README.md ]; then
    echo "Toolkit sync: context/README.md is missing in $TOOLKIT, so every CHANGES.md entry is new: follow that file's header."
    return 0
  fi
  seen=$(sed -n 's/^Toolkit version seen: *\([0-9][0-9.]*\).*/\1/p' context/README.md | head -n 1)
  [ "$seen" = "$now" ] && return 0
  [ "$(printf '%s\n%s\n' "${seen:-0}" "$now" | sort -V | tail -n 1)" = "$now" ] || return 0
  echo "Toolkit sync: CHANGES.md in $TOOLKIT has new entries, up to $now; the user last heard about ${seen:-an older version}. Do their steps and tell the user, as that file's header says."
}
# The "Claude Duet" setting: says nothing unless its choice is marked On.
duet() {
  setting=$(awk '/^## /{on=/^## Claude Duet/} on' context/preferences.md 2>/dev/null)
  case $(printf '%s\n' "$setting" | grep '^Choice:' | head -n 1) in "Choice: On"*) ;; *) return 0 ;; esac
  doc=$(printf '%s\n' "$setting" | sed -n 's/^Doc: *\(https[^ ]*\).*/\1/p' | head -n 1)
  more=""
  if [ "$1" = again ]; then
    # A run by hand can have a stdin that never closes, so wait a second at most.
    event=""
    [ -t 0 ] || IFS= read -r -t 1 event 2>/dev/null
    case $event in *'"source":"compact"'* | *'"source": "compact"'*)
      more=" This session filled up and goes on from a summary: follow \"When this session fills up\" in that skill." ;;
    esac
  elif [ "$(cat "$HOME/.cache/davids-tools/duet-tidy" 2>/dev/null)" != "$(date +%F)" ]; then
    more=" Today's tidy isn't done yet: once your whole task is finished, follow \"The daily tidy\" in that skill's archiving.md."
  fi
  echo "Toolkit: Claude Duet is on. Load the work-with-duet skill before the first step. Notes Doc: ${doc:-no link in context/preferences.md yet}.$more"
}
own_skills() { DAVIDS_TOOLS="$TOOLKIT" "$here/../bin/personal-skills" 2>/dev/null </dev/null; }
done_() { news; own_skills; duet; exit 0; }
say() { echo "Toolkit sync: $*"; done_; }

cd "$TOOLKIT" 2>/dev/null || { echo "Toolkit sync: no checkout at $TOOLKIT, nothing synced."; exit 0; }
[ "$1" != duet ] || { duet again; exit 0; }
branch=$(git symbolic-ref --quiet --short HEAD 2>/dev/null) ||
  say "$TOOLKIT has no branch checked out (detached HEAD), not updated."
[ "$branch" = main ] ||
  say "$TOOLKIT is on branch '$branch', not main, so it was not updated; sessions run that branch's version."

# Never wait on a prompt: a session can't answer one from a hook.
export GIT_TERMINAL_PROMPT=0
export GIT_SSH_COMMAND="ssh -o BatchMode=yes -o ConnectTimeout=5"
git -c http.lowSpeedLimit=1000 -c http.lowSpeedTime=5 fetch --quiet origin main 2>/dev/null </dev/null ||
  say "couldn't reach origin (offline?), so $TOOLKIT stays on the local version."

free="To free it, see \"When the checkout can't update\" in: git -C $TOOLKIT show origin/main:CHANGES.md"
old=$(git rev-parse HEAD)
new=$(git rev-parse origin/main)
[ "$old" = "$new" ] && done_
# Ahead of origin with nothing new there: nothing to bring in.
git merge-base --is-ancestor "$new" "$old" && done_
git merge-base --is-ancestor "$old" "$new" ||
  say "$TOOLKIT main has commits that origin/main lacks and the two have diverged, so it was not updated. $free"

behind=$(git rev-list --count "$old..$new")
if ! git diff --quiet || ! git diff --cached --quiet; then
  say "$TOOLKIT has uncommitted changes, so it stays $behind commit(s) behind origin/main. $free"
fi
# A merge replaces git-ignored files without asking, and the private ones
# (the profile, machine notes, context/) have no history to restore from.
for path in $(git diff --name-only "$old" "$new"); do
  [ -e "$path" ] && git check-ignore -q "$path" &&
    say "origin/main now tracks $path, which exists here as a git-ignored private file, so $TOOLKIT stays $behind commit(s) behind; move that file aside to sync."
done
git merge --ff-only --quiet "$new" >/dev/null 2>&1 ||
  say "fast-forwarding $TOOLKIT failed (an untracked file in the way, or another git command running), so it stays $behind commit(s) behind origin/main."

from=$(version "$old") to=$(version "$new")
[ "$from" = "$to" ] && to="$to ($(git rev-parse --short "$new"))"
say "fast-forwarded $TOOLKIT from $from to $to ($behind commit(s))."
