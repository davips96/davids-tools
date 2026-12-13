---
name: what-waits-on-me
description: A status report across the user's projects, read from ~/Projects/davids-tools/context. Use when the user asks a status question such as "what waits on me?", "what's waiting on me?", "where do my projects stand?", "where is the X project at?", "what's in flight?", "anything I need to do?". Reads only the context files and reports; it writes nothing and tidies nothing.
---

# What waits on me

A report of where the user's projects stand, from the notes every session
keeps in `~/Projects/davids-tools/context/`. It reads and reports only.
Reshaping or tidying those files is the job of a session in the toolkit
repo (`~/Projects/davids-tools`); when the report finds them stale or
contradictory, say so and leave them as they are.

## Read

1. **The index first:** `context/README.md` says what lives where. Go by
   it, not by a layout you expect: the layout is advice, and sessions
   reshape it around the user's needs.
2. **Then what the index names**, in this order:
   - each project's file, for what waits on the user, what is in flight
     and its status as last verified, with the date of each;
   - reminders, in the cross-project notes and in each project's file:
     those due by date, now or past, and those waiting on an event
     (such as "next time they work on X");
   - the toolkit's lessons queue, for how many lessons wait to be folded
     in.
3. **For a question about one project,** read that project's file alone,
   plus any reminder that names it.

Read only `context/`, not the projects or the session tools: the report
is what the notes say. Where a project's file holds dated entries below
its "what waits" section, the newest dated entry wins over an older line
in that section. The report says how recent each fact is (its date in the
file), so the user can tell a settled fact from a stale one.

## Report

In the closing message, in the user's terms, as a short list:

1. **What waits on the user**, grouped by project, most blocking first.
   Each item stands on its own: what it is, what each option means, the
   numbers that bear on it, and the date it was recorded. Never a
   pointer into a file, since they often read from their phone or
   through Claude Duet, where they can't open one; when the notes lack
   an item's details, say which project's session has them. Sessions
   waiting to be archived go under their project.
2. **In flight**, one line per project with work under way and nothing
   needed from the user yet.
3. **Reminders** due now or past, and those waiting on an event, quoted
   as written. Listing one here leaves it in place; the session that
   acts on it removes it.
4. **Dormant projects** in a single line of names.
5. **Toolkit:** how many lessons wait in the queue, and how many of
   those are on trial or need nothing, in one line, only when there are
   some.

Close on what the user could do next, in a sentence, when something waits
on them. When a file looks out of date (a status line weeks older than
the project's latest note, two files saying different things), add a line
naming it, and that a session in the toolkit repo can tidy it.
