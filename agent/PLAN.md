# Plan

## Where things stand

The toolkit is in use, and Phase 4 is written with first tries pending:
every conversation the user opens is the main agent, in Claude Code or
Claude Duet. Projects run on the `agent/` files, and the lessons from use
are folded into the global file and the skills. The repo is ready to
share: the user's profile, their machine notes and `projects/` are private
and git-ignored, the tracked files name no person or project, and the
`setup-toolkit` skill sets up a newcomer.

Phase 4 is written but not yet exercised: the next step is the user's
first tries, listed there. Otherwise the next session starts on "Later"
below, or on whatever lesson is queued for this repo.

## Phase 1: the first write (done)

- [x] Global file written around the sessions, the named parts of
  `agent/`, how projects run, and what needs the user's approval.
- [x] `start-project` skill with three ways in and the review base.
- [x] `projects/` git-ignored; project-specific machine facts kept there.
- [x] This repo's intent and plan in the shape every project uses.

## Phase 2: first use (done)

- [x] Two onboardings of existing projects, tracked by the main agent.
  Done when both have `agent/INTENT.md` read back to the user and a fresh
  session in each finds "what's next" in `agent/PLAN.md`.
- [x] Fold what the onboardings taught into the global file and
  `start-project`.
- [x] Drop standing project owners: the main agent starts work sessions
  nested under itself, with one writer per project at a time.
  Note: an owner can't start sessions when another session messages it,
  and the repo files already carry a project's context, so a standing
  owner added a hop and gave nothing for it.
- [x] Make Claude Code's built-in `/code-review high` each phase's final
  check, and add `tech-debt-pass` for reviews of existing code on request.
  Note: run automatically whenever work went idle, a tech-debt pass
  looped, so it runs only when the user asks.
- [x] `main-agent-succession`, for handing the main agent's work to a
  fresh session when its context has drifted. Retired in Phase 4.

## Phase 3: ready to share (done)

- [x] Split the global file: the user's profile moves to the private
  `global/USER.md`, which the global file imports; `global/USER.example.md`
  is its template.
- [x] Split the machine notes: `global/MACOS.md` holds what is true on any
  Mac, the private `global/MACHINE.md` the user's own machine, with
  `global/MACHINE.example.md` as its template.
- [x] Every tracked file says "the user" and names no project.
- [x] `README.md` for a newcomer and their agent, and the `setup-toolkit`
  skill.

## Phase 4: every conversation is the main agent, and Claude Duet

- [x] The global file's "Sessions and memory": every conversation the
  user opens is the main agent; it answers from its tools first, then
  from `projects/`, and records only what the tools can't give back. Work
  sessions leave their report in their last message and the top of the
  plan, so any conversation can check it.
- [x] Claude Duet stands in for the Code tab: it reads the files through
  the folder access the user allows, and writes `projects/` through a
  Claude Code session. README "Using Claude Duet", `setup-toolkit` and
  the intent updated.
- [x] `main-agent-succession` retired: with no long conversation, there
  is nothing to hand over.
- [ ] Exercised by the user (written, not yet tried):
  - a fresh Code-tab conversation answers "what waits on me?" from the
    tools and `projects/` without being told where to look;
  - Duet set up as the README says, then asked the same; and whether its
    folder access can write, and whether it can start a Claude Code
    session in a given folder on the Mac. The Duet facts come from its
    help article and launch post (2026-12), not from a try;
  - the old pinned main agent unpinned and archived by the user once a
    new conversation has shown it picks up from the files.

## Later

- A new project started from an empty folder, to exercise the new-project
  way in.
- A cutting pass on the global file once it has been used across projects.
- This repo has no `CLAUDE.md` or review skill of its own. It needs a
  conversation with the user about what bar an instructions repo wants.
- The paths in the tracked files assume the clone lives at
  `~/Projects/davids-tools`. A clone elsewhere, or a rename, means
  replacing that path across the repo.

## Set aside

Nothing.
