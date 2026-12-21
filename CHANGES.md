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

## 1.4.0 · 2026-12-20.1: tidier endings, parallel sessions, plainer questions

**Tell the user:**

- Every session now finishes the same way: it commits, merges its
  branch, moves anything worth keeping out of its worktree, removes the
  worktree and its branch, makes the backups, replaces (not stacks) the
  status in the plan and your notes, and frees the machine. Leftover
  worktrees stop piling up and eating disk.
- The closing message leads with the outcome in a few plain sentences,
  says what was checked and what wasn't, numbers its questions, and
  sends you the 1–3 screenshots that show the work instead of folder
  paths you can't open from your phone or through Duet.
- Two sessions can work in the same project at once: each takes its own
  branch, and the last to finish merges both and cleans up. You no
  longer need to explain that in each request.
- A session Duet starts treats Duet's prompt as Duet's words, quoting
  you only where Duet quoted you; your feedback in it becomes a report
  in the project; a setting you change for one task stays with that
  task.
- A session started from your phone or by Duet, with no word on where
  you are, assumes you're away from the Mac and goes ahead with runs
  that open windows. Your standing word on where you are wins over that.
- Questions use plain words: each says what it is about in your terms,
  and explains a project's own terms by what you'd see.
- A session asks before building something your project's intent may
  not cover, rather than building it and cutting it later.
- A merge on a private repo runs as a plain command you can recognise,
  and when something is blocked, the session carries on with other work
  and tells you plainly what was blocked and why it was needed.
- Reviews cost less: small findings in the last round get fixed rather
  than restarting the approach, small items go to one reviewer together,
  and work that needs the Mac's screen runs one helper at a time.
- The global file every session loads is lighter. The machine lock's
  details moved to `machine-lock help`, and the rules for changing the
  toolkit moved to the toolkit's own `CLAUDE.md`, with its own review
  skill.
- The README has a briefing guide to paste into Duet's instructions, so
  its prompts carry your intent and leave out what sessions already do.
- "What waits on me?" checks a pull request on GitHub before calling it
  open, since you often merge from your phone.
- Design talks start from a written proposal with numbered questions,
  kept in the project's `agent/proposals/`.
- Your private side (your notes, profile and machine notes), which has
  no copy online, gets a backup whenever a session changes it.
- Before anything is pushed to the public toolkit, `bin/check-public`
  checks that none of your private words (your name, your projects) is
  in it.

**Steps,** each skipped when already done:

1. When `global/MACHINE.md` names no backup folder for the private side
   (under "Backups", as in `global/MACHINE.example.md`), ask the user for
   one, by default next to their other backups, such as a cloud-synced
   Backups folder; when they are away, put the question under what waits
   on them in `context/projects/davids-tools.md` and skip the rest of
   this step. Record the folder there, then make the first backup: a
   `git bundle` of `context/` plus copies of `global/USER.md` and
   `global/MACHINE.md`.
2. When `context/private-words.txt` is missing, write it from the
   profile, the machine notes and the project names in
   `context/projects/`: one word or phrase per line, as
   `global/CONTEXT.example.md` describes. Commit it in `context/`, tell
   the user what is in it so they can add to it, and run
   `bin/check-public` once to see it pass.
3. Add `private-words.txt` and `reviews/`, when present, to the index in
   `context/README.md`, and commit it in `context/`.

## 1.3.1 · 2026-12-13.6: machine-lock reads cleaner

**Tell the user:**

- The machine lock passed its first real test: two projects' heavy runs
  queued behind each other and both finished.
- Status and the log name each holder's project once, even when a
  session's label starts with it, and say when a free machine has a
  waiter about to take it.

**Steps:** none.

## 1.3.0 · 2026-12-13.5: heavy work gets the machine to itself

**Tell the user:**

- Sessions now share one machine-wide queue for heavy work. A session
  about to build, run a test suite, benchmark, time something or capture
  a window waits its turn, then has the Mac to itself, so its timings
  aren't skewed by another session building beside it. Reading,
  planning and writing carry on freely meanwhile.
- A waiting session says who holds the machine and since when. Ask any
  session "who has the machine?" for the holder and the queue.
- A lock left behind by a crashed or closed session, an expired hold or
  a restart clears itself; a session clears a live one only after
  checking it is really stuck, and tells you.
- A project that already keeps its own lock for checks gets a note in
  what waits on you: OK the switch to the machine-wide lock in a session
  in that project, which then makes it. Until then the two locks don't
  see each other.

**Steps,** each skipped when already done:

1. For each project file in `context/projects/` whose project keeps its
   own lock for checks (its `CLAUDE.md` or tool docs describe one), add
   under what waits on the user: "Switch this project's check lock to
   the toolkit's `machine-lock` (global file, "Heavy work and the
   machine lock"): name its heavy commands in its `CLAUDE.md` and retire
   the per-repo lock. Once the user OKs it in a session in this project,
   that session makes the switch." Commit in `context/`.
2. In `context/README.md`, set `Toolkit version seen: 1.3.0`, and
   commit it in `context/`.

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
