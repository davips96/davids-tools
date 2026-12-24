# Context

The user's private notes about their projects, kept by every session:
what the tools can't give back. The global file (`global/CLAUDE.md`,
"Context") says what goes here and how to write it; this index says
where it lives. Read it first.

<!--
This is the template. setup-toolkit copies it to context/README.md, in a
private git repo at ~/Projects/davids-tools/context, and sets the version
below. Sessions reshape the layout around the user's needs and keep this
index in step, in the same commit.
-->

Toolkit version seen: [version of the newest entry in CHANGES.md]

## What lives where

- **`projects/<name>.md`, one per project:** its status as last verified,
  what waits on the user (under a heading that says so), what is in
  flight, the user's words about that project alone, its usage
  preferences where they differ from the defaults (under "Preferences"),
  and pointers into the project's `agent/`. The session working in a project keeps its
  file current. The toolkit's own file holds the lessons queue,
  with the ideas for new skills.
- **`now.md`, across projects and short-lived:** where the user is in
  this sitting, with the time, and dated reminders that belong to no one
  project.
- **`preferences.md`, the user's preferences:** their defaults for
  parallel work, models for subagents and review density, with what
  each choice costs, and whether they work through Claude Duet. With that
  setting On, the notes about projects are in the Doc it links instead of
  `projects/<name>.md`, `now.md` and `standing.md`, and the projects' own
  overrides are at the end of this file.
- **`standing.md`, the user's standing word:** each OK or instruction
  about how to work, across projects, quoted and dated. It changes only
  when the user gives, changes or revokes one, in their words.
- **`skills/<name>/`, the user's own skills:** private to them, and loaded in
  every project through the links `bin/personal-skills` makes. The
  `personal-skills` skill says how one is made, changed and shared.
- **`reviews/`, reviews of the setup itself:** one dated file each
  (`<date>-<topic>.md`), with what was found, what the user picked and
  what landed.
- **`private-words.txt`, what must stay out of the public toolkit repo:**
  the user's name and handles, project names, anything else, one per
  line (`#` starts a comment); a phrase matches even where a line break
  splits it. `bin/check-public` reads it.

## Advice on the layout

These are defaults, not rules. One file per project keeps parallel
sessions out of each other's way, so a fact about one project goes in its
file rather than a shared one. Add a file or a folder when the user's
needs call for one (logs a project keeps, a topic that spans projects),
and name it here.
