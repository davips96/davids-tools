# Plan

## Where things stand

The toolkit is in use, and Phase 5 is written with first tries pending:
the main agent is gone. Every session works in its own project and
spreads parallel work over subagents; the notes moved from `projects/` to
the private `context/` repo, one file per project behind an index; any
session answers "what waits on me?" with the `what-waits-on-me` skill;
and `CHANGES.md` tells the user what changed after a pull. Projects run
on the `agent/` files, and the repo is ready to share: the user's
profile, machine notes and `context/` are private and git-ignored.

Phase 6 makes merged changes take effect at the next session: a
SessionStart hook fast-forwards the checkout to `origin/main`. Phase 7
gives the toolkit semantic versions, starting at 1.0.0 for the first
release with `CHANGES.md`, and ships 1.2.0 with a 20-second
`what-waits-on-me`. Phase 8 (1.3.0) gives heavy work, such as builds,
test suites and timing checks, a machine-wide queue
(`bin/machine-lock`), so a session doing it has the Mac to itself.

Phase 9 (1.4.0) comes from a review of real sessions: a finishing
checklist, parallel sessions in one project, sessions started by Claude
Duet, plainer questions, a lighter global file, and the toolkit's own
`CLAUDE.md` and review skill.

Phase 10 (1.6.0) makes each session the manager of its subagents: it
sizes the task, maps what depends on what, runs independent pieces in
parallel and matches each to Opus or Sonnet.

Phase 11 (1.7.0) makes the global file light: 200 lines at most, held there by
`bin/check-public`, with the rest in skills, scripts and settings.

Phase 12 (1.8.0) makes the toolkit work for someone who follows their projects
through Claude Duet, behind a setting that is off by default. It is built and
tried in scratch copies; Duet's own part is untried.

Phase 13 (1.9.0) starts a new project from a conversation with Duet, and fits
Duet's channel instructions into what a channel holds.

Phase 14 (1.10.0) gives users skills of their own, private and loaded in every
project, and has Duet follow up after it passes the user's words to a session.

Phase 15 (1.10.1) makes one go-ahead given in Duet enough to start work that can be
undone, and puts every closing summary where Duet looks for it.

Phase 16 (1.11.0) has a session's message find a Duet channel that restarted, closes
sessions that a newer one replaced, and fits Duet's texts to each user: their check
times and the names of their channels.

Phase 17 (1.12.0) is what the first real project started from Duet taught: a quiet
tidy, renders in the queue, an early backup, a status that keeps up, and a fresh
session for the build.

Phase 18 (1.13.0) has a session on the Mac archive what the user OKs in Duet, counts
the daily tidy only once it is done, sends new requests to a fresh session when one
has filled up, and has long sessions look for messages between steps.

Phase 19 (1.13.1) makes one yes enough to archive: the Mac takes the names from the
notes when the app passes on only the yes, archives in Duet first so the app lets go of
the session, and tries again later what the app still refused.

Phase 20 (1.13.2) lets finished sessions leave without a yes each time, for users who
choose that, and sends every answer given in Duet to the open session that asked.

Phase 21 (1.14.0) shortens the cards Duet writes to start a session, and has Duet mark
its own limits and readings so they aren't taken for the user's rules.

Next: the user's first tries, listed in Phases 5 and 9 to 21. Otherwise
the next session starts on "Later" below, or on whatever lesson is queued for
this repo.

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
- [x] Claude Duet as the front door, rewritten from what was learned
  2026-12-12: its main chat can't read or write files in git checkouts on
  the Mac, run git or commands, or load the global file, and keeps no
  memory with account memory off; it sees sessions and their transcripts,
  offers to start a session in a chosen folder (the user presses Start),
  messages, stops and (with the user's OK) archives sessions, runs cloud
  helpers that read GitHub, and keeps tasks, reminders and routines. So
  it starts a main-agent Claude Code session in the toolkit's folder for
  anything that needs files. README "Using Claude Duet", `setup-toolkit`
  and the intent updated.
  Note: the first design had Duet read the files through folder access
  and keep a standing instruction; neither works.
- [x] The user's standing OKs get their own file, `projects/standing.md`,
  which changes only when the user says so in the conversation.
- [x] Archiving: a Claude Code main agent archives verified sessions
  without asking; Duet asks the user first. Running small commands is
  marked Claude Code only.
- [x] The main-agent-only parts of the global file's "Sessions and
  memory" move into the `main-agent` skill, loaded on demand: the global
  file goes from about 26.5 KB to about 17 KB for every work session.
- [x] `main-agent-succession` retired: with no long conversation, there
  is nothing to hand over.
- [x] Superseded by Phase 5 before the user tried it: the main agent
  went away, so its first tries no longer apply.

## Phase 5: sessions in their own projects, and `context/`

- [x] The global file: every session works in its own project, does the
  work itself and starts no other sessions; parallel work goes to
  subagents. The old main agent's jobs are redistributed: recording goes
  to each project's session, status questions to `what-waits-on-me`,
  tidying `context/` to a toolkit session, windowed runs to every
  session. The "build in place when you can't start a session" rule
  goes with the `main-agent` skill.
  Note: that rule only existed because every session was a main agent,
  which showed the separate skill wasn't needed.
- [x] `projects/` becomes `context/`, the same private git repo with its
  history: project files in `context/projects/`, cross-project `now.md`
  and `standing.md` at its top, and an index, `context/README.md`
  (template `global/CONTEXT.example.md`). Its layout is advice.
- [x] `what-waits-on-me` skill: reads only `context/` and reports.
- [x] `CHANGES.md`, read against the index's "Toolkit changes seen"
  entry ID; its first entry moves an old `projects/` to
  `context/`. Setup makes `context/` and teaches the status skill.
- [x] Usage preferences: five settings (parallel work, models for small
  tasks, session reviews, review rounds, phase-end review), each
  explained with what it costs, in `global/PREFERENCES.example.md`; the
  user's defaults in `context/preferences.md`, a project's overrides in
  its file. Deterministic checks always run; reviewer subagents always
  on Opus. A setting with no choice marked follows the global file's
  defaults. Setup,
  start-project and a `CHANGES.md` entry ask for them.
- [ ] Exercised by the user (written, not yet tried):
  - sessions follow the chosen preferences: how many subagents at once,
    each subagent on the chosen model, the review settings;
  - a fresh session in any folder asked "what waits on me?" loads
    `what-waits-on-me` on its own and reports from `context/`;
  - from Duet: a session started in the toolkit's folder with the same
    question, read back by Duet;
  - a session in a project keeps its `context/projects/<name>.md` current
    without being told;
  - the old pinned main-agent conversation unpinned and archived by
    the user.

## Phase 6: merged changes take effect right away

- [x] `hooks/sync-toolkit.sh`, a SessionStart hook that fast-forwards the
  checkout to `origin/main` when it is on a clean `main`, and says in a
  line why when it can't; `hooks/install.sh` adds it to
  `~/.claude/settings.json`. Setup and a `CHANGES.md` entry install it.
  The global file: toolkit changes come from a worktree, and a session
  that opens a toolkit PR fast-forwards the checkout once it merges.
  Note: checked in a sandbox for each case (behind, `CHANGES.md` changed,
  local changes, untracked file in the way, other branch, ahead,
  diverged, offline over HTTPS and SSH, detached, no checkout, and a
  git-ignored private file that origin now tracks, which it keeps).

## Phase 7: versions, and a 20-second status answer (1.2.0)

- [x] Semantic versions in `CHANGES.md`: every release merged to `main`
  is an entry headed by its version and ID; the index's "Toolkit version
  seen" says which entries are new, and an old "Toolkit changes seen" ID
  still works. Major when the user acts or re-answers setup questions,
  minor for new or changed behaviour, patch for fixes and wording.
  Mapped: PR #5 (entries .1 and .2) is 1.0.0, PR #6 (.3) is 1.1.0, this
  release (.4) is 1.2.0. The sync hook names the version it moves to.
  Note: an old ID line keeps the "entries above that ID" rule, since .1
  and .2 share 1.0.0 and a version compare would skip .2.
- [x] `what-waits-on-me`: quickest win first, then the few items due
  today with dates, the rest below, folded lines for dormant projects,
  lessons and undated reminders; says when the checkout was behind;
  dates in local time, most direct source and earlier date on a
  conflict; a closing line of stale notes, correcting the ones a more
  direct note settles.
  Note: the reported Dec 19 vs Dec 20 expiry was one instant,
  `2026-12-20T01:57:35Z`, read as a UTC date, hence the local-time rule.
- [ ] Exercised by the user (written, not yet tried): "what waits on
  me?" from the phone reads in about 20 seconds and leads with the
  quickest win; the next session after the merge tells the user they
  went from 1.1.0 to 1.2.0.

## Phase 8: heavy work gets the machine to itself (1.3.0)

- [x] `bin/machine-lock`: one machine-wide FIFO queue (atomic `mkdir`
  under `~/.cache/davids-tools/machine-lock`), with `run` for one
  command, `hold`/`release` for a sequence on a lease, `-w` to give up
  (exit 75), `status`, `log` and `break`. A holder goes stale when its
  process is gone (pid and start time, so a reused pid doesn't count),
  its lease ran out, or the Mac restarted; the next waiter clears it.
  Runs nest inside the session's own hold or an outer run. Exercised in a
  scratch folder: queue order, give-up, hold and renew, nesting, the
  three stale cases, a refused live break, a killed run releasing and
  stopping its command, a dead waiter pruned.
  Note: plain `sh` has no locals; a helper's loop variable once
  overwrote the waiter's own queue entry and wedged the queue.
  Note: steps that remove the lock or rewrite its owner (break, release,
  renew) take a second, millisecond guard and re-check the holder's token
  inside it; check-then-move without it let two sessions hold at once.
  A run also records its command's pid, so a hard-killed wrapper whose
  command still runs keeps the machine.
  Note: the third and last review round still found a break that could
  clear a hold renewed in the same instant. Rather than patch the token
  check again, the approach changed: the whole stale judgement now
  happens inside the guard, so a break acts only on what it has just
  judged there. Not reviewed again after that change; the scratch suite
  passes.
- [x] Global file: "Heavy work and the machine lock" says what is heavy,
  what runs freely, and how to wait politely.
- [x] Exercised across real sessions (2026-12-13): one project's
  capture held the machine while another project's headless test suite
  waited "0 ahead", then took it 3 s after the release and passed. Two
  fixes came out of it (1.3.1): a label that starts with its project's
  name no longer shows the name twice, and status says when a free
  machine has a waiter about to take it.
- [x] A project with its own check lock has switched to this one: its
  `CLAUDE.md` names its heavy commands and wraps them in `machine-lock`.

## Phase 9: the setup review (1.4.0)

A review of real sessions (most started by Claude Duet) against these
files found where sessions needed steering; the user picked every
change.

- [x] Global file: "Finishing a session" (worktree cleanup, backups,
  replaced status, a closing report with captures sent), several
  sessions in one project, sessions started by Claude Duet, where the
  user is, plain-word questions, flagging what stretches the intent,
  local merges and denials, cheaper reviews; lighter to load (27.8 KB to
  ~24 KB).
- [x] `machine-lock help` carries the lock's details; the toolkit's own
  `CLAUDE.md` and review skill carry the rules for changing it.
- [x] `bin/check-public` keeps private words out of the public repo.
- [x] README: a briefing guide to paste into Claude Duet.
- [x] `what-waits-on-me` checks a PR's state with `gh`; `start-project`
  starts design talks from a written proposal.
- [x] setup and `CHANGES.md` steps: the private side's backup and its
  private words.
- [ ] Exercised by the user: a session Duet starts with a short brief
  finishes with worktrees cleaned up and captures sent, unprompted.

## Phase 10: sessions manage their subagents (1.6.0)

Built from the published material on the current Opus and Sonnet, two weeks
of real sessions, and three past tasks replayed on both models.

- [x] Global file, "Sizing the work": small, medium and large, by how many
  pieces can be built and checked on their own.
  Note: sized by independent pieces rather than difficulty, since the
  hardest work in the sessions was often one chain that no split speeds up.
- [x] `manage-subagents` skill: the piece map, rounds, model choice,
  briefs, checking what comes back, and a line of results per task.
- [x] "Models for small tasks" becomes "Models for subagents", with
  "Matched to the piece". Reviewers stay on Opus.
  Note: in the replays Sonnet built a well-described feature as correctly
  as Opus for about a quarter less, with weaker tests, and its review
  missed one more of ten known faults. One run each, so the split is a
  starting point.
- [x] "Standard" session reviews skip the reviewer on a small change whose
  whole effect a deterministic check proves.
- [x] `bin/machine-lock`: a hold's lease counts from when it is taken.
  Note: found by the replayed review. Exercised in a scratch folder.
- [ ] Exercised on real work (written, not yet tried): a session given a
  large task loads the skill unprompted, writes the piece map, runs a round
  on both models, and leaves its line of results. After about five such
  tasks, tune the model split from those lines.

## Phase 11: a lighter global file (1.7.0)

Built from an audit of the toolkit against Anthropic's guidance and two weeks
of real sessions: which rules sessions used, which they missed, and what
reviews found per round.

- [x] Global file rewritten: 517 lines to 200. Rules on the user's
  approval, words and work stay; what one situation needs moved out.
- [x] `finish-session` skill: the details of ending a session, and merging
  beside other sessions. It replaces the merge notes in `agent/merges/` with
  a line in the project's file in `context/`.
- [x] `bin/check-public` refuses a global file over 200 lines.
- [x] The SessionStart hook compares `CHANGES.md` with the version the user
  last heard about, so sessions no longer do it.
- [x] "Review rounds" gains "1 round, and a second when needed", the default
  when unmarked.
- [x] Fixes: an OK given in Duet, the tech-debt pass's review flag, the setup
  skill's account of the status skill, when messages between sessions arrive.
- [x] Tried on thirteen past requests by an agent given only the new file:
  it refused an approval that only another session reported, and kept to
  the limits on pushing and merging. The gaps it found are fixed.
- [ ] Exercised on real work (written, not yet tried): a session finishes
  beside another one with `finish-session`, and the hook's news line leads a
  session through a release.

## Phase 12: works from Claude Duet too (1.8.0)

Someone may use Claude Code only through Claude Duet. With the "Claude Duet"
setting On, the notes live in a private Claude Doc that sessions and Duet both
read, and a session tells the Duet channel that started it when it is done. With
it Off, sessions work as on 1.7.0.

- [x] The setting, and the SessionStart line that loads the `work-with-duet`
  skill only when it is On. `bin/check-duet` checks that line.
- [x] `work-with-duet`: one home per fact, the done message, a refused message,
  decisions made in Duet, the daily tidy. `setting-up.md` beside it turns the
  setting on or off, moves the notes and lists leftovers.
- [x] `duet/handover.md`: the texts only Duet can apply, handed over by setup
  and by an update that changes them.
- [x] Setup from Duet, starting in any project; migration through `CHANGES.md`.
- [x] Tried in scratch copies: a new user's setup from Duet, an update from
  1.0.0 with the setting On, and one from before `CHANGES.md` with it Off. No
  note was lost, and the order and wording they tripped on is fixed.
- [x] Tried with two real sessions on the branch: one saved to a real Doc, then
  messaged its Duet channel; the other's message was refused, and its result was
  in the Doc.
- [ ] Exercised on real work (written, not yet tried): Duet applies the texts,
  checks on sessions every 3 hours, writes to the Doc and holds a queue while the
  Mac is unreachable; the daily tidy archives a real day's sessions.

What the app does, as tested on 2026-12-22:

- `SendMessage` reaches a Duet channel by its session id only, and says
  "delivery isn't confirmed" when it does. The id changes when Duet replaces the
  channel's session; the old one is refused as "not active".
- A session can't archive itself, and sessions that finished the same day often
  refuse to be archived. Hence the tidy on the next day.
- While the user works over Remote Control, a session can't start another one in
  a different folder.

## Phase 13: a new project from Duet (1.9.0)

The user tells Duet about an idea; a session makes the repo and sends its
questions; Duet interviews them, reads the intent back and offers a channel.

- [x] `skills/work-with-duet/new-project.md`: what `start-project` does
  differently when the conversation is held through Duet. `start-project` itself
  is unchanged, so someone who works only in Claude Code sees no difference.
  Note: the questions, answers and read-back are in the project's tab as well as
  in messages, since Duet can replace the session behind a channel mid-interview.
- [x] The notes for Everything gain "A new project". The channel instructions fit
  in the 2,000 characters a Duet channel holds, which `bin/check-duet` checks.
- [x] What a short yes given in Duet covers, on both sides.
- [x] Tried with one agent as Duet and an invented user, and one as the session,
  on a scratch folder and a test Doc: from the first idea to a settled intent, a
  plan and the channel offer, with the channel's session replaced halfway.
- [ ] Exercised on real work (written, not yet tried): Duet interviews the user,
  saves the answers, creates the channel; a session started in the toolkit's
  folder works in a project whose folder isn't added for Remote Control yet.

## Phase 14: the user's own skills, and Duet's follow-ups (1.10.0)

What projects teach becomes skills the user reuses, personal and private like the
usage preferences, for every user of the toolkit.

- [x] Their home is `context/skills/`, with its history and backup.
  `bin/personal-skills` links them into `skills/` and takes new ones in; the
  SessionStart hook runs it.
- [x] `.gitignore` lists the toolkit's own skills and hides the rest, names
  included. `bin/check-skills` checks that, the links, the backup and an update from
  a version where a user's skill was a folder in `skills/`.
  Note: a session loads a skill through both links, seen in the list a real
  session gives of its skills when it starts in another folder.
- [x] `personal-skills`: sessions queue ideas in the lessons queue, toolkit work and
  updates weigh them, the user decides; making, changing, removing and sharing one.
- [x] Setup, `start-project` and the update steps cover them.
- [x] Duet looks 15, 45 and 90 minutes after passing on the user's words.
- [ ] Exercised on real work (written, not yet tried): the first idea queued, weighed
  and made into a skill; a project started with one that fits; Duet's follow-ups.

## Phase 15: one go-ahead is enough (1.10.1)

Some messages Duet passed to running sessions ended in a request for a second yes.
Each time, the user's short reply arrived without the post it answered.

- [x] `work-with-duet`: an attached go-ahead plus dated quotes starts work that can be
  undone; a deletion, a push or a merge still needs its own OK.
- [x] The closing summary is always in the project's tab and at the end of the
  conversation; the message to the channel is extra.
- [x] `duet/handover.md`: on a go, Duet attaches the post the user answered, a line
  naming what it sends, and the go; a card when a session still waits.
- [x] A single question is a plain sentence; two or more are numbered.
- [x] Tried with five agents on a throwaway project, one of them saving to a real test Doc, with the
  app's real wrapper around the message: on the 1.10.0 rules the session asked for a second yes; on these it
  started, with and without Duet's line; and with a deletion among the notes it did the
  rest and asked about that by name.
- [ ] Exercised on real work (written, not yet tried): Duet posts the line, attaches
  all three, and falls back to a card.

What the app does, as read in real messages on 2026-12-24:

- It ties a reply to the one post it came right after (`prev_id`). A line posted after
  the reply doesn't count as what the user answered, so Duet sends both.
- It tells a session that receives such a message not to reply to the sender.

## Phase 16: results find the user, and texts fit each user (1.11.0)

- [x] Check times are a preference that setup asks about, with the old ones as the
  default. "Merging stays with the user" stays the same for everyone.
- [x] `duet/handover.md`: the session fills in every angle bracket, and the session
  id is written "(your current session id)", since a Duet card can't show brackets.
  `bin/check-duet` checks that none is left, and the size with the default times.
- [x] The Doc names each project's Duet channel, and the texts are filled from there.
  Note: a session once looked for a folder named as the channel and found none.
- [x] Each channel keeps its current address at the top of its project's tab, and a
  session reads it right before it messages.
- [x] Closing a session that a newer one replaced: the channel offers, archives on the
  user's yes, and leaves a "Replaced:" line that the daily tidy acts on.
- [x] The Remote Control menu that lets other devices start sessions is in the setup
  steps. Read in the desktop docs, not tried on a Mac.
- [ ] Exercised on real work (written, not yet tried): Duet keeps the address lines,
  a session's message finds a restarted channel, a "Replaced:" line leads the tidy to
  archive a session (untested too: `get_session` finding it by the id Duet knows), a new user's setup asks for the check times.

What the app does, as tested on 2026-12-25 with two throwaway sessions:

- `archive_session` archives a session that ended its turn on a question, though the
  app marks it as needing input.
- It refuses one with an open question card, as "still working". A message to that one
  waits behind the card, and `stop_session` refuses it too, so only the user can close
  it.
- Two sessions that Duet had archived earlier that evening were still on the Mac's
  list, not archived and marked as needing input.

## Phase 17: lessons of the first project started from Duet (1.12.0)

- [x] The daily tidy waits for the end of the whole task and ends at the first
  permission refusal. It had run before the questions went out; two of four archive
  calls were refused, and one approval reached the user's phone.
- [x] `machine-lock help` and the global file name renders and runs that keep several
  cores busy, and say which quick drafts run freely. Renders had run outside the
  queue beside a measured run; that they slowed it down isn't proven.
- [x] A tool other projects could use goes in `global/MACHINE.md` when it is
  installed or found missing there.
- [x] `new-project.md`, step 6: the interview session, whose context was full when the
  intent settled, builds until a fresh one that Duet starts takes over.
- [x] The status changes when what the user can do changes, and whoever takes an item
  in removes it.
- [x] `start-project` asks where the project is kept, and a private repo is made as
  soon as the answer is in.
- [x] `duet/handover.md`: on a live call Duet gathers additions and sends them once.
  Only the "Notes for Everything" changed.
- [x] The texts for Duet are also saved in the toolkit's tab.
- [x] Three agents read it cold: a reviewer, and two that acted out a session's and
  Duet's side. Their findings reshaped the takeover.
- [ ] Exercised on real work (written, not yet tried): all of the above in the next
  project started from Duet, the takeover between the two sessions most of all.

## Phase 18: finished sessions leave, long ones stay fresh (1.13.0)

- [x] `archiving.md` in `work-with-duet`: on the user's yes in Duet, a session on the
  Mac archives right then, with the offer and the yes attached; the daily tidy is the
  backup. "To archive:" lines replace "Replaced:" ones, for any session the user OKs.
  Note: with the yes and the names attached, the permission check let all six through;
  with the yes only quoted in the call's reason, it refused.
- [x] `bin/duet-tidy`: the day's tidy goes to the first session that finishes its task,
  and counts once it is done. Before, a session that stopped on questions took it along.
- [x] The tidy goes on after one refusal, stops at the second, and never ends a turn on
  one. What was refused becomes one question in the notes.
  Note: of five turns with a refusal on record, an approval came back from the user in
  the two that ended on their archive calls, and in none of the three where the session
  made other calls afterwards. The refusal's own text says the same. So stopping at the
  first refusal caused the approval it was meant to avoid. The limit of two is from
  Claude Code's docs on permission modes: after three blocks in a row, auto mode asks.
- [x] A `reason` with double quotes in it, or a call without the session's label, is
  rewritten by the app, and the check then gives no verdict; the skill says how to call.
- [x] A session told by the hook that it was compacted says so in its closing summary,
  and Duet sends new requests to a fresh one.
- [x] Long sessions call `ReadNotifications` between steps.
  Note: tried for real, a message sent during a turn was read 8 seconds after it came.
  Without the call, messages had waited 5, 6, 10 and 12 minutes for the turn to end.
- [x] Notes are dated from `date`, in the global file.
- [x] A reviewer, and two agents acting out the Mac's and Duet's side on paper.
  They found that a partial yes archived everything, that the acting session could be
  asked to archive itself, and that the channel text had no word for "none open".
- [x] Not explained at the time: the app refused to archive one finished session as
  having "live work". Phase 19 has the cause.
- [ ] Exercised on real work (written, not yet tried): an archive OK'd in Duet carried
  out on the Mac under the new texts, a tidy that meets a refusal, a new
  request sent to a fresh session.

## Phase 19: one yes is enough to archive (1.13.1)

The first archive on a yes from Duet needed a second one: the app attached the yes and
left out the offer that named the sessions. It then refused one of the three as having
live work.

- [x] The "To archive:" lines in the notes give the names when the offer is missing:
  the quote has to be the attached yes, word for word and of the same time. Duet also
  puts the titles in the reply it suggests.
- [x] What the app counts as live, from its logs and every archive call since Dec 22: all
  10 "live work" refusals were sessions whose running process had been linked to
  Remote Control. The 4 that archived with a process still running never were, and the
  rest had none left. The app's docs don't say.
  Note: a session started from Duet or a phone is linked, and the app's idle sweep stops
  it four hours after it last worked: 64 times in the logs since Nov 19, the latest at
  4 hours and 12 minutes. One opened in the app's window was still running, and still
  refused, nearly five hours after it was opened.
- [x] The session that holds the yes plans one more try for after the sweep
  (`send_later`). The channel instructions stay as they are, so there are no new cards.
- [x] The Mac's session archives in Duet first, at the user's word, so a finished session
  leaves the list at once and the planned try is the backup. It does both sides itself:
  it can check the work before the process ends, and no channel text changes.
  Note: a session archived in Duet is ended on the server, and the app then stops its
  process within a minute (8 of 8 in the logs). Tried for real on a session idle for half
  an hour: its process ended 20 seconds later, and the Mac's archive went through, with no
  approval asked. It doesn't help one opened in the app's window. A reviewer found that
  the archive in Duet skips the app's own checks, so the skill makes them first.
- [x] A reviewer, and an agent that replayed the message of the first real archive. It
  archives on the one yes now. They found that a tidy could archive what a session had
  just asked about, and that a name in the yes itself counted for less than a line.
- [ ] Exercised on real work: a planned try that archives a session, a yes that arrives
  without its offer, whether the permission check then lets the calls through, and
  whether `send_later` wakes a session whose own process has stopped.

## Phase 20: finished sessions leave without asking (1.13.2)

The user wants sessions that no longer need them to stop saying so, and finished ones to
leave the lists without a yes each time. Finished means that everything is saved, nothing
goes on, and nothing lives only in the session. A question it leaves for the user doesn't
keep it, since another session takes the answer. A question that blocks its task does.

- [x] A choice, `Finished sessions:` in the preferences: "ask first" (the default) or
  "archive without asking", which holds the user's words. The texts for Duet have a
  version for each, and `bin/check-duet` measures both.
- [x] Duet sends every answer, even "merged", to the open session that asked, and settles
  in the notes what an archived one asked. "After the merge:" lines hold what a merge
  leaves to do, for the next session on the project or the tidy.
- [x] The finished session checks itself and says "Finished: archive this session.", its
  channel archives it in Duet, and the daily tidy archives it on the Mac.
  Note: a session can't do it itself. In two throwaway sessions the app's permission check
  refused the archive, with the standing yes in the preferences, and also with the request
  in an opening prompt that another session wrote.
  Note: archived in Duet, a session that showed as needing the user stopped doing so there
  at once, without being woken, and its process ended within a minute. The Mac still
  showed it as needing them.
  Note: another session can archive it on the Mac. All four tries went through with no
  approval asked: one on a yes by name, three on the standing yes, each with the user's
  words and date in the `reason`. Two of them were live, and their processes ended within
  25 seconds of the archive in Duet.
  Note: a message that ended another one's question cleared its mark in Duet too, once it
  closed on a statement. The Mac's list kept the mark, so only the Mac's archive clears it
  there.
- [x] The running-job check of 1.13.1 was wrong: `list_sessions` can show "unread" for a
  session with a command still running in the background. `bin/duet-tidy idle` looks for
  the commands themselves. Seen for real on a session at work, and tested in
  `bin/check-duet`. A pinned session does show as pinned.
- [x] A reviewer. It found that the new check could look at the asking session instead of
  the one asked about, that nobody did a project's own steps after a merge, and that a
  turn waiting on a question card no longer counted as one.
- [ ] Exercised on real work: a channel that archives on the closing line, a tidy that
  archives on a standing yes, an "After the merge:" line taken by another session, a
  subagent left running in the background.

## Phase 21: shorter opening cards, with Duet's part marked (1.14.0)

A look at how sessions were run found that the cards Duet writes repeat what a session
reads anyway, and that a limit of Duet's, unmarked, was taken for the user's rule.

- [x] A card for planned work names the plan item, the user's new words and what changed
  since, and points to the plan and the notes for the rest.
- [x] Duet marks its own limits, readings and suggestions as Duet's, and a session treats
  them as advice instead of asking the user to lift them. The user's own limits are quoted.
- [x] Tried in a throwaway project: from the same facts, the old text gave a card of 286
  words and the new one 149 to about 200, over three tries. Sessions built the item from
  the short card, went against a marked limit that didn't fit and said so without asking,
  saved to a test Doc, and their messages arrived. The old text's card marked that limit
  too, so this shows the session's side of the marking, not a change in Duet's.
- [x] A reviewer, two rounds. It found that the user's own limits could end up marked as
  Duet's, and that Duet's account could win over the plan.
- [ ] Exercised on real work: a short card that a session builds from without asking for
  more, and a marked limit that a session departs from by itself.

## Later

- The channel instructions say only "offer and yes attached". When there is
  room, have the offer's suggested reply name the sessions there too.

- A new project started from an empty folder, to exercise the new-project
  way in.
- The paths in the tracked files assume the clone lives at
  `~/Projects/davids-tools`. A clone elsewhere, or a rename, means
  replacing that path across the repo.

## Set aside

Nothing.
