---
name: personal-skills
description: The user's own skills, private to them and loaded in every project - how an idea for one is queued, how the ideas are weighed and recommended, and how a skill is made, changed, removed or shared. Use when the user asks to make, change, remove or share a skill of their own, when a project has taught a method that others could use, when weighing the skill ideas in the toolkit's lessons queue, or when the SessionStart hook prints a "Toolkit skills" line.
---

# The user's own skills

The user's projects teach methods that their next projects can reuse. Those
become skills of their own: in `~/Projects/davids-tools/context/skills/<name>/`,
so they are private and have the history and backup of `context/`, and linked
into the toolkit's `skills/`, so every project loads them. The user decides which
skills exist. "The toolkit's notes" below are its file in `context/projects/`, or
its tab in the Doc when Claude Duet is on.

## Queue an idea

When work in a project teaches a method that would help in others, add a line to
the lessons queue in the toolkit's notes and carry on, without offering it to the
user: one project can't tell what helps the others, and an offer from each session
is noise.

- **Worth a line:** it took trials, measurements or the user's corrections to
  find, and it would hold in a project about something else, or in the next one of
  this kind. What is true of one project goes in that project's files.
- **The line:** "Skill idea: <what it would teach>", the project, the date, what
  showed that it works, and the files that hold it now.
- When the queue already has that idea, add your project and what it showed to
  that line.

When the user asks for a skill themselves, that is the decision: go to "Make one".

## Weigh the ideas

This is for a session working on the toolkit, one doing the steps of an update,
or one the user asks. Take each "Skill idea" line:

- **Recommend it** when it would help across projects (a second project met it, or
  the user's words or plans name more work of that kind), what it teaches is
  settled, and a session wouldn't know it without the skill. When one of their
  skills already covers the subject, recommend adding to that one.
- **Let it wait** when one of those is missing. Say on the line what it waits for.
- **Drop it** when it belongs to one project, after making sure that project has it.

Put all you recommend in one numbered question under what waits on the user in
the toolkit's notes, and in your closing report: what each skill would teach, what
it is drawn from, and where it would have helped. On a no, take the line out of the
queue and keep the user's words with their decisions, so it isn't recommended
again.

## Make one

1. Write `context/skills/<name>/SKILL.md`, in the toolkit's main checkout. Its
   `description` says what it holds and when to use it, with no ": " or " #" in it,
   since the app drops a description it can't parse. Write the method, the numbers
   and the checks so they hold in any project, and copy in the scripts or examples
   it needs, since a project's files can move.
2. Run `~/Projects/davids-tools/bin/personal-skills add <name>`. It commits and
   links the skill, and keeps its name out of the public repo.
3. Check it: start a fresh subagent on a small task of that kind, in another
   project, with the path of the `SKILL.md`, and fix what it had to guess.
4. Take the idea out of the queue, and point the project it came from to the skill
   where its own docs repeat it.
5. Make the backup, and tell the user what the skill does and when it loads.

**To change one,** edit it in `context/skills/` and commit it there. When work
shows that a skill is wrong, the session that finds out corrects it and says so in
its closing report.

**To remove one,** on the user's word: `git rm` it in `context/`, commit, and run
`bin/personal-skills`, which drops the link. The history keeps it.

## Share one

A skill stays private until the user says to share it and with whom, so don't
suggest it. Then read it through first: take out names, quotes, projects and paths
of theirs, and check the licence of anything that came from someone else. Show the
user what will leave their Mac before it does.

- **With a person:** give the user a copy of the folder to send. The other person
  puts it in their own `context/skills/` and runs `bin/personal-skills add <name>`,
  or asks a session to.
- **With everyone who uses the toolkit:** it becomes a change to the toolkit, as
  the repo's `CLAUDE.md` says: the folder in `skills/`, its line in `.gitignore`,
  its row in the `README.md` and a `CHANGES.md` entry. Take its name out of
  `context/private-words.txt` first, and once the change is merged, remove the
  copy in `context/skills/`, since the toolkit's loads in its place.

## A "Toolkit skills" line at the start

The hook names one of the user's skills that isn't backed up or can't load. Do what
it says after the user's request, unless the request needs that skill. Renaming one
is the user's choice, so ask which name they want.
