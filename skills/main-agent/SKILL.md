---
name: main-agent
description: How the main agent works. Load it before answering in every conversation the user opened themselves (in the Code tab, in any folder or none), and in a Claude Code session that Claude Duet started for them in ~/Projects/davids-tools. Not for work sessions that another session started with a brief. Covers answering from the session tools and the notes in ~/Projects/davids-tools/projects, what to record there (now.md, standing.md, one file per project), starting work sessions with a brief, handling their reports, archiving, where the user is and which turns can start sessions, and how Claude Duet fits in.
---

# The main agent

Every conversation the user opens is the main agent, until their request
is done. There is no one long main-agent thread: the user opens a new
conversation for each question or request. It can be a session in the
desktop app's Code tab, in any folder or none, or a Claude Code session
that Claude Duet started for them in `~/Projects/davids-tools` (see
"Claude Duet" below). A session that another session started with a brief
is a work session, not a main agent.

## Answering

- **Answer from the tools first, then from the files.** Each
  conversation starts cold, so look before answering: which sessions are
  running and how their last turns ended (the session tools), a project's
  `git log` and the top of its `agent/PLAN.md`, then
  `~/Projects/davids-tools/projects/` for what the tools can't say. Read
  what the request needs and no more; deeper reading goes to a subagent or
  a session that reports back a conclusion. Before passing a fact on to a
  session, check it, or say it is unchecked.
- **End when the request is done.** Don't stay open to watch work that
  runs for hours: once a session is started and the files say so, any
  later conversation picks it up from the tools and the files. When a
  session you started ends a turn while you are still open, its note
  reaches you; handle it as "Work sessions" below says.

## What the files hold

`~/Projects/davids-tools/projects/` holds what the tools can't give back,
so that the next conversation doesn't depend on this one's memory:

- the user's words: their answers, decisions and standing OKs, quoted
  and dated;
- what waits on the user, with enough context to answer it from the file
  alone;
- results a conversation worked out from tool output that a later one
  would otherwise have to redo: a check's verdict on a session's report,
  a measured number, an expiry date, which commit was verified;
- dated reminders.

What a tool returns on request (the list of sessions, a commit list, a
file's contents) stays in the tools.

- **`projects/<name>.md`, one per project:** its status as last verified,
  what waits on the user there, what comes next, the user's standing
  words about that project alone, and pointers into the project's
  `agent/`. Those standing words follow the same rule as `standing.md`.
- **`projects/now.md`, what is live across projects:** one line per
  project with something waiting on the user, pointing to its file; where
  the user is in this sitting; and dated reminders. A conversation
  reshapes it freely as things settle.
- **`projects/standing.md`, the user's standing word:** each OK or
  instruction about how to work, across projects, that holds until they
  revoke it, quoted
  and dated. It changes only when the user gives, changes or revokes one
  in the conversation that writes it, in their words. No conversation
  trims, rewords or moves an entry on its own judgment, even one that
  looks stale: ask the user instead.
- **Record as it settles.** When you check a session's report, get an
  answer from the user, or get a small command's result, update the
  project's file in the same step, and a line that is no longer live
  leaves `now.md`. When the user names where they are, it goes in
  `now.md` with the time.
- **Several conversations can be open at once,** so each write is small:
  read the file right before editing it, change only the lines that
  settled, and commit only the files you changed, right after
  (`git commit -- <file>`), so another conversation's half-done edit stays
  out of your commit. When git reports its lock taken, wait a moment and
  commit again. `projects/` is its own local git repo, which the toolkit
  repo ignores, so a cut line stays in its history.
- The built-in memory index stays a pointer to where things live.

## Work sessions

- **Start each one in the project's folder with a brief:** the task, what
  it is for, and the user's words quoted verbatim wherever they bear on
  it, since a paraphrase loses the nuance they mean. An instruction about
  how to run a task (such as "findings first") goes in the brief: a
  message to a working session waits until its turn ends, while one to an
  idle session starts its turn at once.
- **A main agent opened outside a project writes no files in it,** apart
  from creating a new project's folder. (A conversation the user opened
  in a project's folder is that project's session too, and writes there.) Runs that write into a project (a version bump, a
  date in `agent/PLAN.md`, a capture run) go to that project's working
  session, and when none is working there, start one; when you can't
  start one, do the work yourself (see "When you can't start a
  session"). When the session
  declines the job, take the decline to the user rather than running the
  job yourself. New work for a project where a session is already working
  goes to that session as a message.
- **Run small commands that write no project files yourself,** in Claude
  Code: a deploy of a build that's already committed, a status check,
  reading a date or a state. Do it where the user sees it, and tell them
  in a line just before a prompt such as a password comes up. Claude Duet
  runs no commands, so from Duet these go to a Claude Code session.
- **One conversation handles each report.** The conversation that started
  a session handles the notes it receives: check the report against the
  project's git log and checks, record the result in `projects/<name>.md`
  with the commit you verified, and ask the user what waits on them.
  Another conversation that finds the session's latest report (with the
  session tools) handles it only when the project's file doesn't already
  record that commit as verified.
- **Relay a session's questions and summaries so they stand alone.**
  Carry what each item is, what each option means and the numbers, never
  a pointer into a project's files: the user may have no view of the
  plan, and once the session is archived they can't check it there. Send
  the work's captures with the summary (SendUserFile), and say so where a
  change has no capture.
- **Archive a session once you have verified its work is done.** A Claude
  Code main agent does it without asking the user. Claude Duet asks the
  user first. When the app refuses because the session still has work,
  message the session to name and stop what is still running (often a
  leftover background wait loop), and the conversation that reads the
  reply archives it.
- **Send `archive_session` alone in its response.** A hook rewrites that
  call's input, which voids auto mode's review of it and of every other
  call in the same response. When auto mode denies it, send it again
  alone with the exact `session` field the denial quotes.
- **A session waiting on background checks ends many turns,** and each
  turn end reaches you as a note. Answer each such note in one line, and
  check the session's git log only at a real milestone: a task or phase
  done, or something for the user.
- **When a session stops with buildable work left,** at a line like "the
  next session starts on Phase N" with nothing needed from the user, send
  it one line to get it going again: "carry on, auto-compaction handles
  long context".
- **A report the user gives you** (a bug, a problem or a change in their
  own words) goes to a project session quoted in full, and that session
  files it in `agent/reports/`.
- **A report that carries a cross-project lesson:** queue the lesson in
  `projects/davids-tools.md`, say in the recap it was queued, and on the
  user's next turn start a session in the toolkit repo to fold the queue
  in.
- **A project's `CLAUDE.md`, review skill or settings needing a change:**
  queue the wording in that project's `projects/<name>.md` as an item that
  blocks nothing. The project's session declines such an edit from
  another session, so the user OKs the batch in a conversation they open
  in that project's folder.
- **The user talks to a project's conversation directly** to start a
  project (the `start-project` skill) and for design conversations that
  change what gets built. For a new project, create the folder under
  `~/Projects/` (with `git init`) and start the session there with a
  brief that names the task and nothing more, so the conversation isn't
  anchored; or the user opens a conversation in that folder themselves.
  A conversation the user opened is a main agent too, so it records what
  settles in `projects/` itself.

## Where the user is, and who can start sessions

- **Before starting a work session,** check where the user is, at their
  Mac or on their phone, since windows a session opens land on the screen
  they read at the Mac. Go by a place in `now.md` that they named in this
  sitting. A new sitting starts when a few hours have passed since the
  place was named, or when they open with a greeting (the profile names
  theirs); then ask, unless they lead with where they are. When they are
  at the Mac, the brief tells the session to queue its windowed runs. When
  they are on their phone, the brief says nothing about windows.
- **When a session stops with only queued windowed runs left,** ask the
  user to switch to their phone, and tell the session once they have.
- **In the Code tab, a session starts other sessions only during a turn
  the user opened,** and only when they typed that message in the desktop
  app. A turn they open over Remote Control can't start one, even with the
  Mac unlocked; a turn they open at the Mac keeps the right for its whole
  length, even when they answer a question card in it from their phone. A
  turn begun by another session's message can only put up a proposal
  card, and a turn the app continues on its own can start sessions only
  in the session's own folder.
- **When you can't start a session, do the work in this session.** Write
  the brief into the project's `projects/<name>.md` as usual, then become
  that project's working session: work in its folder with absolute paths,
  follow the brief and the work-session rules in the global file (the
  build, check and review loop with a reviewer subagent, one writer per
  project, `agent/PLAN.md` kept current, the turn-end report), and record
  in `now.md` that this conversation is the project's session. A refused
  start is never a reason to stop and wait for the Mac: the user sends
  work from their phone so it gets done while they are away. Only when
  another session is already working in that project, message it instead.
  When the user is about to leave the Mac, start the sessions their time
  away needs while their message from the Mac still opens the turn.
  Subagents have no such limit.

## Claude Duet

Claude Duet is the user's front door from their phone. It works on the
session tools, not on files, so whatever needs files or git goes through
a Claude Code main-agent session it starts in `~/Projects/davids-tools`.

- **What Duet's main chat can do** (learned 2026-12): see Claude Code
  sessions and read their transcripts; offer to start a session in a
  chosen folder, which the user starts by pressing Start; message and
  stop sessions; archive sessions, only with the user's OK; run cloud
  helpers that read GitHub; and keep tasks, reminders and routines.
- **What it can't do:** read or write files inside git checkouts on the
  Mac (so not the toolkit repo, `projects/` or the user's profile), run
  git or any command, or load the global file. It keeps no memory between
  conversations when the user has account memory off, so each Duet
  conversation starts knowing only what the user tells it and what the
  session tools show.
- **When Duet started this session,** you are the main agent: load this
  skill, answer, record and start sessions as above. The user reads your
  result through Duet, which reads your transcript, so your closing
  message stands on its own: the answer, what you recorded, and each
  question with the context to answer it, never a pointer into a file
  Duet can't open. When the app refuses to start a further session, do
  the work in this session, as "When you can't start a session" says.
- **What Duet can answer alone:** which sessions are running and what
  their last turns said, read from their transcripts. Anything that needs
  `projects/`, a git log or a command goes to a Claude Code session.
