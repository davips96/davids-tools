# Usage preferences

How much of the user's Claude Code usage sessions spend on subagents
and reviews, and how sessions share work across projects. The global
file ("Usage preferences" and "Sessions") says how sessions act on it. A project can override any setting in a "Preferences" section of its
file in `context/projects/`; a setting it doesn't name follows this file.

<!--
This is the template. setup-toolkit, or the CHANGES.md entry that brings
it, copies it to context/preferences.md and walks the user through each
setting with the explanation below, then marks their choice. Keep the
explanations: a session reads them when it asks again or when the user
asks what a setting does.
-->

These settings govern the work that spends tokens on judgment: reading
code, reviewing it, testing by hand, taking and looking at screenshots.
Deterministic checks (unit tests, lint, scripted runs, reference
comparisons) always run, whatever is chosen here.

## Parallel work

How many subagents a session runs at once. Each subagent starts cold: it
reads the files and context it needs from scratch, and can't build on
what another one, running beside it, finds. So usage grows faster than
the work as more run in parallel. Sequential work is the least
usage-intensive, and the slowest by the clock.

- **Sequential:** the session does the work itself, or hands it to one
  subagent at a time. Least usage.
- **Some:** up to 3 subagents at once, for pieces that are clearly
  independent. More usage, quicker.
- **Wide:** up to 6 at once, whenever pieces are independent. The most
  usage, quickest.

Choice: [Sequential | Some | Wide]

## Models for small tasks

Which model a session gives subagents for small, well-defined tasks
(finding where something lives, a mechanical edit, a quick summary).
Smaller models use less usage and can miss things, so **reviewer
subagents always run on Opus**, to catch what a smaller model may have
missed.

- **Same as the session:** every subagent uses the session's model. Most
  usage.
- **Sonnet:** small tasks go to Sonnet. Less usage.
- **Haiku:** small tasks go to Haiku. Least usage, for the simplest
  tasks.

Choice: [Same as the session | Sonnet | Haiku]

## Review density

Three settings. Turning each up costs more usage and catches more;
turning it down saves usage and may let more slip through.

### Session reviews

How often a session checks its own work beyond the deterministic checks:
a reviewer subagent, reading the code back, testing by hand, taking and
looking at screenshots.

- **Light:** one review per batch of related tasks, and screenshots only
  where the user will see a change. Least usage; problems may surface
  later.
- **Standard:** a reviewer subagent on every task, and a capture of each
  visible change.
- **Thorough:** a reviewer subagent on every task, plus testing each
  change by hand with captures. Most usage.

Choice: [Light | Standard | Thorough]

### Review rounds

How many rounds one review runs: a round is a review, then fixes for what
it found. More rounds catch what the fixes broke or missed.

- **1 round:** the fixes are checked by the deterministic checks only.
  Least usage.
- **Up to 3 rounds:** a fresh review after each round of fixes, until
  nothing needs a change; what the third review still finds is fixed and
  checked, and the approach is rethought only when the findings point at
  it.
- **Up to 5 rounds:** the same, with two more rounds. Most usage.

Choice: [1 round | Up to 3 rounds | Up to 5 rounds]

### Phase-end review

At the end of each phase, Claude Code's built-in `/code-review high`
over the whole phase, which catches what per-task reviews miss across
tasks.

- **Off:** no phase-end review. Saves a large review per phase; issues
  that span tasks may go unnoticed.
- **On:** the review runs at every phase end, and its findings are
  checked and fixed. More usage.

Choice: [Off | On]

## Across projects

### Changes to another project

A project's `CLAUDE.md`, review skill and settings normally change only
from a session in that project, on an OK given there. So when a session
elsewhere (a toolkit review, a status check) proposes such a change, the
user answers twice. Claude Code never lets a session act on an OK that
another session relays, so the choice is which session makes the change.

- **Only from that project's session:** the proposing session queues the
  wording in the project's notes, and the user OKs it again in a session
  there. The session that knows the project best makes every change.
- **The session that hears the OK:** the session the user OKs the change
  in makes it itself in the other project, while no session works there,
  and notes it in that project's file. One OK instead of two; the change
  is made by a session that knows that project less well.

Choice: [Only from that project's session | The session that hears the OK]
