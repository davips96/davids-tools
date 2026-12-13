# What changed

What a session tells the user when this repo changes, newest first. The
global file's "Toolkit changes" says when to read it: each entry dated
after the "Toolkit changes seen" line in `context/README.md`, or every
entry when that file is missing, is new. Do its steps, tell the user what
changed in their terms, then set that line to the newest entry's date and
commit it in `context/`.

## 2026-12-13: no more main agent; notes move to `context/`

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
   step 6 does, and stop here.
2. Move each project's file and any per-project folder (logs) into
   `context/projects/` with `git mv`, leaving the cross-project files
   (`now.md`, `standing.md`) at the top of `context/`. Commit the moves
   on their own, so `git log --follow` keeps each file's history.
3. Write `context/README.md` from `global/CONTEXT.example.md`, adjusted
   to the files you find, with "Toolkit changes seen" set to this entry's
   date.
4. Update paths inside the notes that name `projects/<file>`, and drop
   lines that only instructed the main agent. Leave the user's quoted
   words and the standing word as they are.
5. Commit in `context/`.
