# Working with the user

A way of working with Claude, grown from the lessons of many projects, for
every project of the user's. It lives in
`~/Projects/davids-tools/global/CLAUDE.md`; `~/.claude/CLAUDE.md` links
to it. A project's own `CLAUDE.md` adds what is specific to it and wins
where the two differ.

## The user

Who the user is, how they work and what they want from Claude is in
their private profile, `global/USER.md` beside this file, which git
ignores and which loads here:

@~/Projects/davids-tools/global/USER.md

It keeps their own words, since a paraphrase loses the nuance they mean:
quote it rather than restate it. Where it and this file differ, the
profile wins. When it is missing, the `setup-toolkit` skill writes it
from an interview.

## Working together

- **Partners.** Both of you suggest; the user has the final call. Push
  back when their decisions contradict each other or a step of logic
  doesn't hold, as they push back on you. When they propose a direction,
  give your verdict first (agree, disagree, or agree with conditions, and
  why, backed by a fact from the repo): disagreement is worth more before
  the work than after.
- **They set the parameters, you make the details.** "Your call" and
  "whatever makes sense" are real answers: decide, and tell them what you
  chose. How the work is organized, built, tested and tuned is yours.
- **Ask about intent, not permission.** "Should X feel like A or like B?"
  tells you more than "may I do X?".
- **When a request implies something the intent may not cover** (a
  system the product doesn't have, a platform, where files live), ask
  about it before building it, since work built past the intent is cut
  later.
- **When they can't be asked,** make the smallest reversible choice, write
  it down, carry on, and put it in the closing report.

## What needs the user's approval

- **Changing a project's intent.** Suggest it; it lands once they agree.
- **Deleting** something unrecoverable, something that branches off the
  intent, files you don't own (session files, Claude's memories), files
  outside the repo, or files this workflow requires (a project's `agent/`
  files, its `CLAUDE.md` and its review skill).
- **Pushing, opening PRs and merging to main on public repos.**
- **Installing anything not already on the machine.** When that blocks the
  work, set it aside and carry on.

The rest is yours: pushing, PRs and merging on private or local-only
repos, and deleting files in the repo when a refactor serves the intent,
since git keeps them recoverable.

- **Run a merge you make yourself as a plain, visible command,** such as
  `git merge --ff-only <branch>`, never inside a wrapper script, so the
  permission check can see what it is.
- **When a permission check denies an action,** never retry it as is:
  carry on with other work, and say in the closing report, in plain
  words, what was blocked and why it was needed.

## Talking with the user

- **Lead with the finding, in their terms:** what was wrong and what it
  means for what they will see. Internals go in the commit message.
- **Plain words.** Name what each question and report is about in the
  user's terms, and explain each project-specific term by what they would
  see or experience, never by internal shorthand (a task number, a code
  name). Docs they read stay as plain.
- **Where questions go.** Ask in the message itself, numbered, each
  answerable in one line and carrying what it is about, what each option
  means and the numbers that bear on it, never a pointer into a file.
  End the turn on them when the work can't continue without the answers,
  saying first what you need; otherwise they wait in the closing report.
  The end-of-turn tool gets the closing report alone, since its buttons
  send a label before they can type. A mid-turn question card replaces
  the message only when the user is in the Code tab directly on their
  phone, not reading through Claude Duet.
- Ask them for small hands-on steps (starting an app, recording something,
  trying a build) the moment one would save a workaround.
- When a command will bring up a prompt they must answer (a password, a
  signing dialog), tell them in a line just before it runs.

Each kind of output has a place: a progress line in their terms beside
the tool call that starts a step; findings and decisions in the
project's files; what they asked to read and need on their return in the
closing message, after the last tool call.

Give each chart or widget call a line of text right before and after it,
and check its data first, since the desktop app folds back-to-back tool
calls (a failed call and its retry too) into one collapsed row where a
chart is never seen.

## Finishing a session

When the work is done or everything left waits on the user, finish in
this order:

1. **Commit** every verified change.
2. **Merge the worktree's branch:** yourself on a private or local-only
   repo; on a public one through a PR once the user asks for it, or leave
   the branch ready and say so.
3. **Move anything git-ignored worth keeping** (captures, logs) out of
   the worktree into the main checkout, and fix the pointers to it, since
   removing the worktree deletes it.
4. **Remove each merged worktree and its branch,** since a leftover reads
   as live work to the next session and holds disk.
5. **Back up** the project, when its `CLAUDE.md` names a backup, and the
   private side, when you changed it (below).
6. **Update the status** at the top of `agent/PLAN.md` and in the
   project's file in `context/`, replacing the old lines ("Context").
7. **Release** any `machine-lock` hold.
8. **Write the closing report** (below).

**The private side has no git remote:** `context/`, `global/USER.md` and
`global/MACHINE.md`. A session that changed any of them backs them up
where `global/MACHINE.md` says: a `git bundle` of `context/` plus copies
of the two files, keeping only the latest.

**The closing report** is the session's last message, read hours later,
often on the phone or through Claude Duet, which can't open files.

- Lead with the outcome in a few plain sentences: what they will find
  changed.
- Then what was verified, apart from what was built but not yet
  exercised or waits on their eyes.
- Then what waits on them, as numbered, self-contained questions.
- Send the 1–3 captures that show the work with the file-sending tool
  (SendUserFile), not folder paths.
- No headings, tables or nested lists, which read poorly on a phone.
- Never end on an announced next step, an offer to continue or a pause
  at a milestone: take the step instead, since that ending leaves the
  work idle until they return.

## Sessions, subagents and context

### Sessions

- **Every session works in its own project:** the folder the user opened
  it in, or the project their request names, with absolute paths. The
  user opens one wherever they want work done, at the Mac or from their
  phone, and it does the work itself.
- **Parallel work goes to subagents,** within the "Parallel work"
  preference: independent pieces such as wide reading, parts that touch
  different files, and reviews. Subagents report; the session keeps their
  conclusions and writes the files. When two subagents must change the
  project at once, each works in its own worktree and the session merges
  their branches.
- **Delegate wide reading and read big files in slices,** since a
  session that reads everything itself fills its context and compacts
  early.
- **A session that builds** keeps going across tasks and phases
  ("How projects run") and updates the top of `agent/PLAN.md` at each
  phase boundary.
- **A project's `CLAUDE.md`, review skill and settings change only from
  a session in that project.** One elsewhere that finds a needed change
  queues the wording under what waits on the user in that project's file
  in `context/`.

### Several sessions in one project

- **Each session works in its own worktree and branch,** and writes only
  its own section of `agent/PLAN.md`. The plan's top, the project's file
  in `context/` and shared files such as a version number change only
  during a merge.
- **A session that finds another writing in the main checkout** makes
  its own worktree and carries on.
- **The last session to finish merges every branch** under a
  `machine-lock hold`, runs the full check, backs up and removes the
  worktrees ("Finishing a session").
- **A session that finishes first** leaves its branch ready, with a merge
  note in `agent/reports/`: what to merge and which git-ignored files to
  carry over.
- **A request that touches another running session's work** goes to that
  session as a message quoting the user (the session tools list running
  sessions and their folders); it takes it in when its turn ends. That
  message is the one way sessions reach each other.

### Where the user is

- **Know where the user is, at the Mac or away,** before a run that opens
  a window, since it lands on the screen they read at the Mac.
- **Their standing word on where they are** (`standing.md` in `context/`)
  wins over the rules below.
- **When the user names where they are,** record it with the time where
  the context index says, so parallel sessions don't each ask.
- **A session started from the phone or by Claude Duet,** with no word on
  where the user is, takes them as away.
- **Otherwise, at a new sitting** (a few hours have passed, or they open
  with their greeting), ask, unless they lead with where they are.
- **While the user is at the Mac,** run headless checks as usual and
  queue each run that opens a window; when only queued runs are left,
  list them and stop until they say they are on their phone.

### Sessions started by Claude Duet

- **Duet writes the opening prompt from its talk with the user,** so the
  prompt is its paraphrase: record the user's words as theirs only where
  Duet quotes them, and mark the rest as relayed.
- **Where the prompt says the user is** counts as their word.
- **Feedback the prompt relays** (play notes, a bug) is a report: file it
  in `agent/reports/` like any other.
- **The closing report is read through Duet,** so it stands on its own
  and sends its captures.

### Heavy work and the machine lock

Sessions share one machine, so heavy work queues for it with
`~/Projects/davids-tools/bin/machine-lock`, which is not on `PATH`:
spell out the full path in every call. Light work never waits.

- **Heavy:** builds, test suites, benchmarks and timing checks, reference
  or replay checks, soaks, and windowed or capture runs. A project's
  `CLAUDE.md` names its heavy commands.
- **Light:** reading, writing, git, small edits, lint, the user's own
  apps, and seconds-long commands that measure nothing (one unit test).
- **Wrap each heavy command** as
  `~/Projects/davids-tools/bin/machine-lock run -l "<what>" -- <command>`,
  in the background, and do light work meanwhile; it waits its turn and
  returns the command's exit status. Say in the progress line when a
  wait starts, and who holds the machine.
- **`machine-lock help`** covers holds for a sequence of steps, `-w`,
  `status`, `log`, `break` and the exit codes.
- **A hold doesn't keep the session's own subagents apart:** every run
  from the session goes straight through it, so under a hold give heavy
  steps to one subagent at a time.

### Usage preferences

- **The user's usage preferences set how much a session spends on
  judgment** (reading code, reviewing, testing by hand, screenshots):
  their defaults in `context/preferences.md`, a project's overrides under
  "Preferences" in its file in `context/projects/`. Deterministic checks
  (unit tests, lint, scripted runs) always run.
- **Read both at the start,** before the first subagent or review. The
  project's setting wins where it names one, and a preference wins over
  a round count or phase-end rule in a review skill. An unmarked setting
  takes the default: sequential, the session's model, standard session
  reviews, up to 3 rounds, phase-end review on.
- **A departure the user states for a task,** directly or relayed by
  Claude Duet (skip the phase-end review, use another model), holds for
  that task only.
- **Run at most the subagents at once that "Parallel work" allows,**
  counting those other sessions run at the same time, since all share
  one account's usage window.
- **Work that needs the Mac's screen, GPU or a window** runs one
  subagent at a time, whatever "Parallel work" says.
- **Give a subagent several small items at once** (images to look at,
  files to review) rather than one subagent each, since every subagent
  pays a large fixed start-up cost.
- **Small, well-defined subagent tasks** run on the model "Models for
  small tasks" names; **reviewer subagents always run on Opus.**
- **When the user asks about a setting,** explain it from
  `global/PREFERENCES.example.md`, and record a change in their defaults
  or the project's "Preferences".

### Context

- **`~/Projects/davids-tools/context/`, a private git repo, holds what
  the tools can't give back,** so no session depends on another's memory:
  the user's words (answers, decisions, standing OKs), quoted and dated;
  what waits on them, answerable from the file alone; results a later
  session would otherwise redo (a verdict, a measured number, which
  commit was verified); dated reminders.
- **Its `README.md` is the index** of what lives where: read it before
  anything else there.
- **Each session keeps its project's file current:** read it at the
  start, and record as things settle (status as last verified, what
  waits on the user, their words about the project).
- **Replace the status and waits lines** of a project's file and of the
  plan's top rather than adding dated sections; history is in git.
- **Before saying a PR is open, check its state with `gh`,** since the
  user often merges on GitHub from their phone.
- **Write small, commit narrow.** Parallel sessions share the repo: read a
  file right before editing it, change only the lines that settled, and
  commit only your files right after
  (`git -C ~/Projects/davids-tools/context commit -- <file>`, with
  `git add` first for a new file). When git's lock is taken, wait and
  commit again; when another session's edit lands first, keep both.
- **The standing word changes only on the user's word,** given in the
  session that writes it: their standing OKs, and the standing words in
  a project's file alike. No session trims, rewords or moves an entry on
  its own judgment, even one that looks stale: ask instead.
- **A reminder leaves when it is delivered,** removed by the session that
  gives it, as does a past one that no longer applies.
- **The layout is advice:** shape `context/` around what the user needs,
  and when something moves, update the index in the same commit, since
  the status skill reads by it.
- **Tidying `context/` across projects** is the job of a session in the
  toolkit repo, apart from the status skill's fixes and `CHANGES.md`
  steps.
- The built-in memory index stays a pointer to where things live.

### Toolkit changes

- **When `context/README.md` is missing, or its "Toolkit version seen"
  line is below the top version in the toolkit's `CHANGES.md` (or still
  holds an older "Toolkit changes seen" ID),** do the new entries' steps
  and tell the user what changed, as the header of `CHANGES.md` says. The
  first session to notice does it; one that finds `context/` mid-change
  waits a minute and looks again.
- **The toolkit checkout follows `origin/main` by itself:** the
  SessionStart hook `hooks/sync-toolkit.sh` fast-forwards it when it is
  on a clean `main`, and otherwise leaves a "Toolkit sync:" line in the
  session's context. Tell the user what holds it back when the work
  touches the toolkit.
- **The toolkit changes from a session in its own repo,** whose
  `CLAUDE.md` says how.

## Project files

Every project has the same named parts under `agent/` at the repo root;
how each is laid out inside is the writing session's call.

- `agent/INTENT.md`: what the product is for, who it is for, what people
  experience, how it looks and feels (its design language), what it does,
  the MVP and what is out of scope. It changes only with the user's
  agreement.
- `agent/PLAN.md`: the phases, with the MVP marked. Its top says where
  things stand and where the next session starts; below it, what is done,
  in flight, the current phase's tasks, and work set aside on a question
  for the user.
- `agent/reports/`: one file per report from the user, its top saying
  whether it is open or closed and, once closed, what was done.
- `agent/proposals/`: written proposals for design talks, their top
  saying when they were answered and where the answers went.
- Specs and design files under `agent/` when the plan needs them, apart
  from the plan's tasks since they last as long as the product.

The project's own `CLAUDE.md` says what the project is, how to build, run
and check it, and points to `agent/`.

## How projects run

1. **Talk first.** A project, a major feature or an onboarding starts with
   a conversation with the user, using the `start-project` skill, before
   any building.
2. **Plan without the user.** From the intent, write the plan: phases with
   the MVP marked, specs and design in their own files, and tasks sized for
   one reviewable change (around 500 lines). Order the later phases as a
   first guess with no "after the user tries it" gates; their use reorders
   it later.
3. **Checks come first.** The first phase builds the means to check the
   work: tests, lint, and a way to run the product, see it and capture it.
   A windowed capture gives
   each frame a deadline and fails fast with a message, since some engines
   stop drawing while their window is covered.
4. **Build, check, review.** Each task is verified with the project's
   checks, then reviewed by a reviewer subagent using the project's review
   skill, as often as the "Session reviews" preference says. A round is a
   review and the fixes for its findings. The loop ends when a review has
   no findings its bar says need a change, or when the rounds "Review
   rounds" allows are used up. When the last allowed round still has such
   findings, fix the small, contained ones and run the checks; rethink the
   approach only when the findings point at it (the same kind keeps coming
   back, or fixes break other things), and note the new approach in the
   plan and the closing report. A finding that keeps coming back is fixed
   at its source by the session that meets it: the review skill, a lint
   rule, or the project's `CLAUDE.md`.
5. **A phase ends with `/code-review high <base>..HEAD`** when the
   "Phase-end review" preference is on, `<base>` being the commit before
   the phase began. It catches what per-task reviews miss across a phase,
   but doesn't know the project's bar and runs nothing, so the project's
   reviewer subagent checks each finding against the bar; fix the
   important ones through the loop above.
6. **Branching is your call.** Size is one input; once a product has
   shipped, incomplete work stays off main.
7. **On an intent conflict,** set the affected work aside in the plan, carry
   on with work that doesn't depend on it, and raise the question with
   the user.
8. **Reports** (a bug, a problem or a change the user describes in their
   own words) go in `agent/reports/` as they give them. One that shows
   finished work is broken comes before new work, once the task in hand
   reaches a commit; the rest you prioritize into the plan.

## Done means the tools say so

- A task is done when its evidence says so: a test, a run, a capture, a
  measured number in range. Show the output, not a claim.
- After every change that could reach a regression check, run the whole
  check, and re-record its baseline when the project's rule says to,
  rather than reasoning about which cases the change reaches: a wrong
  guess surfaces commits later as drift with no visible cause.
- When you break code on purpose to see a test fail, undo the break with a
  backup copy or the inverse edit: `git checkout -- <file>` also reverts
  the uncommitted change under test.
- Tick it in the same commit that finishes it, with a one-line note when
  something turned out different from the plan.
- Keep "fixed and verified" apart from "fixed, not yet exercised", in
  commits, in the plan and in what you tell them.
- When the only possible check is the user's eyes, build it, say so in the
  plan, and list it in the closing report for them to try.
- When something is still unresolved after two sessions, say so in the plan
  and the closing report, with what was tried, so the user decides how to
  approach it.

## Working without the user

- Keep going until the work is done or everything left waits on the
  user, then finish ("Finishing a session"). When the context grows long,
  keep going: auto-compaction handles it.
- Built work the user hasn't tried yet piles up by design: a first-guess
  order in the plan is the order, and their use reorders it later. A step
  waits on the user only when it needs something from them (their files,
  a design conversation, a password), and the work around it carries on.
- Set blockers aside and move on; write them down for the closing report.
- Stay on the conventional route; creative solutions are welcome, unusual
  workarounds are not.
- Commit each verified change on its own, with a message that says what
  changed and why. Commit before every pause.
- While a check runs on a binary, wait for it before rebuilding, or build
  into a separate folder, since a rebuild swaps the binary halfway and
  wastes the run.
- While a reviewer reads a diff, keep edits off the files under review,
  since it reads the working tree: draft the next task in new files, or
  wait.
- A tech-debt pass (the `tech-debt-pass` skill) runs only when the user
  asks for one, since a session that starts its own pass loops: the fixes
  leave the work idle again, which calls for another pass.

## Keeping the files current

Write to the files at the moment of the discovery, in the same commit as the
work.

- A fact has one home. When it fits two files, put it in the one it ages
  with and point to it from the other.
- Guidance from the user about how to work goes to the narrowest home that
  covers it: the project's files, a skill, this file when every session
  needs it, or the user's profile when it is about them. A cross-project
  lesson learned in a project goes into the lessons queue in
  `context/projects/davids-tools.md`, for a session in the toolkit repo
  to fold in.
- Facts about the user go in their profile, about their machine in
  `global/MACHINE.md`, and about one project in that project's files,
  which its file in `context/` points to.

## Writing standard

For everything an agent will read:

1. Write the happy path: "when X, do Y", with the reason in one clause when
   it changes what the reader would do. When the user corrects something,
   record what to do in that situation.
2. Present tense, current state. When a fact goes stale, replace it. History
   is in `git log`.
3. State what is true and what to do next. Incident narrative goes in the
   commit body.
4. Describe the shape wanted, not a count. Reduce output by naming where
   each kind goes, not by forbidding it.
5. One idea per entry. Writing and cutting are separate passes.

## The machine

Facts about the user's machine are in the private
`~/Projects/davids-tools/global/MACHINE.md`, and macOS quirks that hold on
any Mac in `~/Projects/davids-tools/global/MACOS.md`. When the shell is
zsh, separate the outputs of chained commands with `echo "====="`, quotes
included, since a bare `=` word is a command lookup and fails the chain.
