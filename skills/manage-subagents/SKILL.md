---
name: manage-subagents
description: How a session runs a large task as the manager of its subagents - splits it into pieces, maps what depends on what, plans rounds that run in parallel, picks Opus or Sonnet for each piece, writes the briefs and checks what comes back. Use when a task has several pieces that can each be built and checked on their own, when an audit or wide reading is more than one context holds, when the user asks to split, parallelize or speed up a big task, or before handing any subagent something to build.
---

# Managing subagents

For a large task: several pieces that can each be built and checked on their
own. For one side piece of a smaller task, sections 4 to 6 are enough. The
session owns the plan, the pieces that depend on each other, the integration
and the result; subagents own pieces. The user's preferences ("Parallel
work", "Models for subagents", "Session reviews") set the limits.

Splitting buys time. It saves little usage, and quality comes from the
briefs and the checks, so spend the effort there. When "Parallel work" is
Sequential it buys no time either: build the pieces yourself in order, and
hand one off only to spare your context.

## 1. Map the pieces

Write a table in the current phase of `agent/PLAN.md`, one row per piece:
what it delivers, the check that proves it, what it needs first, the
files it owns, its model, and its rough size.

- **Split by what a worker has to know,** not by role: a piece carries its
  own code, tests and docs, since handing a feature from a planner to a
  coder to a tester makes each one read it all again.
- **One owner for each file, and for each cause and its effect** (a
  movement and the moment it hits, a format and its reader): split between
  two workers, each half passes alone and they fail together.
- **A piece needs another** when it uses its result, edits the same file
  or shares its build folder. A worktree with its own build folder
  removes the last one. "It is tidier in order" is not a need.
- **Join pieces that are too small:** a worker reads in about 75k tokens
  before it starts, so a piece of a few minutes goes with a neighbour or
  stays with the session. Several small looks (images, files) go to one
  worker.
- **A chain stays whole.** Work where each step depends on what the last
  one showed (tuning, tracing a bug) is one piece, however long.

## 2. Lay the ground first

Round zero is what every piece leans on, built before the workers start:

- the shared helpers and interfaces;
- **the check itself.** When the result is judged by eye, build a tool
  that measures what can be measured, since wide work without one repeats
  the same fault in every piece;
- a faster check, when each worker would wait on a slow one.

Commit it before the first worker starts, and each landed piece before the
ones that need it, since a worktree holds only what is committed.

## 3. Run the rounds

- **Start every piece whose needs are met, longest first,** up to the
  "Parallel work" limit (a reviewer counts toward it), and start the next
  as soon as its own needs land rather than when the whole round ends.
- **The session works too:** it takes the piece on the main chain or
  prepares the next briefs while workers run.
- **Size the round to the usage left.** Where the session tools show plan
  usage, read it before each round, and keep enough for the integration
  and the review: workers cut off by the limit pay again to reload.
- **Share the limits.** When another session runs subagents at the same
  time, use at most half of "Parallel work", and at least one, since all
  share one usage window. Runs that need the Mac's screen, GPU or a window
  go one at a time.
- **Count the lock.** Heavy commands queue (`machine-lock`), and a hold
  doesn't keep a session's own subagents apart, so under one, give heavy
  steps to one subagent at a time. When most of a piece is one heavy command,
  more workers wait in line instead of finishing sooner.

## 4. Pick the model

When "Models for subagents" is one of the "Matched" choices, ask two things:
is the brief exact, and will a check catch a wrong result?

- **Sonnet, when both are yes:** a feature or fix with a settled design
  and tests; a mechanical change across files; data or files in a set
  format; finding and listing facts with their file and line; docs that
  follow a finished change.
- **Opus, when either is no:** open design and tuning; what the user
  judges by feel or by eye; concurrency and engine internals; a bug
  whose cause is unknown; fixes for review findings, which can be wrong;
  instructions every session loads; integration.
- **Haiku, when the choice allows it,** for finding where something lives
  or a quick summary.
- **Every reviewer runs on Opus.**
- **A well-written spec can still describe hard work.** When unsure, Opus.
- **A Sonnet piece that fails its check** goes back once when the brief was
  at fault, with the brief fixed; otherwise to Opus, with what was tried.
  Leave the effort level alone: Sonnet at a high level costs about as much
  as Opus at a low one, and does hard work less well.
- Name the model in every Agent call, since a call without one runs on the
  session's.

## 5. Write the brief

A worker sees the global file and the project's `CLAUDE.md`, not the
conversation (Explore and Plan agents see neither file, so a piece that
builds goes to a general-purpose one). Give it:

- **the goal and why,** with the user's words where they judge the result;
- **the files it owns** and what to leave alone;
- **what is known and what is a guess,** marked as such, with "check this
  first" on each guess: a worker builds on a wrong cause without
  noticing;
- **every check by name and command,** how often to run the slow ones, and
  what passing looks like; for new tests, what each must prove, since a
  test that passes on wrong code hides the fault;
- **what to do when a fix lies outside its files:** finish the rest, leave
  that part alone, and name it in the report;
- **where to work:** its own worktree and build folder, committing there.
  Make the worktree yourself from the session's branch
  (`git worktree add <path> -b <branch> <session's branch>`) and give its
  path: the Agent tool's own worktree isolation starts from the remote's
  default branch, without round zero;
- **the report:** what changed, the check's output, assumptions, and what it
  did not do, look at or test. Long material goes in a file whose path the
  brief gives.

## 6. Check what comes back

- **Go by the evidence, not the summary:** run the piece's check or read
  its output, and read the diff. Look yourself where the worker says it
  did not.
- **Merge one piece at a time,** with the full check after each merge that
  could reach it. When the check is slow, merge a few and check once, and
  on a failure take them one by one. While workers still run, take that
  check with `machine-lock run`, not under a `hold`, which would let their
  heavy commands through beside it.
- **See the whole at once** when pieces share a look or a feel: side by
  side, against what the user asked for. No worker saw it.
- **Review** as "Session reviews" says. Small related pieces of one round
  count as one task, up to about 500 changed lines. The reviewer gets the
  request and the diff, not the worker's verdict.
- **When two pieces fail the same way,** fix the brief or the check before
  starting more.

## 7. Leave a trace

Tick each row in the plan with its result. At the end, add one line to the
lessons queue in `context/projects/davids-tools.md`, starting "Model
split:": the project, how many pieces each model took, which came back for
rework, and why. A toolkit session tunes the split from these lines.
