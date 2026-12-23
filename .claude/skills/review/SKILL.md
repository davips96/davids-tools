---
name: review
description: How a change to this toolkit (the global file, skills, README, CHANGES.md, hooks and bin tools) is reviewed - the loop between the implementing session and a fresh reviewer subagent, and the bar an instructions repo is held to. Use when a toolkit change is ready for review, when acting as its reviewer, or when a review finding keeps coming back.
---

# Reviewing a toolkit change

## The loop

- The implementer checks its change first (the repo's `CLAUDE.md`,
  "Checking it") and hands the reviewer the evidence: `bin/check-public`
  output, the global file's size before and after, and any commands it
  ran.
- The reviewer is a subagent with fresh context, given this skill, the
  diff (`git diff main...HEAD` or the working tree) and the request it
  answers, in the user's words where there are any. It reads the changed
  files whole, and greps the rest of the repo for each section name,
  path or rule the change touches.
- The implementer messages the same reviewer for each later round; from
  the second round on, it reviews the diff since the commit it last
  reviewed.
- Each finding names the file and line and says why it matters. It is
  labelled **important** (the bar says it needs a change), **nit** (taste;
  noted, no new round) or **pre-existing** (older than the change; noted
  for the plan).
- The loop ends when a review has no important findings, or when the rounds
  the user's "Review rounds" preference allows are used up. The implementer
  fixes each important finding or answers it with the evidence that it is
  wrong, in the last allowed round too, and checks the fixes.
- A finding the reviewer makes again and again is fixed at its source:
  this skill, `bin/check-public`, or the repo's `CLAUDE.md`.

## What the reviewer checks

- **The writing standard** (the global file's "Writing standard"): "when X,
  do Y", present tense, one idea per entry, the reason in one clause,
  incident narrative kept out of the files.
- **Nothing personal in tracked files:** no name, handle, project name or
  quote of the user's, and no fact that only fits their machine.
  `bin/check-public` catches the listed words; the reviewer catches the
  rest (a description that identifies a project, a quote).
- **Each rule is actionable:** a session that meets the situation can
  tell from the rule alone what to do, without the history behind it.
- **No contradiction or duplicate** across the global file, the skills,
  `README.md`, `CHANGES.md` and the templates in `global/`: each fact has
  one home and the others point to it.
- **Load cost:** what every session needs goes in the global file, which
  every session in every project loads; what one situation needs goes in
  a skill or a tool's `help`, loaded on demand; what only toolkit work
  needs goes in the repo's `CLAUDE.md`. The global file holds 200 lines at
  most (`bin/check-public` refuses more), so a new rule there replaces or
  shortens an old one.
- **The `CHANGES.md` entry:** present for every change, its version
  bumped by the biggest change (major, minor, patch as the header says),
  "Tell the user" in the user's terms, and steps that each say when to
  skip them.
- **Both kinds of user:** with the "Claude Duet" setting Off, a session
  behaves as if the Duet side didn't exist; with it On, no rule sends a note to
  `context/` that belongs in the Doc, and a changed `duet/handover.md` has its
  step in the `CHANGES.md` entry.
- **References resolve:** every section name, file path, skill name and
  command a change mentions, or that pointed at text the change moved, still
  exists under that name. Projects' own files cite the global file's
  "Sessions, subagents and context", "Usage preferences", "Heavy work and the
  machine lock", "How projects run" and "Working without the user", so those
  headings stay.
- **A rule removed or moved still has a home:** compare the old file
  with the new one, and find each dropped rule in its new place.
- **No model identifiers** in tracked files; model families by name are
  fine where the user's preferences choose between them.

## The bar

A finding is **important** when a session following the files would act
wrongly, or the user would be misled by what a session tells them:

- a rule that contradicts another, or that a session can't act on;
- a reference that no longer resolves;
- a rule lost without a new home;
- something personal in a tracked file;
- a `CHANGES.md` entry missing, mis-versioned, or with a step that can't
  be skipped when already done;
- a script change that breaks a command or its exit status.

Everything else is a nit.
