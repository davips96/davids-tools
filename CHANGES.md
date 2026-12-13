# What changed

What a session tells the user when this repo changes, newest first. Every
change merged to `main` is a release with a version and an entry here.
Each entry's heading starts with its version and its ID (the date, a dot
and its number that day); the top entry's version is the toolkit's
current version.

**Which entries are new.** The "Toolkit version seen" line in
`context/README.md` names the version the user last heard about; each
entry with a higher version is new, and every entry is new when that
file is missing. An older index holds "Toolkit changes seen" with an ID
instead: each entry above that ID is new, and a bare date from before
the IDs (such as `2026-12-13`) counts as that date's `.1`. Note the
version they were on before any step runs, since a step may rewrite the
line: the line's version, or the version of the entry its ID names, or
none when the index is missing. Do the new entries' steps, oldest
first, then tell the user what changed in their terms: the version they
were on, the one they are on now, and what the bump means for them.
Then set the line to `Toolkit version seen: <top version>` and commit it
in `context/`.

**How big each release is,** by its biggest change:

- **Major** (2.0.0): the user has to act or answer setup questions
  again, such as a step only they can do or a preference to re-choose.
  Tell them first what they need to do.
- **Minor** (1.3.0): new or changed behaviour, with any steps done by
  their Claude. Tell them what works differently.
- **Patch** (1.2.1): fixes and wording, behaviour unchanged. One line is
  enough.

A session that opens a PR on the toolkit writes its entry, picks its
version from the top entry's, and names the version in the PR. When
another release lands first, the new entries conflict at the top of this
file; resolve it by re-picking the version above the one that landed,
in the entry, the PR and its title. Several
entries can share a version when they ship in one release. The toolkit
had no versions before 1.0.0, the first release with this file.

## 1.2.0 · 2026-12-13.4: versions, and a status answer that reads in 20 seconds

**Tell the user:**

- The toolkit now has a version: this release is 1.2.0. Each update says
  how big it is: a major one needs something from you, a minor one
  changes how things work, a patch only fixes or rewords. Your Claude
  tells you which versions you went through and what each means for you.
- "What waits on me?" answers in about 20 seconds: one line with the
  quickest win, then the few things that need you today with their
  dates, then the rest. Dormant projects, toolkit lessons and undated
  reminders each fold into one line.
- Dates come in your own time zone, and when two notes disagree it goes
  by the most direct one and the earlier date.
- It says when your toolkit copy was behind GitHub, so you can tell a
  stale answer, and closes with the notes it found stale, fixing the
  ones it can settle from a more direct note.

**Steps,** each skipped when already done:

1. In `context/README.md`, replace the "Toolkit changes seen" or
   "Toolkit version seen" line with `Toolkit version seen: 1.2.0`, and commit it in `context/`.

## 1.1.0 · 2026-12-13.3: merged changes take effect at the next session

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

## 1.0.0 · 2026-12-13.2: usage preferences for subagents and reviews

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

## 1.0.0 · 2026-12-13.1: no more main agent; notes move to `context/`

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
   ID (a later entry changes it to a version).
4. Update paths inside the notes that name `projects/<file>`, and drop
   lines that only instructed the main agent. Leave the user's quoted
   words and the standing word as they are.
5. Commit in `context/`.
