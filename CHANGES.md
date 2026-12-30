# What changed

What a session tells the user when this repo changes, newest first. Every
change merged to `main` is a release with a version and an entry here.
Each entry's heading starts with its version and its ID (the date, a dot
and its number that day); the top entry's version is the toolkit's
current version.

**Which entries are new.** The "Toolkit version seen" line in
`context/README.md` names the version the user last heard about; each entry
with a higher version is new, and every entry is new when that file is
missing. The SessionStart hook makes that comparison and prints a "Toolkit
sync:" line when there is news. The first session to see it does the steps,
after the user's request unless a step affects it; one that finds `context/`
mid-change waits a minute and looks again. An older index holds "Toolkit
changes seen" with an ID instead: each entry above that ID is new, and a bare
date from before the IDs (such as `2026-12-13`) counts as that date's `.1`.
Note the version they were on before any step runs, since a step may rewrite
the line: the line's version, or the version of the entry its ID names, or
none when the index is missing.

**When the checkout can't update** (the sync line says "uncommitted changes" or
"diverged"), its own copy of this file is old: in `~/Projects/davids-tools`, run
`git fetch origin` and go by `git show origin/main:CHANGES.md`. Free the checkout
before any entry's steps, with every command below run in that folder. Look at `git status`, `git diff` and `git log -p origin/main..main`:

- An edit to `.gitignore` that only names the user's own skills: undo it with
  `git checkout -- .gitignore`. Since 1.10.0 git ignores every skill that isn't
  the toolkit's.
- Commits that only add skills of theirs, or name them in `.gitignore`: with
  nothing else uncommitted, run `git branch before-update`, then
  `git reset --hard origin/main`, then for each skill folder in that branch that
  `origin/main` doesn't have, `git restore --source=before-update --worktree --
  skills/<name>`. The skills are back, now ignored, and the 1.10.0 steps give them
  their home. For one whose name the toolkit now has, ask what to call theirs, and
  bring it back under that name. Keep the branch until the user OKs deleting it.
- Anything else: leave it, and tell the user what holds the update back.

Then run `~/Projects/davids-tools/hooks/sync-toolkit.sh`.

**Doing them.** Read `global/CLAUDE.md` again first, since it replaces the copy
this session loaded before the pull. Ask the questions of every new entry
together, once. Do the entries' steps, oldest first, and hand Duet its texts once, at the
newest entry that asks for it; an update changes no tracked file here. Set the line to `Toolkit version seen: <top version>`, commit
it in `context/`, and make the backup. When the lessons queue holds skill ideas,
weigh them, as the `personal-skills` skill says. Then tell the user what changed
in their terms: the version they were on, the one they are on now, and what the bump
means for them, with several entries merged into one short message. With "Claude
Duet" On, that message also goes to the channel that started the session.

**How big each release is,** by its biggest change:

- **Major** (2.0.0): the user has to act or answer setup questions
  again, such as a step only they can do or a preference to re-choose.
  Tell them first what they need to do. A single one-off question a step
  asks keeps a release minor, when its "Tell the user" opens with it.
- **Minor** (1.3.0): new or changed behaviour, with any steps done by
  their Claude. Tell them what works differently.
- **Patch** (1.2.1): fixes and wording, behaviour unchanged. One line is
  enough.

A session that opens a PR on the toolkit writes its entry, picks its
version from the top entry's, and names the version in the PR. When
another release lands first, the new entries conflict at the top of this
file; resolve it by re-picking the version above the one that landed,
in the entry, the PR and its title. Several
entries can share a version when they ship in one release. The toolkit
had no versions before 1.0.0, the first release with this file.

## 1.14.0 · 2026-12-30.1: shorter cards from Duet, with its own ideas marked

**Tell the user** (with "Claude Duet" Off, only that nothing changes for them):

- The cards Duet writes to start a session are shorter. For work that is already in the
  plan, a card names the plan item, your new words and what changed since, and the
  session reads the rest in the plan and the notes.
- Duet marks its own limits, readings and suggestions as Duet's. A session can then tell
  them from your rules, and decides about them itself instead of asking you. What needs
  your approval is still asked.
- Duet offers you a new card for each channel.

**Steps,** each skipped when already done:

1. When Claude Duet is On, hand Duet its texts again
   (`skills/work-with-duet/setting-up.md`, "Hand Duet its texts"): both the channel
   instructions and the notes changed. When the toolkit's tab already holds the 1.14.0
   texts, only see that its status says the version is merged and the texts are handed to
   Duet, and that the line about the cards is under "Waits on the user" in the
   "Everything" tab. Skip the step when that status says they are in place.

## 1.13.2 · 2026-12-28.3: finished sessions can leave without asking you

**Tell the user** (with "Claude Duet" Off, only that nothing changes for them):

- An answer you give in Duet, even just "merged", goes to the session that asked right
  away, so its "needs you" mark clears.
- Finished sessions can leave your lists without asking you. Once a session's task is
  done, everything is saved and nothing goes on in it, its channel archives it in Duet and
  says so in one line; the Mac's list follows once a day. Questions it leaves, such as
  whether to merge, wait in the notes, and another session takes your answer. Say
  "archive finished sessions without asking" to turn it on. Until then Duet asks each
  time, as before.
- The Mac's permission check may still refuse some of those archives. They then wait for
  your yes by name, as before.
- A session that still has a job running in the background is no longer archived. The
  app's own list doesn't always show such a job, so the Mac now looks for it.
- Duet offers you a new card for each channel.

**Steps,** each skipped when already done:

1. When Claude Duet is On and `context/preferences.md` has no "Finished sessions:" line
   under "Claude Duet", add `Finished sessions: ask first` under the "Follow-ups:" line,
   and copy the explanation from `global/PREFERENCES.example.md`.
2. When Claude Duet is On, hand Duet its texts again
   (`skills/work-with-duet/setting-up.md`, "Hand Duet its texts"): both the channel
   instructions and the notes changed. When the toolkit's tab already holds the 1.13.2
   texts, only see that its status says the version is merged, and that the line about
   the cards is under "Waits on the user" in the "Everything" tab. Skip the step when
   that status says they are in place.

## 1.13.1 · 2026-12-28.2: one yes is enough to archive

**Tell the user** (with "Claude Duet" Off, only that nothing changes for them):

- One yes in Duet is now enough to archive sessions, also when the app passes on only
  the yes and not the offer it answers.
- A session that has just finished leaves your list right away: your Mac archives it in
  Duet first, which makes the app let go of it, and then on the Mac.
- When the app still won't let go of one, your Mac tries it again about four hours after
  it last worked, without asking you. One that was opened in the app's window can stay
  until the app restarts; each day's tidy tries it.
- With the 1.13.0 cards accepted, there is no new card: only Duet's own notes change.

**Step,** skipped when already done:

1. When Claude Duet is On, hand Duet its "Notes for Everything" again
   (`skills/work-with-duet/setting-up.md`, "Hand Duet its texts"). Only those changed.
   When Duet doesn't have the 1.13.0 channel instructions yet, hand those over as well,
   or leave them where they are when the toolkit's tab already holds them. When the tab
   already holds the 1.13.1 notes, only see that its status says the version is merged.
   Skip the step when that status says they are in place.

## 1.13.0 · 2026-12-28.1: finished sessions leave your list, and long ones stay fresh

**Tell the user** (with "Claude Duet" Off, only the last point):

- When you OK an archive in Duet, a session on your Mac does it right then, so the
  sessions leave your Mac's list and not only Duet's.
- The daily tidy is now the backup, and a day no longer goes without one because the
  session that had it stopped on questions. When it isn't allowed to archive a
  session, it leaves you one question in the notes instead of an approval on your
  phone. Say you want to keep a session, and it is left alone.
- When a session has filled up and gone on from a summary, your next request goes to a
  fresh one: Duet offers its card.
- While a session works on something long, it looks for your messages between steps,
  so a question or a change no longer waits until it is done.
- Duet offers you a new card for each channel.
- Dates and times in the notes come from the clock.

**Step,** skipped when already done:

1. When Claude Duet is On, hand Duet its texts again
   (`skills/work-with-duet/setting-up.md`, "Hand Duet its texts"): both the channel
   instructions and the notes changed. When the toolkit's tab already holds the 1.13.0
   texts, only see that its status says the version is merged, and that the line about
   the cards is under "Waits on the user" in the "Everything" tab. Skip the step when
   that status says they are in place.

## 1.12.0 · 2026-12-26.1: smoother new projects, and renders wait their turn

**Tell the user** (with "Claude Duet" Off, only the first three points):

- Renders and other runs that keep the whole machine busy now wait in the same queue
  as builds and tests, so sessions slow each other down less. Quick drafts still run
  right away.
- A tool installed for one project is written in your machine notes, so the next
  project knows it is there.
- A new project asks early where it is kept, and a private repo on GitHub is made as
  soon as you say yes to one.
- The daily tidy of finished sessions waits until a session's whole task is done, so
  it no longer runs in the middle of an interview, and it stops instead of asking you
  when it isn't allowed to archive one.
- When you start a project from Duet, building starts right after you accept the
  intent, and a fresh session then takes over from the one that held the interview.
- On a call, Duet gathers what you add and sends it once, when you say that's all.
- A project's status in the notes changes as soon as there is something new to try,
  and settled questions leave it.
- With the 1.11.0 cards accepted, there is no new card: only Duet's own notes change.

**Steps,** each skipped when already done:

1. Compare the installed tools that `global/MACHINE.md` names with what is there
   (`ls /Applications`, `brew list --cask`, `brew leaves`), and add those that a
   project could use and the notes lack. Make the backup.
2. When Claude Duet is On, hand Duet its "Notes for Everything" again
   (`skills/work-with-duet/setting-up.md`, "Hand Duet its texts"). Only those
   changed; hand over the channel instructions as well when Duet doesn't have the
   1.11.0 ones. Skip this step when the toolkit's tab says the 1.12.0 texts are
   handed to Duet or in place.

## 1.11.0 · 2026-12-25.1: results that find you, and texts that fit each user

**Tell the user** (with "Claude Duet" Off, only that nothing changes for them):

- One question for you, only if you haven't chosen yet: when should Duet check on
  open sessions? Unless you say otherwise it stays every 3 hours from 7:47 AM to
  10:47 PM, and 15, 45 and 90 minutes after it passes on your words.
- A session's message now finds a Duet channel that has restarted: each channel
  keeps its current address in its project's tab, and sessions read it right before
  they write.
- When a newer session has taken over from one that still says it needs you, its
  channel offers to archive the old one, and does it on your yes. Only one with a
  question card still open needs you: answer the card with anything, or archive the
  session from the app's sidebar.
- A channel can have another name than its project. The notes say which project each
  channel is for, and its text gets the right folder from there.
- Setup now also names the setting in Claude Desktop that lets Duet start sessions on
  your Mac. If Duet starts sessions there today, you have nothing to do.
- Duet offers you a new card for each channel.

**Steps,** all only when Claude Duet is On, each skipped when already done:

1. In `context/preferences.md`, under "Claude Duet", add the "Check times:" and
   "Follow-ups:" lines and the paragraph above "Choice:" about them, from
   `global/PREFERENCES.example.md`. When the notes hold the user's word on the times,
   write those; otherwise put the defaults, ask the question above, and change the
   lines when they answer. Commit it in `context/`.
2. In the Doc, see which projects' Duet channels are named
   (`skills/work-with-duet/setting-up.md`, "The Doc's tabs"), and add the ones you
   know from the notes. Duet finds the others when it gets the texts, and the channels
   write their own address lines.
3. Hand Duet its texts again (`skills/work-with-duet/setting-up.md`, "Hand Duet its
   texts"). Skip it when the toolkit's tab says the 1.11.0 texts are handed to Duet
   or in place, unless the check times changed since.

## 1.10.1 · 2026-12-24.2: one go-ahead in Claude Duet is enough

**Tell the user** (with "Claude Duet" Off, only the last point):

- When you say go in a Duet channel, the session starts right away on whatever can
  be undone, also when your notes were written hours earlier. It still asks before a
  deletion, a push or a merge you haven't OK'd.
- On your go, Duet posts a line that names the session and what it is sending. If a
  session still waits, Duet gives you a card to allow, which reaches the session as
  your own message.
- A session always leaves its closing summary in the project's tab of the notes Doc
  and at the end of its own conversation, where Duet looks for it. Its message to the
  channel is extra.
- Duet offers you a new card for each channel.
- With the setting On or Off: a session with a single question asks it in a plain
  sentence. Only two or more are numbered.

**Steps,** each skipped when already done:

1. When Claude Duet is On, hand Duet its texts again
   (`skills/work-with-duet/setting-up.md`, "Hand Duet its texts"). Skip it when
   the toolkit's tab says the 1.10.1 texts are handed to Duet or in place.

## 1.10.0 · 2026-12-24.1: your own skills, and follow-up checks by Duet

**Tell the user:**

- What your projects teach can become skills of your own, which every project
  loads. Ask any session to "make this a skill of mine". They are private, and
  kept and backed up with your notes.
- Sessions note ideas for skills as they work, without interrupting you. A
  session working on davids-tools, or doing an update like this one, weighs them
  across your projects and recommends the good ones. You decide.
- Starting a project now picks the skills of yours that fit it.
- A skill stays private until you choose to share it. Even its name stays out of
  the public repo.
- When they had skills of their own: which ones moved, and that they load as
  before.
- With "Claude Duet" On: after Duet passes your words to a running session, it
  looks 15, 45 and 90 minutes later, until that is done and you have heard, and the
  3-hour check carries on from there. Duet offers you a new card for each channel.

**Steps,** each skipped when already done:

1. Take in each skill of theirs that a "Toolkit skills" line names when you run
   `~/Projects/davids-tools/bin/personal-skills`: run
   `~/Projects/davids-tools/bin/personal-skills add <name>`, which moves it to
   `context/skills/`, commits it there and links it back. Go on until the first
   command says nothing, or names only what waits on the user, and ask them that.
2. In `context/README.md`, add the `skills/` line from
   `global/CONTEXT.example.md` to the index.
3. When Claude Duet is On, hand Duet its texts again
   (`skills/work-with-duet/setting-up.md`, "Hand Duet its texts"). Skip it when
   the "Everything" tab already has the line about the 1.10.0 cards, or the
   toolkit's tab says they are in place.

## 1.9.0 · 2026-12-23.1: start a new project from Claude Duet

**Tell the user** (with "Claude Duet" Off, only that nothing changes for them):

- You can start a project by talking to Duet: say "start a new project" and what
  you have in mind, in your Everything channel. A session makes the repo and
  directs the interview: it tells Duet what to ask until the intent is complete
  enough to build from. Duet interviews you, reads the written intent back to you,
  and offers you a channel for the project.
- You can answer over days. The questions and your answers are kept in the
  project's tab in the notes Doc.
- One step needs your Mac, whenever you are next at it: adding the new folder in
  Claude Desktop, under Settings, Claude Code, Remote Control. Until then its
  sessions start in the toolkit's folder and work from there.
- The instructions for your Duet channels were too long for a channel to hold.
  They are shorter now and fit, so Duet offers you a new card for each channel.
- Before you approve a deletion, a push or a merge in Duet, it names each item to
  you and passes that list on with your yes, so a short yes is enough. Only a
  permission check can still ask you in Claude Code.
- Duet's checks on open sessions start at 7:47 AM instead of 10:47, so what
  finished overnight is in its own channel in the morning.

**Steps,** each skipped when already done:

1. When Claude Duet is On, hand Duet its texts again
   (`skills/work-with-duet/setting-up.md`, "Hand Duet its texts"). Skip it when
   the "Everything" tab already has the line about the 1.9.0 cards, or the
   toolkit's tab says they are in place.

## 1.8.0 · 2026-12-22.3: works from Claude Duet too

**Tell the user** (when the answer to the question is no, only the last two):

- One question for you, only if your notes hold no word on it yet: do you want
  to follow your projects through Claude Duet? It is off unless you say yes, and
  then nothing changes for you.
- With it on, you ask for work in a Duet channel and hear back in that channel
  when it is done and saved, or when it needs your answer. An OK you give there
  counts.
- Your notes about projects (where each stands, what waits on you, your
  decisions, reminders) move to a private Claude Doc with a tab per project,
  which sessions and Duet both read. What it takes to build a project goes to
  its own `agent/` files. Your profile, machine notes and preferences stay on
  the Mac.
- Ask Duet what waits on you; a morning brief there can read the same Doc.
- The first session each day archives the finished ones from earlier days. You
  can reopen them.
- Sessions that run on your Mac need it awake with Claude Desktop open. When it
  isn't, Duet says so once and asks whether to hold a queue for you.
- The toolkit can now be set up from Duet, starting in any of your projects.
- This update also looks for leftovers of older versions and gives you a list.
  Nothing on it is deleted before you say so.

**Steps,** each skipped when already done:

1. When `context/preferences.md` has no "Claude Duet" section, add it from the
   end of `global/PREFERENCES.example.md`, and bring the opening paragraphs up to
   date from there, keeping every marked choice.
2. When its choice is unmarked, look for the user's word, in `context/` or in the
   request that started this session. Without one, ask the question above; when
   they are away, leave it unmarked, which means Off, and put the question under
   what waits on them in the toolkit's file in `context/projects/`. On a no, mark
   it Off and commit in `context/`. On a yes, record their words, dated, in the
   toolkit's file in `context/projects/`, and leave the choice unmarked for step
   3, so no other session follows the setting before the Doc is ready.
3. On a yes, follow "Turn it on" in `skills/work-with-duet/setting-up.md`: it
   makes the Doc, moves the notes, marks the choice On and hands Duet its texts.
4. Look for the leftovers named under "Clean up" in that file, whatever the
   choice, and give the user the list. Delete only what they OK.

## 1.7.0 · 2026-12-22.2: a lighter global file

**Tell the user:**

- One question for you, only if your notes hold no word on it yet: should a
  review run one round, with a second only when the fixes change how
  something works? In two weeks of real reviews, a first round found a real
  fault in 33 of 70, a second in 6 of 41 (4 of them made by the first
  round's fixes), and a third in 1 of 9.
- The file every session loads is now 200 lines, down from 517. It
  keeps every rule about your approval, your words and your work. What only
  some situations need moved into skills, scripts and settings, so sessions
  start with less to read and follow the rest better.
- It stays that size: the check before each push of this repo refuses a
  global file longer than 200 lines.
- An OK you give in Claude Duet counts in a session when your own words
  arrive with it. A session's own report that you agreed still doesn't.
- Rewriting history that is already pushed now needs your OK on private repos
  too. Before, the file never mentioned it.
- Every session now learns of a new toolkit version from a script, instead
  of having to compare version numbers itself.
- Fixed: a tech-debt pass asked for a review that leaves out old faults, the
  very ones it looks for. Sessions also expected a message to another session
  to wait until that session's turn ended; it arrives while it works.

**Steps,** each skipped when already done:

1. In `context/preferences.md`, bring the opening paragraphs, "Parallel
   work", "Review rounds" and "Changes to another project" up to date from
   `global/PREFERENCES.example.md`, keeping every marked choice. Mark the new
   "Review rounds" option when `context/` holds the user's word for it;
   otherwise ask the question above, or, when they are away, put it under
   what waits on them in the toolkit's file in `context/projects/`. Commit in
   `context/`.
2. When a branch in one of the user's projects holds a merge note
   (`agent/merges/<branch>.md`), move what it says to that project's file in
   `context/projects/` as the `finish-session` skill describes, and leave the
   note for the merge to remove.

## 1.6.0 · 2026-12-22.1: sessions manage their subagents

**Tell the user:**

- One question for you, only if your notes hold no word on it yet: should
  each subagent's model be matched to its piece? "Matched to the piece"
  gives well-described work that a test can check to Sonnet, at half the
  price per word, and everything else, every review included, to Opus. If
  you had chosen Sonnet or Haiku for small tasks, this now covers more:
  settled features with tests go to Sonnet too.
- Sessions size each task before they start. Small ones they just do.
  Medium ones they build themselves, with subagents reading and reviewing.
  Large ones they run as a manager: they map what depends on what, start
  every independent piece at once within your "Parallel work" setting,
  and check what comes back.
- With "Standard" session reviews, a small change whose whole effect a
  test proves (a value, a rename, a typo) no longer gets a reviewer.
  Changes to logic or instructions still do. Say so if you want a reviewer
  on those too.
- Expect big tasks to finish sooner rather than cost much less.
- Fixed: a session that reserved the Mac for several steps lost the time it
  had spent queueing from its reservation, and a time with a leading zero
  ("08") left the queue locked for a minute.

**Steps,** each skipped when already done:

1. In `context/preferences.md`, replace the "Models for small tasks"
   section with "Models for subagents" from
   `global/PREFERENCES.example.md`, and update the "Standard" explanation
   under "Session reviews" from there. Mark the choice: the user's word on
   matching models to pieces when `context/` holds one; otherwise carry the
   old choice over ("Same as the session" stays, Sonnet becomes "Matched to
   the piece", Haiku becomes "Matched, with Haiku for lookups") and ask the
   question above, recording the answer there, or, when they are away,
   putting it under what waits on them in the toolkit's file in
   `context/projects/`. Rename the setting and carry over its value the
   same way in each project's "Preferences" in `context/projects/`, and
   rename it in the index. Commit in `context/`.
2. When that choice, or a project's own, is one of the "Matched" ones, check
   the Claude Code version (`echo $AI_AGENT` in a shell). Below 2.1.354,
   "Sonnet" still starts the previous, weaker Sonnet: tell the user to
   restart the Claude app so it updates. Until then the `manage-subagents`
   skill keeps pieces that build on Opus.

## 1.5.0 · 2026-12-20.2: one OK for a change to another project

**Tell the user:**

- A new setting, "Changes to another project", in your preferences.
  Today a project's own instructions change only from a session in that
  project, so an OK you give elsewhere has to be given again there. With
  "The session that hears the OK", the session you OK it in makes the
  change itself, while no session works in that project. The default
  keeps today's behaviour.

**Steps,** each skipped when already done:

1. Add the "Across projects" section from `global/PREFERENCES.example.md`
   to the end of `context/preferences.md`, with its choice unmarked (the
   default holds), and commit it in `context/`; record the user's choice
   if they give one.

## 1.4.0 · 2026-12-20.1: tidier endings, parallel sessions, plainer questions

**Tell the user:**

- One question for you, only if your machine notes name no backup
  folder: where should your private notes, profile and machine notes be
  backed up? They have no copy online; by default they go next to your
  other backups.
- Sessions finish the same way every time: they update the plan and
  your notes (replacing the old status, not stacking it), merge their
  branch, move anything worth keeping out of their worktree and remove
  it, so leftover worktrees stop eating disk, then make the backups.
- The closing message leads with the outcome in plain sentences, says
  what was checked and what wasn't, numbers its questions in your terms,
  and sends the 1–3 screenshots that show the work instead of folder
  paths.
- Two sessions can share a project, each on its own branch; the last to
  finish merges the finished ones and leaves alone any session still
  waiting on you. Sessions that Duet starts quote you only where Duet
  quoted you, file your relayed feedback as a report, and, with no word
  on where you are, assume you're away and go ahead with runs that open
  windows.
- The rest: questions before building past your intent, plain merges
  and plain words on anything blocked, cheaper reviews, a lighter global
  file (`machine-lock help`, the toolkit's own `CLAUDE.md`), a Duet
  briefing guide in the README, PRs checked on GitHub, design talks
  from a written proposal, and `bin/check-public` keeping your private
  words out of the public toolkit.

**Steps,** each skipped when already done:

1. When `global/MACHINE.md` names no backup folder for the private side
   (under "Backups", as in `global/MACHINE.example.md`), ask the user for
   one, by default next to their other backups, such as a cloud-synced
   Backups folder; when they are away, put the question under what waits
   on them in the toolkit's file in `context/projects/`, worded so the
   session that hears the answer records it under "Backups" in
   `global/MACHINE.md` and makes the first backup. Record their answer
   there, and make the first backup with this session's backup step
   ("Finishing a session"), after the commits below.
2. When `context/private-words.txt` is missing, write it from the
   profile, the machine notes and the project names in
   `context/projects/`: one word or phrase per line, as
   `global/CONTEXT.example.md` describes. Commit it in `context/`, tell
   the user what is in it so they can add to it, and run
   `~/Projects/davids-tools/bin/check-public` once; on a hit, tell the user and narrow the word
   (a common word or the toolkit's own name hits everywhere).
3. Add `private-words.txt` and `reviews/`, when present, to the index in
   `context/README.md`, and commit it in `context/`.
4. For each project whose review skill still says that after the last
   round the implementer "rethinks the approach instead of patching on",
   add under what waits on the user in its file in `context/projects/`:
   "Update the review skill's last-round rule to the global file's: when
   the last allowed round still has important findings, fix them and run
   the checks; rethink the approach instead only when the findings point
   at it (the same kind keeps coming back, or fixes break other things).
   A session in this project makes the change once the user OKs it."
   In `context/preferences.md`, replace the "Review rounds" explanations
   with those in `global/PREFERENCES.example.md`, leaving the "Choice:"
   line as it is. Commit in `context/`.

## 1.3.1 · 2026-12-13.6: machine-lock reads cleaner

**Tell the user:**

- The machine lock passed its first real test: two projects' heavy runs
  queued behind each other and both finished.
- Status and the log name each holder's project once, even when a
  session's label starts with it, and say when a free machine has a
  waiter about to take it.

**Steps:** none.

## 1.3.0 · 2026-12-13.5: heavy work gets the machine to itself

**Tell the user:**

- Sessions now share one machine-wide queue for heavy work. A session
  about to build, run a test suite, benchmark, time something or capture
  a window waits its turn, then has the Mac to itself, so its timings
  aren't skewed by another session building beside it. Reading,
  planning and writing carry on freely meanwhile.
- A waiting session says who holds the machine and since when. Ask any
  session "who has the machine?" for the holder and the queue.
- A lock left behind by a crashed or closed session, an expired hold or
  a restart clears itself; a session clears a live one only after
  checking it is really stuck, and tells you.
- A project that already keeps its own lock for checks gets a note in
  what waits on you: OK the switch to the machine-wide lock in a session
  in that project, which then makes it. Until then the two locks don't
  see each other.

**Steps,** each skipped when already done:

1. For each project file in `context/projects/` whose project keeps its
   own lock for checks (its `CLAUDE.md` or tool docs describe one), add
   under what waits on the user: "Switch this project's check lock to
   the toolkit's `machine-lock` (global file, "Heavy work and the
   machine lock"): name its heavy commands in its `CLAUDE.md` and retire
   the per-repo lock. Once the user OKs it in a session in this project,
   that session makes the switch." Commit in `context/`.
2. In `context/README.md`, set `Toolkit version seen: 1.3.0`, and
   commit it in `context/`.

## 1.2.0 · 2026-12-13.4: versions, and a status answer that reads in 20 seconds

**Tell the user:**

- The toolkit now has a version: this release is 1.2.0. Each update says
  how big it is: a major one needs something from you, a minor one
  changes how things work, a patch only fixes or rewords. Your Claude
  tells you which versions you went through and what each means for you.
- "What waits on me?" answers in about 20 seconds: one line with the
  quickest win, then the few things that need you today with their
  dates, then the rest. Dormant projects, toolkit lessons and undated
  reminders each fold into one line.
- Dates come in your own time zone, and when two notes disagree it goes
  by the most direct one and the earlier date.
- It says when your toolkit copy was behind GitHub, so you can tell a
  stale answer, and closes with the notes it found stale, fixing the
  ones it can settle from a more direct note.

**Steps,** each skipped when already done:

1. In `context/README.md`, replace the "Toolkit changes seen" or
   "Toolkit version seen" line with `Toolkit version seen: 1.2.0`, and commit it in `context/`.

## 1.1.0 · 2026-12-13.3: merged changes take effect at the next session

**Tell the user:**

- When you merge a change to the toolkit on GitHub, the next session
  already runs it: every session now starts by bringing
  `~/Projects/davids-tools` up to date with GitHub, with no pull by hand.
- It only does that when the checkout is on `main` with no local
  changes. Otherwise (local changes, another branch, offline) it leaves
  it alone and the session says why.
- A session that opens a toolkit PR checks it at the end of its work and
  brings the checkout up to date once you have merged it.

**Steps,** each skipped when already done:

1. Run `~/Projects/davids-tools/hooks/install.sh`, which adds the sync
   hook to `~/.claude/settings.json` once and leaves the rest as it is.
2. Check it with `jq .hooks.SessionStart ~/.claude/settings.json`: an
   entry runs `hooks/sync-toolkit.sh`.

## 1.0.0 · 2026-12-13.2: usage preferences for subagents and reviews

**Tell the user:**

- You can now choose how much of your Claude Code usage sessions spend
  on subagents and reviews, and sessions follow your choice. Five
  settings: how much work runs in parallel, which model takes small
  tasks, and three for review density (how often a session reviews and
  checks its work by hand, how many rounds a review runs, and whether
  the phase-end review runs).
- Tests and scripted runs always run; the settings cover the work that
  spends tokens on judgment: reading and reviewing code, testing by
  hand, screenshots.
- Running work in sequence uses the least usage; usage grows faster than
  the work as more subagents run in parallel. Small tasks can go to
  Sonnet or Haiku to save usage, while reviewer subagents stay on Opus to catch
  what a smaller model missed.
- A project can differ from your defaults: ask its session to change a
  setting for that project alone.

**Steps,** each skipped when already done:

1. When `context/preferences.md` doesn't exist, copy
   `global/PREFERENCES.example.md` there and drop its comment.
2. When the user is here, ask them about every setting in the file, including
   the ones later entries added, one question per setting, as the global file's
   "Talking with the user" says, using the file's explanations: what each choice does and whether it uses more or
   less usage. Mark each answer on its "Choice:" line, and the default the
   file's opening names on a setting they skip. When they are away, mark the
   defaults, leave "Claude Duet" unmarked, and put the questions under what
   waits on them in `context/projects/davids-tools.md`, for their return.
3. Add the file to the index and commit both in `context/`.

## 1.0.0 · 2026-12-13.1: no more main agent; notes move to `context/`

**Tell the user:**

- The main agent is gone. No session starts other sessions any more:
  every session works in its own project, the folder you open it in or
  the project you name, and spreads parallel work over subagents. Open a
  session wherever you want work done, at the Mac or from your phone.
- Ask any session "what waits on me?" or "where do my projects stand?"
  for a status report: the new `what-waits-on-me` skill reads your notes
  and reports, without changing them.
- Your notes moved from `projects/` to `context/`, still a private git
  repo with all its history. Each project's notes are in
  `context/projects/<name>.md`, and `context/README.md` says what lives
  where. Each session keeps its own project's file current; tidying
  across projects is for a session in this repo.
- If you pinned a main-agent conversation, unpin and archive it.

**Steps,** each skipped when already done:

1. When `~/Projects/davids-tools/projects/` exists and `context/` doesn't,
   rename it: `mv projects context`. It keeps its git history. When it
   isn't a git repo, run `git init` in `context/` and commit what is
   there. When neither folder exists, make `context/` as `setup-toolkit`
   step 6 does, and skip the rest of this entry's steps; the next entry
   still runs.
2. Move each project's file and any per-project folder (logs) into
   `context/projects/` with `git mv`, leaving the cross-project files
   (`now.md`, `standing.md`) at the top of `context/`. Commit the moves
   on their own, so `git log --follow` keeps each file's history.
3. Write `context/README.md` from `global/CONTEXT.example.md`, adjusted
   to the files you find, with its "Toolkit version seen" line replaced by
   `Toolkit changes seen: 2026-12-13.1` (a later entry changes it to a version).
4. Update paths inside the notes that name `projects/<file>`, and drop
   lines that only instructed the main agent. Leave the user's quoted
   words and the standing word as they are.
5. Commit in `context/`.
