# Intent

What this toolkit is for. It changes only with the user's agreement, like
any project's `agent/INTENT.md`.

## The problem

The user wants to talk a project through with Claude and then have Claude
build it to their standards while they are away, without reading the
code. Two kinds of attempt showed where this breaks:

- **Alignment through documents is slow.** Capturing intent as claims for
  the user to review takes more of their time than the work it saves, and
  reviewing a draft invites accepting it without weighing it. A
  conversation, read back at the end, aligns faster.
- **Specifying everything isn't the lever.** A process that prescribes how
  every file is laid out grows faster than the work it governs. Claude
  organizes well on its own; what it lacks is knowledge (who the user is,
  what past projects taught) and tools (ways to check its own work).

## Who it is for

- **The user**, who directs: they set the parameters, have the final
  call, and steer from what they see.
- **Claude Code sessions** on their machine, which read the global file
  and load the skills.
- **Claude Duet,** for a user who works through it: it starts sessions from the
  user's channels and tells them the results there. It works the sessions but
  not the files on the Mac, so it learns where things stand from a Doc that
  sessions keep. The toolkit serves someone who works only in Claude Code and
  someone who works only through Duet equally well.
- **Anyone the user shares it with.** The shared side names no person and
  no project, so another person clones it, runs `setup-toolkit`, and gets
  their own private side.

## What it is

- **A global file** (`global/CLAUDE.md`, symlinked as `~/.claude/CLAUDE.md`)
  with what every session in every project needs: how to work with the
  user, what needs their approval, the sessions and where memory lives,
  the named parts of a project's `agent/`, how projects run, and the
  writing standard.
- **The user's profile** (`global/USER.md`, private), which the global
  file imports: who the user is, in their own words.
- **Machine facts:** macOS quirks that hold on any Mac (`global/MACOS.md`)
  and the user's own machine (`global/MACHINE.md`, private).
- **Skills** (`skills/`, symlinked as `~/.claude/skills`), each carrying
  knowledge for one situation: `what-waits-on-me` for a status report read
  from `context/`; `start-project` for the conversation that starts, extends
  or onboards a project, with the base for each project's review skill;
  `manage-subagents` for running a large task as pieces built in parallel;
  `finish-session` for ending a session and merging beside others;
  `personal-skills` for the user's own skills;
  `work-with-duet` for a user who works through Claude Duet, with how a project
  is started from there;
  `tech-debt-pass` for a review of existing code when the user asks.
- **The user's own skills** (`context/skills/`, private): what their projects
  taught, reusable in the next ones. Like the usage preferences, they are the
  user's to shape and part of the setup. Sessions queue ideas for them, a session
  on the toolkit weighs those across projects and recommends, and the user decides,
  also on whether one is ever shared.
- **A machine lock** (`bin/machine-lock`): one queue across every
  session on the machine, so heavy, timing-sensitive work runs alone
  while light work carries on.
- **A setup skill** (`.claude/skills/setup-toolkit/`, run from this repo)
  that explains the toolkit, interviews the user for their profile and
  machine notes, and makes the symlinks.
- **A `context/` directory, its own private git repo** that this repo
  ignores: the sessions' notes about the user's projects, one file per
  project so parallel sessions rarely touch the same file, an index
  saying what lives where, and the user's standing OKs. Its layout is
  advice that sessions reshape around the user's needs.
- **A Claude Duet setting, off by default.** With it on, the notes about
  projects live in a private Claude Doc with a tab per project instead of
  `context/`; a session saves there and then tells the Duet channel that started
  it; and Duet works by texts the toolkit hands to it (`duet/handover.md`).
- **Usage preferences** (template `global/PREFERENCES.example.md`, the
  user's copy in `context/preferences.md`, project overrides in each
  project's file): how much work runs in parallel, how each subagent's
  model is chosen, and how dense reviews are, each explained with what it
  costs, so the user trades usage against quality knowingly.
- **A `CHANGES.md` with a semantic version per release** that a session
  reads after the toolkit updates, so the user knows which version they
  are on and how big each update is (major needs them to act, minor
  changes behaviour, patch fixes), hears what changed since the version
  they last saw, and their private side follows.

## How it should feel to the user

They open a session in a project, or ask for one in a Claude Duet channel, say "spin up the X project" or
"carry on with Y", and get a partner: both suggest, Claude pushes back on
contradictions, and they have the final call. Then that session runs the
project as the manager of its subagents: it sizes each task, does the
small ones itself, and divides the large ones by what depends on what,
with each piece on the model that suits it, so the work keeps its quality
and takes less time, and less usage where it can. It asks
only what only they can answer, and keeps captures of the work for them to
see when they ask.
Every session works in its own project and keeps that project's notes in
`context/` current, writing down only what its tools can't show the next
session: their words, what waits on them, and what was checked and how it
came out. So no session has to remember what another one said, and none
manages the others. When they want the big picture, any session answers
"what waits on me?" from those notes, or Duet does from the Doc. A session is
finished when its task is done, what the next session or Duet needs is saved in
its one home, and a user who asked for it in Duet has heard about it there.
They talk to a project's session to start a project and for design conversations
that change what gets built, directly or through Duet. When the talk is held
through Duet, the session that receives it is responsible for the intent: it
directs Duet's interview, round by round, until the intent meets what the toolkit
asks of one and the project can be started.

## Principles

- **Instructions carry knowledge and tools, not guardrails.** A rule earns
  its place when it holds something Claude can't know (the user, past
  lessons) or gives it a way to check its work.
- **Common names, flexible forms.** Every project has the same parts of
  `agent/`; how each is laid out inside is the writing session's call.
- **Checks before features, evidence over claims.** Each project's first
  phase builds its tests, lint and a way to see and capture the product.
- **Principles from outside practice, not its machinery.** Code review at
  large scale informs the review loop's bar, convergence and fixing at the
  source; its scale machinery stays out.
- **Fix at the source.** A lesson that repeats goes into the skill, lint
  rule or instruction file that would have prevented it, and a new skill is
  added when a pattern has proven itself across projects.
- **Shared and private stay apart.** What is about the user, their machine
  or their projects lives in git-ignored files or their private Doc; the
  tracked files hold only lessons, so the repo can be shared as it is.
- **One home per fact.** What builds a project lives in its repo, what the user
  and Duet need lives in the notes, and what is true of the user or the machine
  lives on the Mac.

## Out of scope

- Organizations of agents with roles and tiers: one session leads its own
  subagents, one level deep, and divides work by piece, not by role.
- Unattended-session machinery: a session running without the user is
  the normal case.
- A session that manages other sessions, and the handovers a
  long-running one needs when its context wears out.
- Prescribed file layouts for planning and reporting.

## Done looks like

The user opens a session wherever they need something, in Claude Code or
from a Claude Duet channel, starts, onboards and builds projects in conversation
with that project's session, and asks any session, or Duet, what waits on them,
without explaining the workflow. A newcomer gets there from a clone and one run of
`setup-toolkit`, run in Claude Code or started from Duet.
