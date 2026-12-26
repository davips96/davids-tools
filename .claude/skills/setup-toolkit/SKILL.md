---
name: setup-toolkit
description: Sets up this toolkit for a new user, or redoes their private side. Use when someone has just cloned the repo, asks what it is or how to install it, wants to set it up, or wants to rewrite their profile or machine notes, whether they run it from Claude Code or through Claude Duet. Explains the repo, how sessions work and how the files relate to the user, checks what is already in ~/.claude, interviews the user for their private profile (global/USER.md) and machine notes (global/MACHINE.md), makes the symlinks and the private context/ repo, asks whether they work through Claude Duet and sets that up, and ends with how to work in sessions.
---

# Setting up the toolkit

A conversation with the person who just cloned this repo. It ends with
their profile and machine notes written in their words, `~/.claude`
pointing into the repo, their private `context/` repo made, and them
knowing how sessions work and how to ask where things stand.
`README.md` at the repo root is the reference; this skill is the order to
go through it in.

From here on, "the user" is the person you are setting it up for. Speak to
them as "you".

## 1. Check where things are

Before explaining anything, look, so the explanation fits what you find:

- **Where the clone is.** The tracked files name `~/Projects/davids-tools`
  in their paths. When the clone is elsewhere or renamed, say so: the
  simplest fix is moving the clone there; replacing the path across the
  repo is the other way, and it is the user's call.
- **What is in `~/.claude` already.** Check `~/.claude/CLAUDE.md` and
  `~/.claude/skills`: missing, a symlink (to where), or a real file or
  folder. Read what is there. The symlinks replace both, so their content
  needs a home first (step 5).
- **The private files.** Whether `global/USER.md`, `global/MACHINE.md`
  and `context/` exist, or an older `projects/` folder in place of
  `context/`. When they do, this is a redo: read them, and in the interview ask
  only what the user wants to change.
- **The machine.** That it is a Mac, and whether Claude Code runs in the
  desktop app (`CLAUDE_CODE_ENTRYPOINT` and `CLAUDE_CODE_DESKTOP_APP_VERSION`
  in the environment say so). Without the desktop app, say
  what that leaves: the global file, the skills and the `agent/` files
  still work, run by hand.
- **Who started this session, and where.** Claude Duet can start it in any of
  the user's projects. Then:
  - Work on the toolkit, not on the folder you were opened in: clone it to
    `~/Projects/davids-tools` when it isn't there, from the address in the
    request, and move there (`change_directory`, where the app offers it, which
    takes effect at your next turn) or use absolute paths. Leave the project
    you were opened in as it is.
  - Hold the interview through Duet: when the opening prompt gives the id of
    its channel, send the questions there with `SendMessage`, complete in
    themselves, and end the turn. Send the interview, the machine questions and
    the settings in two or three messages rather than one per topic, since each
    one waits until the user looks at their phone. Each answer comes back as a message from Duet
    quoting the user; keep their quoted words, not Duet's summary. The user can
    also answer here.

## 2. Explain the toolkit

In a few short paragraphs, in conversation, from `README.md`:

- **What it is:** a way of working where the user talks a project through
  with Claude, then Claude builds, checks and reviews it while they are
  away, and they steer from what they see.
- **Sessions:** every session works in its own project, the folder the
  user opens it in or the project they name, and spreads parallel work
  over subagents; no session starts another. The user opens a session
  wherever they want work done, at the Mac or from their phone, talks a
  new project through there (`start-project`), and the same session
  builds it.
- **Asking where things stand:** any session answers "what waits on
  me?" or "where do my projects stand?" with the `what-waits-on-me`
  skill, which reads the notes in `context/`. It changes a note only to
  correct a fact that a more direct note settles, or to remove a reminder
  it delivered.
- **How the files relate to the user:**
  - the global file is about working with "the user", whoever that is,
    and is the same for everyone who uses the toolkit;
  - their profile is about them, in their own words, and every session
    reads it at start, imported by the global file; it is private;
  - their machine notes are what sessions check before asking them a
    machine fact; private;
  - `context/` is the sessions' notes about their projects, its own
    private git repo apart from the toolkit: one file per project, which
    the session working there keeps current, and an index,
    `context/README.md`, saying what lives where. Its `standing.md`
    holds their standing OKs, which change only when they say so;
  - their own skills are in `context/skills/`, private to them and loaded in
    every project;
  - each project's `agent/` holds that project's intent, plan and their
    reports; the intent changes only with their agreement.
- **Their own skills:** what one project teaches can help the next, such as a
  way to check an animation or to write in their voice. They can ask any
  session to "make this a skill of mine". Sessions also note ideas in the
  toolkit's notes without interrupting them; a session working on the toolkit
  weighs those across projects and recommends the good ones, and the user decides.
  A skill stays private until they choose to share it.
- **Usage preferences:** how much of their Claude Code usage sessions
  spend on subagents and reviews is theirs to set, in step 7 below.
- **Claude Duet:** by default the toolkit works from Claude Code alone. When
  they follow their projects in Duet, a setting puts the notes in a private Doc
  that Duet reads, and has sessions report to the Duet channel they came from
  (step 8).
- **What needs them:** changing a project's intent, unrecoverable
  deletes, pushing to public repos, installing software. The rest Claude
  decides and tells them about.

Then ask whether they have questions before the interview, and answer
from the files.

## 3. Interview for the profile

The profile is the user's own words. Sessions quote it rather than
restate it, so collect quotes, not summaries.

- Work through `global/USER.example.md`'s sections in short numbered
  batches, one topic per batch. They can answer in a numbered list, a few
  at a time; keep the unanswered ones open and number new questions on
  from the last.
- The topics, in order:
  1. Their name and pronouns, and what they do: role, experience, what
     they build, what they would rather hand off, and which projects they are
     working on now, with their folders.
  2. What they care about most in the work, and how they like to work day
     to day (GUI or terminal, how much code they want to read).
  3. When the work happens: whether they are away most of the time, and
     where they follow sessions from (only the Mac, or their phone over
     Remote Control too).
  4. Why they give agents the autonomy they do, in their words.
  5. What agents most often get wrong with them, in their words.
  6. What they want from Claude, in their words.
  7. Their view on built work piling up untried while they are away, and
     on when a tech-debt pass is worth its cost.
  8. Small things: the greeting they open a sitting with, whether they
     are glad to do small hands-on steps (start an app, record something,
     try a build).
- When an answer is in their words, keep it word for word in quotes.
  Write your own sentence around it only to say what to do with it.
- When their old `~/.claude/CLAUDE.md` holds things about them, offer
  those as the starting point for the matching section, quoted, and ask
  whether each still holds.
- Write `global/USER.md` from the template as the answers come in, keep
  the template's opening paragraph, drop its comment and every bracket,
  and use their pronouns throughout. Then read the whole profile back and
  ask what is wrong or missing.

## 4. Machine notes

Check before asking. From `global/MACHINE.example.md`, fill in what the
machine can tell you:

- `sw_vers`, `sysctl -n hw.memsize`, `sysctl -n machdep.cpu.brand_string`
- `security find-identity -v -p codesigning`
- `DevToolsSecurity -status`
- `pmset -g custom`
- `which docker xcodebuild python3 node`, and
  `python3 -c "import PIL"` for the image library

Then ask only what the machine can't say: whether it stays awake and on a
charger while they are away, whether the lid stays open, and where to
back up the private side (`context/`, `global/USER.md`,
`global/MACHINE.md`), which has no remote: by default next to their
other backups, such as a cloud-synced Backups folder. Write
`global/MACHINE.md`, the backup folder under its "Backups" heading, drop
the template's comment and brackets, and read it back.

## 5. Give the old `~/.claude` content a home

Only when step 1 found a real `~/.claude/CLAUDE.md` or `~/.claude/skills`:

- Sort what the old `CLAUDE.md` holds: things about the user go to their
  profile (most of it was folded in during step 3), facts about the
  machine to `global/MACHINE.md`, and rules about working that they want
  to keep to a "## Their own rules" section at the end of the profile,
  where they win over the global file. Show them the sort before writing.
- Copy each skill folder from the old `~/.claude/skills` into
  `context/skills/` in the repo (`mkdir -p` it), where their own skills live.
  When the toolkit has one of that name, ask what to call theirs, and rename
  the folder and the `name` in its `SKILL.md`.
- Moving or replacing files outside the repo needs the user's yes. Ask
  once, naming each path, then move the old ones aside rather than delete
  them: `~/.claude/CLAUDE.md.before-toolkit` and
  `~/.claude/skills.before-toolkit`.

## 6. Make the links

```bash
ln -s ~/Projects/davids-tools/global/CLAUDE.md ~/.claude/CLAUDE.md
```

```bash
ln -s ~/Projects/davids-tools/skills ~/.claude/skills
```

Then the context repo. When an old `projects/` folder exists, follow
`CHANGES.md` instead, which moves it with its history.

```bash
mkdir -p ~/Projects/davids-tools/context/projects && git -C ~/Projects/davids-tools/context init
```

Copy `global/CONTEXT.example.md` to `context/README.md`, drop its comment,
and set "Toolkit version seen" to the version of the newest entry in
`CHANGES.md`, so a new user isn't told about changes from before they
arrived. Write `context/now.md` and `context/standing.md` as the index
describes them, each a heading and a line saying what it holds, and
commit the three in `context/`.

Then ask what must never reach the public repo: their name and handles,
their project names, anything else. Write each on its own line in
`context/private-words.txt` and commit it;
`~/Projects/davids-tools/bin/check-public` reads it to check the repo
before anything is pushed. Run it once to see it pass. A hit in a file the
toolkit came with is an everyday word, not a leak: make that line more exact,
such as a full name or a handle.

When `context/skills/` holds skills from step 5, take each one in, which commits
and links it, and adds its name to those words: `~/Projects/davids-tools/bin/personal-skills add <name>`.

Then the sync, a SessionStart hook in `~/.claude/settings.json` that
fast-forwards the checkout to `origin/main` whenever a session starts,
so a change merged on GitHub is what the next session runs. It adds
itself once, leaving the user's other settings as they are:

```bash
~/Projects/davids-tools/hooks/install.sh
```

Check the links with `ls -la ~/.claude`, and `ls -la ~/.claude/skills/` when
they have skills of their own, and the hook with `jq .hooks
~/.claude/settings.json`. Then `git -C ~/Projects/davids-tools
check-ignore global/USER.md global/MACHINE.md context/README.md` must
list all three: the private side stays out of the repo.

## 7. Usage preferences

When `context/preferences.md` exists, this is a redo: ask only which settings
the user wants to change. Otherwise copy `global/PREFERENCES.example.md`
there and drop its comment. Then walk the user through its first six settings
(the seventh, Claude Duet, is step 8), numbered, one question each, in their
order: parallel work, models for subagents,
the three review-density settings (session reviews, review rounds, phase-end
review), and changes to another project (whether the session the user OKs a
change in may make it in another project's own files). For each, say what
each choice does and whether it uses more or less usage (for the last, what
it trades: one OK instead of two, made by a session that knows that project
less well), from the file's explanations: usage grows faster than the work as
more subagents run in parallel, so sequential is the least; they can have
each piece matched to a model (Sonnet for well-described work a check can
prove, Opus for the rest), while reviewer subagents always run on Opus to
catch what another model missed; and each review setting turned down saves
usage and may let more slip through, turned up costs more and catches more.
Tests and scripted runs always run. Mark each answer on its "Choice:" line
(the default its opening names when they skip one), and tell them a project
can differ: its session records the override in that project's file. Commit
the file in `context/`.

## 8. Claude Duet

Ask whether they want to follow their projects through Claude Duet, with what
the "Claude Duet" setting in `context/preferences.md` says each choice does. It
is Off unless they say otherwise; when Duet started this session, say that On is
the choice made for them. Off: mark it and go on. On: follow "Turn it on" in
`skills/work-with-duet/setting-up.md`, which has them let Duet start sessions on the
Mac, makes the Doc, asks when Duet should check on their sessions, marks the setting
and hands Duet its texts. The projects they are working on now get their tabs.

## 9. Check it loads

This session read its instructions when it started, so it can't show the
change. Ask the user to open a new session in any folder, or to have Duet start
one, and ask it: "What is the heading of your user instructions, and who is the
user?" The answer names "Working with the user" and then them, from their profile.
When it doesn't name them, check that `~/.claude/CLAUDE.md` is the
symlink and that `global/USER.md` is where the import line in
`global/CLAUDE.md` says.

## 10. Working with sessions

Tell them how, from `README.md`'s "Working with sessions": open a
session in a project's folder for work there, or anywhere to ask "what
waits on me?" or to start a project. With Claude Duet On, tell them the
README's "Using Claude Duet" instead: they ask for work in a project's channel,
hear there when it is done, and answer there; the Mac has to be awake with Claude
Desktop open for sessions that run on it. Then the setup is done: recap what was
written where, that every private file stays out of git, and, with Duet On, that
Duet's cards wait for them to accept.

Make the first backup of the private side, to the folder named under "Backups" in
`global/MACHINE.md`. When Duet started this session, send the recap to its channel
too, as `skills/work-with-duet/SKILL.md` describes under "The closing summary".
