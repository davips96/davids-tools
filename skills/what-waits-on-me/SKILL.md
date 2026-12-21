---
name: what-waits-on-me
description: A status report across the user's projects, read from ~/Projects/davids-tools/context. Use when the user asks a status question such as "what waits on me?", "what's waiting on me?", "where do my projects stand?", "where is the X project at?", "what's in flight?", "anything I need to do?". Answers in about 20 seconds of reading, quickest win first; it corrects a stale fact in the notes only when a more direct note settles it, and removes the dated reminders it delivers.
---

# What waits on me

A report of where the user's projects stand, from the notes every session
keeps in `~/Projects/davids-tools/context/`. The user reads it on their
phone between other things, so it takes about 20 seconds to read and
leads with what to do first. Reshaping or tidying those files stays with
a session in the toolkit repo; this skill only corrects a fact a more
direct note settles and removes the reminders it delivers (see "Keep
the notes current").

## Check the checkout

Before reading, see whether the toolkit checkout (`~/Projects/davids-tools`)
was behind GitHub: the session's "Toolkit sync:" line says so when it
couldn't fast-forward; otherwise `git -C ~/Projects/davids-tools fetch
--quiet origin main`, run with the sync hook's settings so it never
waits on a prompt or a dead network (`GIT_TERMINAL_PROMPT=0`,
`GIT_SSH_COMMAND="ssh -o BatchMode=yes -o ConnectTimeout=5"`, and
`-c http.lowSpeedLimit=1000 -c http.lowSpeedTime=5` before `fetch`), then `git -C ~/Projects/davids-tools rev-list --count
main..origin/main`, gives the count. When it is behind, the report says
so in one line, since this skill and the global file may be older than
the merged ones; when the fetch fails, the line says the checkout's
state is unknown.

## Read

1. **The index first:** `context/README.md` says what lives where. Go by
   it, not by a layout you expect: the layout is advice, and sessions
   reshape it around the user's needs.
2. **Then what the index names:**
   - each project's file, for what waits on the user, what is in flight
     and its status as last verified, with the date of each;
   - reminders, in the cross-project notes and in each project's file:
     those due by date, now or past, and those waiting on an event
     (such as "next time they work on X");
   - the toolkit's lessons queue, for how many lessons wait to be folded
     in.
3. **For a question about one project,** read that project's file alone,
   plus any reminder that names it, and answer in the same shape for that
   one project.

Read `context/`, not the projects: the report is what the notes say.
The one exception is a pull request the notes call open or waiting on a
review or merge: PRs are often merged on GitHub after the note was
written, so check it with `gh pr view <url-or-number> --json state,mergedAt` (run in the
project's folder) before reporting it as waiting.
Where a project's file holds dated entries below its "what waits"
section, the newest dated entry wins over an older line in that section.

**Dates.** Give every date and time in the user's local time zone, with
the weekday when it is within the week ("Sat Dec 19, 8:57 PM"). Notes
often record UTC (`2026-12-20T01:57:35Z`), whose calendar date can be a
day later than the user's. When two notes give different dates for the
same thing, a newer entry that records a change (a renewal, an
extension) wins; otherwise go by the most direct source (a recorded
install, a signed expiry or a measured result, over a summary line that
repeats it) and, when neither is more direct, by the earlier date, so a
deadline never comes as a surprise.

## Report

In the closing message, in the user's terms, in this order:

1. **One line naming the quickest win:** the smallest action that frees
   the most work or beats the nearest deadline, with how long it takes
   when the notes say ("Tap Trust on the game build: 10 seconds, then
   it plays until Sat 8:57 PM").
2. **The checkout line**, only when the toolkit checkout was behind.
3. **What needs them today,** usually two or three items: a deadline in
   the next few days, a session idle until they answer, a reminder due.
   Each is a line or two that stands on its own: what it is, the choice
   and what each option means, the numbers that bear on it, and its date
   (the deadline, or when it was recorded). Never a pointer into a file,
   since they read from their phone or through Claude Duet, where they
   can't open one; when the notes lack the details, say which project's
   session has them.
4. **The rest,** one line per item or per project: other things waiting
   on them, then work in flight that needs nothing from them yet, each
   with its date. Sessions waiting to be archived go under their
   project.
5. **Folded lines,** one short line each, only when there are some:
   dormant projects by name; toolkit lessons waiting, with how many are
   on trial or need nothing; reminders with no date or waiting on an
   event, a few words each.
6. **One closing line of stale notes:** each note found out of date or
   contradicting another, by project and a few words, marking the ones
   this report corrected.

## Keep the notes current

As it reads, the report corrects a fact in place when a more direct note
in `context/`, or `gh` for a PR, settles it: a status line older than the project's newest
dated entry, a date that a recorded install contradicts, a "not
installed" that a later entry says was installed, a PR noted as open
that `gh` shows merged or closed. It changes only those
lines, in the file's own style, and commits each file on its own as the
global file's "Write small, commit narrow" says, with a message naming
the note it went by. A dated reminder it gives that is due now or past
is delivered, so it removes that reminder the same way, unless the
reminder says it repeats; one waiting on an event stays. It leaves alone what the notes can't settle, the
user's quoted words, the standing word, and a project whose session is
running now (the session tools list them), since that session is the
project's writer; those go in the closing line instead. Run from inside
a project's session, it corrects other projects' files on the same
terms.
