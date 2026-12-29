# Usage preferences

How much of the user's Claude Code usage sessions spend on subagents
and reviews, and how sessions share work across projects. The global
file ("Usage preferences") says where sessions look.
A project can override any setting in a "Preferences" section of its
file in `context/projects/`; a setting it doesn't name follows this file.
An unmarked setting, or a missing file, means: Sequential, Same as the
session, Standard, 1 round and a second when needed, phase-end review On,
Only from that project's session, and Claude Duet Off.

<!--
This is the template. setup-toolkit, or the CHANGES.md entry that brings
it, copies it to context/preferences.md and walks the user through each
setting with the explanation below, then marks their choice. Keep the
explanations: a session reads them when it asks again or when the user
asks what a setting does.
-->

The first five settings govern the work that spends tokens on judgment: reading
code, reviewing it, testing by hand, taking and looking at screenshots.
Deterministic checks (unit tests, lint, scripted runs, reference
comparisons) always run, whatever is chosen here.

## Parallel work

How many subagents a session runs at once. Each subagent starts cold: it
reads the files and context it needs from scratch, and can't build on what
another one, running beside it, finds. So usage grows faster than the work as
more run in parallel. Sequential work is the least usage-intensive, and the
slowest by the clock. Whatever the choice, a session splits a task only when
its pieces are independent, and runs at most half as many at once, but at
least one, while another session runs subagents too, since all share one
usage window.

- **Sequential:** the session does the work itself, or hands it to one
  subagent at a time. Least usage.
- **Some:** up to 3 subagents at once, for pieces that are clearly
  independent. More usage, quicker.
- **Wide:** up to 6 at once, whenever pieces are independent. The most
  usage, quickest.

Choice: [Sequential | Some | Wide]

## Models for subagents

Which model a session gives each subagent. Sonnet costs half of what Opus
does for the same amount of text, and holds up on well-described work that
a test or a tool can check; on open or hard work it misses more, and
redoing a piece costs more than it saved. **Reviewer subagents always run
on Opus**, to catch what another model missed.

- **Same as the session:** every subagent uses the session's model. Most
  usage, nothing to weigh.
- **Matched to the piece:** Sonnet when the brief is exact and a check will
  catch a wrong result (a settled feature with tests, a mechanical change,
  finding facts in files), and Opus for everything else. Less usage.
- **Matched, with Haiku for lookups:** the same, and Haiku finds where
  something lives or makes a quick summary. Least usage, for work where a
  miss is cheap.

Choice: [Same as the session | Matched to the piece | Matched, with Haiku for lookups]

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
  visible change. The one exception is a small change whose whole effect a
  deterministic check proves (a value, a rename, a typo), in a released
  product too; a change to logic or to instructions always gets a reviewer.
- **Thorough:** a reviewer subagent on every task, plus testing each
  change by hand with captures. Most usage.

Choice: [Light | Standard | Thorough]

### Review rounds

How many rounds one review runs: a round is a review, then fixes for what
it found. More rounds catch what the fixes broke or missed.

- **1 round:** the fixes are checked by the deterministic checks only.
  Least usage.
- **1 round, and a second when needed:** a second review only when the fixes
  change how something works (logic, or what an instruction tells a session
  to do). In two weeks of real reviews, a first round found a real fault in
  33 of 70, a second in 6 of 41, 4 of them made by the first round's fixes,
  and a third in 1 of 9.
- **Up to 3 rounds:** a fresh review after each round of fixes, until nothing
  needs a change; what the third review still finds is fixed and checked, or
  answered with evidence that it is wrong and named in the report, and the
  approach is rethought only when the findings point at it.
- **Up to 5 rounds:** the same, with two more rounds. Most usage.

Choice: [1 round | 1 round, and a second when needed | Up to 3 rounds | Up to 5 rounds]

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
user answers twice. An OK that another session only reports never counts,
so the choice is which session makes the change.

- **Only from that project's session:** the proposing session queues the
  wording in the project's notes, and the user OKs it again in a session
  there. The session that knows the project best makes every change.
- **The session that hears the OK:** the session the user OKs the change
  in makes it itself in the other project's main checkout, commits it, makes
  the backup that project's `CLAUDE.md` names, and notes it in that project's
  file. It queues the wording instead while a session works in that project
  or a worktree of it, or its checkout has uncommitted changes. One OK
  instead of two; the change is made by a session that knows that project
  less well.

Choice: [Only from that project's session | The session that hears the OK]

## Claude Duet

Whether the user follows their projects through Claude Duet. Duet can't read
files on the Mac, so what one session learned reaches it, and the user, only
when sessions put it where Duet can see it.

- **Off:** sessions keep their notes in `context/`, and the user hears about
  finished work in the session. For someone who works in Claude Code, also
  when they sometimes start a session from Duet.
- **On:** the notes about projects live in a private Claude Doc, one tab per
  project, that Duet reads too. A session Duet started saves there, then tells
  the Duet channel it came from that it is done or needs an answer. Once a day,
  a session archives the finished ones from earlier days, which the user can
  reopen; choosing On is their OK for that. Asking where things stand
  is then a question for Duet. It needs the Claude Docs connector on, in Claude
  Code and in Duet, and two texts that Duet applies once the user accepts them.

With it On, Duet looks at open sessions at set times and tells the user what
finished or needs them, and it looks sooner at a session it has just passed their
words to. Checking more often means hearing sooner and uses more of Duet's usage.
The defaults are the values below. Hours are in the user's own time zone.

Finished sessions leave the user's lists in Duet and on the Mac in one of two ways. The
user can reopen any of them, and one they want to keep stays open either way.

- **ask first:** once its questions are answered, Duet offers to archive it by name, and
  it goes on the user's yes.
- **archive without asking:** once its task is done, everything is saved and nothing goes
  on in it, Duet archives it and says so in one line, and the daily tidy takes it off the
  Mac's list. Questions it leaves, such as whether to merge its PR, are in the notes, and
  another session takes the answers. The line holds the user's own words for it, with the date, since they are the
  yes for every session after that.

After a change here, a session hands Duet its texts again.

Choice: [Off | On]
Doc: [the notes Doc's link, when On]
Check times: every 3 hours, 7:47 AM-10:47 PM
Follow-ups: 15, 45 and 90 min
Finished sessions: ask first
