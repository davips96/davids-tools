# The toolkit

This repo is the toolkit every session carries into every project: the
global file (`global/CLAUDE.md`, linked as `~/.claude/CLAUDE.md`), the
skills (`skills/`, linked as `~/.claude/skills`, plus
`.claude/skills/setup-toolkit/` and `.claude/skills/review/` for this
repo alone), the SessionStart
hook (`hooks/`), the tools (`bin/machine-lock`, `bin/check-public`) and
`CHANGES.md`. `README.md` explains it for a newcomer; `agent/INTENT.md`
says what it is for and `agent/PLAN.md` where it stands.

## Public, with a private side

- **The repo is public.** Tracked files never name the user, their
  handles or their projects: say "the user" and "a project". Claude Duet,
  the product, can be named.
- **The private side is git-ignored and lives in the main checkout
  only:** `global/USER.md` (the profile), `global/MACHINE.md` (machine
  notes) and `context/` (the sessions' notes, its own private git repo).
  Read it for evidence; never copy its names or quotes into tracked files.

## Changing it

- **Work in a worktree on its own branch,** so the main checkout stays
  on a clean `main` and the SessionStart sync keeps fast-forwarding it,
  and so another session's start never moves files under work.
- **Each change carries its `CHANGES.md` entry and version,** sized as
  the header of `CHANGES.md` says.
- **Run `~/Projects/davids-tools/bin/check-public` before every push**
  (from a worktree, its own copy, `bin/check-public`, checks that
  worktree). It searches what the push would publish (HEAD's files, the
  lines and messages of unpushed commits, authors, the branch name) for
  the words in `context/private-words.txt`. A hit in HEAD is fixed in the
  file; a hit in an earlier commit stays in history, so rewrite that
  commit before pushing.
- **Pushing, the PR and the merge** follow the global file: the user's OK
  to push and open a PR (a request for a PR is that OK); the merge is
  theirs.
- **Check the PR before the last report.** Once it is merged, run
  `~/Projects/davids-tools/hooks/sync-toolkit.sh` so the checkout runs the
  merged version, and say so; while it is open, say the next session
  start picks it up after the merge.
- **Remove the worktree and its branch once merged** ("Finishing a
  session" in the global file), since a leftover reads as live work. A
  session that finds a toolkit worktree whose PR has merged removes it.

## Checking it

- `bin/check-public` (above).
- `sh -n` on each changed shell script, and a run of the commands it
  changed (for `bin/machine-lock`, `help`, `status` and a short `run`).
- The review skill, `.claude/skills/review/`, on every change: a
  reviewer subagent reads the diff against its bar.
- `wc -c global/CLAUDE.md` before and after a change to the global file,
  since every session in every project loads it: say the sizes in the
  report.
