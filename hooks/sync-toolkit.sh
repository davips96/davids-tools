#!/bin/sh
# Brings the toolkit checkout up to date with origin/main when a Claude Code
# session starts, so a PR merged on GitHub is what the next session runs.
# install.sh adds it to ~/.claude/settings.json as a SessionStart hook; a
# session can also run it by hand. It only fast-forwards a clean main. When
# it leaves the checkout alone it says why in one line, which reaches the
# session's context; already up to date, it says nothing. It always exits 0,
# so it never holds a session up.

TOOLKIT="${DAVIDS_TOOLS:-$HOME/Projects/davids-tools}"
say() { echo "Toolkit sync: $*"; exit 0; }

cd "$TOOLKIT" 2>/dev/null || say "no checkout at $TOOLKIT, nothing synced."
branch=$(git symbolic-ref --quiet --short HEAD 2>/dev/null) ||
  say "$TOOLKIT has no branch checked out (detached HEAD), not updated."
[ "$branch" = main ] ||
  say "$TOOLKIT is on branch '$branch', not main, so it was not updated; sessions run that branch's version."

# Never wait on a prompt: a session can't answer one from a hook.
export GIT_TERMINAL_PROMPT=0
export GIT_SSH_COMMAND="ssh -o BatchMode=yes -o ConnectTimeout=5"
git -c http.lowSpeedLimit=1000 -c http.lowSpeedTime=5 fetch --quiet origin main 2>/dev/null ||
  say "couldn't reach origin (offline?), so $TOOLKIT stays on the local version."

old=$(git rev-parse HEAD)
new=$(git rev-parse origin/main)
[ "$old" = "$new" ] && exit 0
# Ahead of origin with nothing new there: nothing to bring in.
git merge-base --is-ancestor "$new" "$old" && exit 0
git merge-base --is-ancestor "$old" "$new" ||
  say "$TOOLKIT main has commits that origin/main lacks and the two have diverged, so it was not updated."

behind=$(git rev-list --count "$old..$new")
if ! git diff --quiet || ! git diff --cached --quiet; then
  say "$TOOLKIT has uncommitted changes, so it stays $behind commit(s) behind origin/main."
fi
# A merge replaces git-ignored files without asking, and the private ones
# (the profile, machine notes, context/) have no history to restore from.
for path in $(git diff --name-only "$old" "$new"); do
  [ -e "$path" ] && git check-ignore -q "$path" &&
    say "origin/main now tracks $path, which exists here as a git-ignored private file, so $TOOLKIT stays $behind commit(s) behind; move that file aside to sync."
done
git merge --ff-only --quiet "$new" >/dev/null 2>&1 ||
  say "fast-forwarding $TOOLKIT failed (an untracked file in the way, or another git command running), so it stays $behind commit(s) behind origin/main."

# The top CHANGES.md heading's version, or the short commit before versions.
version() {
  v=$(git show "$1:CHANGES.md" 2>/dev/null | sed -n 's/^## \([0-9][0-9.]*\) .*/\1/p' | head -n 1)
  echo "${v:-$(git rev-parse --short "$1")}"
}
from=$(version "$old") to=$(version "$new")
[ "$from" = "$to" ] && to="$to ($(git rev-parse --short "$new"))"
msg="fast-forwarded $TOOLKIT from $from to $to ($behind commit(s))."
git diff --quiet "$old" "$new" -- CHANGES.md ||
  msg="$msg CHANGES.md has new entries: see the global file's \"Toolkit changes\"."
say "$msg"
