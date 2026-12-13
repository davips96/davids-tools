# What changed

What a session tells the user when this repo changes, newest first. Each
entry starts with an ID: the date, a dot and its number that day. The
global file's "Toolkit changes" says when to read it: each entry above
the one the "Toolkit changes seen" line in `context/README.md` names, or
every entry when that file is missing, is new. A line holding a bare date
from before the IDs (such as `2026-12-13`) counts as that date's `.1`. Do
the new entries' steps, oldest first, tell the user what changed in their terms, then set that
line to the newest entry's ID and commit it in `context/`.

## 2026-12-13.3: merged changes take effect at the next session

**Tell the user:**

- When you merge a change to the toolkit on GitHub, the next session
  already runs it: every session now starts by bringing
  `~/Projects/davids-tools` up to date with GitHub, with no pull by hand.
- It only does that when the checkout is on `main` with no local
  changes. Otherwise (local changes, another branch, offline) it leaves
  it alone and the session says why.
- A session that opens a toolkit PR checks it at the end of its work and
  brings the checkout up to date once you have merged it.

**Steps,** each skipped when already done:

1. Run `~/Projects/davids-tools/hooks/install.sh`, which adds the sync
   hook to `~/.claude/settings.json` once and leaves the rest as it is.
2. Check it with `jq .hooks.SessionStart ~/.claude/settings.json`: an
   entry runs `hooks/sync-toolkit.sh`.

## 2026-12-13.2: usage preferences for subagents and reviews

**Tell the user:**

- You can now choose how much of your Claude Code usage sessions spend
  on subagents and reviews, and sessions follow your choice. Five
  settings: how much work runs in parallel, which model takes small
  tasks, and three for review density (how often a session reviews and
  checks its work by hand, how many rounds a review runs, and whether
  the phase-end review runs).
- Tests and scripted runs always run; the settings cover the work that
  spends tokens on judgment: reading and reviewing code, testing by
  hand, screenshots.
- Running work in sequence uses the least usage; usage grows faster than
  the work as more subagents run in parallel. Small tasks can go to
  Sonnet or Haiku to save usage, while reviewer subagents stay on Opus to catch
  what a smaller model missed.
- A project can differ from your defaults: ask its session to change a
  setting for that project alone.

**Steps,** each skipped when already done:

1. When `context/preferences.md` doesn't exist, copy
   `global/PREFERENCES.example.md` there and drop its comment.
2. When the user is here, ask them about each setting, one question per
   setting, as the global file's "Talking with the user" says, using the
   file's explanations: what each choice does and whether it uses more or
   less usage. Mark each answer on its "Choice:" line, and the global
   file's default on a setting they skip. When they are away, mark the
   defaults and put the five questions under what waits on them in
   `context/projects/davids-tools.md`, for their return.
3. Add the file to the index and commit both in `context/`.

## 2026-12-13.1: no more main agent; notes move to `context/`

**Tell the user:**

- The main agent is gone. No session starts other sessions any more:
  every session works in its own project, the folder you open it in or
  the project you name, and spreads parallel work over subagents. Open a
  session wherever you want work done, at the Mac or from your phone.
- Ask any session "what waits on me?" or "where do my projects stand?"
  for a status report: the new `what-waits-on-me` skill reads your notes
  and reports, without changing them.
- Your notes moved from `projects/` to `context/`, still a private git
  repo with all its history. Each project's notes are in
  `context/projects/<name>.md`, and `context/README.md` says what lives
  where. Each session keeps its own project's file current; tidying
  across projects is for a session in this repo.
- If you pinned a main-agent conversation, unpin and archive it.

**Steps,** each skipped when already done:

1. When `~/Projects/davids-tools/projects/` exists and `context/` doesn't,
   rename it: `mv projects context`. It keeps its git history. When it
   isn't a git repo, run `git init` in `context/` and commit what is
   there. When neither folder exists, make `context/` as `setup-toolkit`
   step 6 does, and skip the rest of this entry's steps; the next entry
   still runs.
2. Move each project's file and any per-project folder (logs) into
   `context/projects/` with `git mv`, leaving the cross-project files
   (`now.md`, `standing.md`) at the top of `context/`. Commit the moves
   on their own, so `git log --follow` keeps each file's history.
3. Write `context/README.md` from `global/CONTEXT.example.md`, adjusted
   to the files you find, with "Toolkit changes seen" set to this entry's
   ID.
4. Update paths inside the notes that name `projects/<file>`, and drop
   lines that only instructed the main agent. Leave the user's quoted
   words and the standing word as they are.
5. Commit in `context/`.
