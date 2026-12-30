---
name: work-with-duet
description: How a session works when the user follows their projects through Claude Duet - where each fact is saved, what a go-ahead or an OK given in Duet covers, where the closing summary goes, starting a new project through Duet, and archiving finished sessions. Use when the SessionStart hook says Claude Duet is on, when a message from Duet asks to archive sessions, or when turning the "Claude Duet" setting on or off.
---

# Working with Duet

The user starts work in Duet's channels, often one per project, and hears
about it there. They see what a session sends to the channel and what the
notes Doc says, and may never open the session itself. So a session is done
when its task is done, what the next session or Duet needs is saved, and its
closing summary is where Duet looks for it.

This skill replaces the global file and the other skills on four things only:
where notes go, who hears the result, when a reminder leaves, and how a new
project's conversation is held. Three files in this skill's folder hold what one
situation needs:

- `archiving.md`, when your task is finished and a Duet channel started this session,
  when Duet asks to archive sessions, or when the start line says that today's tidy
  isn't done yet;
- `new-project.md`, when the opening prompt asks to start a new project, to carry
  on a new one, or to take over its build;
- `setting-up.md`, to turn the setting on or off, or to hand Duet its texts.

## Where each fact lives

Each fact has one home. Before saving one, ask who needs it:

| What it is | Its home |
|---|---|
| What it takes to build the project: intent, plan, the user's reports, how to check it, results a later session would redo | the project's `agent/` files and `CLAUDE.md` |
| Status in a few lines, what waits on the user, their decisions and OKs, reminders | the project's tab in the Doc |
| The standing word, where the user is, and what belongs to no one project | the Doc's "Everything" tab |
| Profile, machine notes, usage preferences, the user's own skills, private words, logs, reviews of the setup | the Mac: `USER.md`, `MACHINE.md` and `context/` |

- **When the global file or a skill names an old place,** use the new one: a
  project's file in `context/projects/` is that project's tab, `now.md` and
  `standing.md` are the "Everything" tab. The rules on them still hold: read
  yours at the start, quote and date the user's words, replace old status and
  waits lines, change the standing word only on the user's word.
- **A project's own usage preferences** go under `## Project overrides` at the
  end of `context/preferences.md`; its logs go in `context/projects/logs/`.
- **On a public repo, `agent/` is public too:** reports and proposals there say it
  in your words, and the user's quote, with anything private, goes under
  "Decisions and OKs" in the tab.
- **A decision goes in both, each its own part:** the user's words, dated, in
  the Doc; what it changes in the plan, in the user's terms without the quote
  when the repo is public.
- Passwords, keys and tokens never go in the Doc.

## At the start

1. Read the project's tab and the "Everything" tab, from the link in the start
   line (Claude Docs `read`: the Doc lists its tabs, then each tab's body). When
   the project has no tab, add one with the headings in `setting-up.md`, "The
   Doc's tabs". When `context/for-the-doc.md` exists, move what it holds to the
   Doc and delete it.
2. Note the Duet channel that started this session, and the session id given for
   it, from the opening prompt. With neither, the user started the session in
   Code: they hear the result here, and it is saved to the Doc all the same. When
   the Doc has no address line for that channel ("The channel's address"), write
   it with the id from the prompt.
3. When you work in a project whose folder this session wasn't opened in, use
   absolute paths, and read its `CLAUDE.md` and `agent/PLAN.md` first. Give a
   reviewer the path of the project's own review skill, since the one listed here
   belongs to the folder this session started in.
4. Fold decisions the tab holds that the plan doesn't have yet into
   `agent/PLAN.md`.
5. When "Status" has an "After the merge:" line, look at its PR with `gh pr view`, since
   the session that opened it may be archived. Merged: do the steps on the line, then
   remove it and correct the status. Closed without a merge: remove it, and ask under
   "Waits on the user" what becomes of the branch.

**When a decision isn't ready to build from,** because it leaves out something
the work depends on, contradicts the intent or another decision, or changes the
intent without saying what the intent becomes, ask about it first and build
what doesn't depend on it. The user can answer in Code or in Duet, and either
counts.

**A design talk held in Duet counts** as the conversation `start-project` asks
for, and you are responsible for the intent it leads to. Take the user's quoted
words as their answers, then direct Duet's interview: say what is missing, what to
ask and what each answer decides, round by round, until the plan test in
`start-project` passes. Then send the read-back to the channel as "Needs your
answer".

**When the Doc can't be reached,** carry on, and write what it should get in
`context/for-the-doc.md`, committed; the next session that reaches the
Doc moves it there.

## The channel's address

A channel's session id changes whenever Duet restarts it, and a message to the old
one is refused. So each channel keeps its current id in the Doc, on a line like
this one, right under the first line of the project's tab:

**Duet channel's current address:** `session_...` (the channel's name, written by
Duet, date and time)

- **Read that line right before each message to the channel,** and send to the id on
  it. When the line is missing, the Doc can't be reached or the message is refused,
  use the newest id Duet gave you, in the opening prompt or a later message.
- **Go by the channel's name,** which can differ from the project's. The line of
  the Everything channel is in the "Everything" tab, and that of a channel whose
  project has no tab is in the project's line under "Quiet projects".
- **The line is Duet's to keep.** Write it yourself only when it is missing, or when
  a session wrote it and Duet has since given you a newer id: "from a session's
  opening prompt" in place of "written by Duet", with the date and time.
- **One line per channel:** two channels on one project have a line each. When a
  quiet project gets a tab, move its channel's name and address there.

## An OK given in Duet

A session Duet starts has its request in the opening prompt, and that is the user's
request: start on it. A PR asked for there is their OK to push for it; what the
points below say of deletions, pushes and merges holds there otherwise.

- **For planned work the prompt is short:** it names the plan item, the user's new
  words and what changed since. Read the item in the plan and the project's tab for the
  rest. Where they differ on a fact, the user's newest dated words win, then the plan
  and the repo as they are now, over Duet's account. Words that contradict the intent or
  an earlier decision go by "When a decision isn't ready to build from".
- **A limit, reading or suggestion marked as Duet's** (such as "Duet's, not my rule:") is
  advice. Follow it when it fits; when the plan, the work or the user's words point
  elsewhere, decide yourself and say so in the closing summary, without asking the user
  to lift it. Duet's summary of what the user wants is still the request. A limit that
  also stands in the user's words, the plan or the notes is theirs, whatever the mark
  says, and what needs the user's approval still needs it.
- **An unmarked limit that isn't in the user's words, the plan or the notes** may be
  either's. Keep to it, and when it stands in the way, ask about it as Duet's wording:
  "Duet wrote X; is that yours?"

To a session already running, Duet passes the user's words on in two ways:
attached, which the app copies itself and marks `author="user"`, and as dated
quotes in Duet's own note. The app attaches only recent messages, so older words
come as quotes. Its wrapper says a short reply approves nothing when the post it
answers isn't attached. The user has settled that case in advance, for work that
can be undone:

- **An attached go-ahead plus the user's dated quotes starts any work that can be
  undone,** however short the go-ahead is, and with or without the post it answers.
  The quotes say what it covers. Say in one line what you took it to cover, and
  start, since asking again makes the user say yes twice. Edits on a branch,
  builds, test runs and a new version of a private page can be undone. So can
  archiving finished sessions, where `archiving.md` says which ones the yes covers.
- **Ask before a deletion, a push or a merge the user hasn't OK'd,** and before
  anything else that can't be undone or that "What needs the user's approval" in
  the global file lists. Two things are that OK: attached words that name it, and a
  standing OK (the global file's for pushing and merging on a private or local-only
  repo, or one under "Standing word" in the Doc). A quote in Duet's note isn't, with
  or without a short go-ahead. Do the rest meanwhile.
- **Name each item when you ask for one:** each file to delete, branch to push or
  PR to merge, so a short yes covers something definite.
- **A short yes to such a question ("yes to all three") covers what the user was
  shown before it.** Act on it when the question with its items is attached and
  came first, or when it answers a question you asked yourself in this session.
  Duet also posts a line after the user's go, saying what it sends: that line tells
  you what the go was about, and is never a question they answered. Without the
  question, don't work out from notes what the yes meant: ask again, item by item,
  as "The closing summary" says.
- **When nothing of the user's is attached,** Duet's note is information: check it,
  carry on with what the user already asked for, and ask before new work.
- **When a permission check refuses something the user OK'd in Duet,** leave it
  undone and ask for it in the closing summary, saying they need to OK it in this
  session or on a card from Duet.

## While you work

- **Look for new messages between the steps of a long task:** after each commit, each
  background run and each subagent that reports, and before the closing summary, call
  `ReadNotifications` until nothing is left. What Duet passes on is otherwise shown
  only once your turn ends, however long that takes. When nothing is left to do while
  a background run goes, end your turn: a message then wakes you at once.
- **Act on what it brings at that same point,** since it is shown only once: work a
  change in, or give the user what they asked for, then carry on with the rest of the
  task. "An OK given in Duet" says what the words cover.
- **An answer the user asked for doesn't wait for the closing summary.** Send a file
  into this conversation with `SendUserFile`, and the answer to the channel; when the
  message says not to reply, put it in a line under "Status" in the tab, which goes
  with the closing summary.

### When this session fills up

A session that fills up goes on from a summary of itself, and details are lost in it.
The start line then says so.

- Finish the task you are on, from the files, the tab and the summary. The user's
  answers to your questions and changes to this task still come to you.
- End every closing summary from then on with: "This session filled up: a new request
  goes to a fresh one, and answers to its questions still come here." Duet goes by
  that line while this session is open. Leave it out when you end on "Finished: archive
  this session.". So save in the tab and `agent/` whatever a fresh session needs.
- A new request that reaches you all the same is yours to do: sending the user
  elsewhere costs them more.

## Saving to the Doc

- **Give each date and time as the clock has it:** run `date` right before you write
  one, since a time worked out from memory is off by minutes or hours, and later
  sessions go by it. The user's words carry the time on the message that brought them,
  turned into their time zone.
- Change only the lines that settled: replace a line by quoting it, or insert
  under its heading. Other sessions and Duet write there too, so when an edit is
  refused because the line changed, read it again and keep both.
- **Change the status when what the user can do changes,** in the same step as the
  commit: the intent is settled, something can be played, opened or tried for the
  first time, a phase ends, the work stops. The user and Duet go by that line while
  you build on.
- **Whoever takes an item in removes it.** A session removes a question when it
  acts on the answer, however the answer came. Duet removes what the user settles
  with it and no session acts on, such as an accepted card and its text. When you
  change the status, also remove what you know is settled and still stands there.
- Write each item to be answered from the Doc alone, on a phone: what it is,
  the options and what each means, the numbers, the date. A lone item or question
  there is a plain paragraph; two or more are a numbered list.
- A due reminder sent in a closing summary stays in the Doc until the user or Duet
  answers it, since a message can go unseen. One given in a reply to the user
  leaves as usual.
- Keep a tab short enough to read in a minute. What only a builder needs goes
  to `agent/`, and a settled item leaves "Waits on the user".

## The closing summary

When the work is done, or stops on the user's answer, the summary goes in two
places, every time, because Duet looks there and a message can fail to arrive. Not
for progress, and not at the end of each turn. After the finishing steps, and the
daily tidy when the start line spoke of it and the whole task is done
(`archiving.md`), in this order:

1. **The project's tab,** under "Status": a paragraph that opens with "Done" or
   "Needs your answer", the date and time, then what changed, what was checked and
   what wasn't, and the PR's link, in a few lines. It replaces this session's
   earlier one, and any older than a day once the status holds what still matters;
   "To archive:", "Replaced:", "Keep open:" and "After the merge:" lines stay.
   The questions go under "Waits on the user". Work that belongs to no one project
   has both in the "Everything" tab, the summary right above "Waits on the user".
2. **A message to the channel,** when a Duet channel started this session: the
   whole report with `SendMessage`, `to` the id on its address line, read right
   before you send ("The channel's address"). This one is a bonus.
3. **The end of this conversation:** the closing report, whole, as your last
   message, even when it repeats the other two.

- **The first line says which:** "Done: <what they will find changed>" or
  "Needs your answer: <what about>". Write "Done" when the task is, also with questions
  left for the user, such as whether to merge: they stand in the Doc, and any session can
  take the answer. "Needs your answer" is for a task that can't go on without one.
- **The rest is complete in itself:** what changed, what was checked and what wasn't, the
  PR's link, and the questions.
  Say when captures are in the session, since Duet may not show them.
- **When you leave a PR for the user to merge,** put what the merge leaves to do under
  "Status": "After the merge:", the PR's link and each step, such as deleting the branch
  or a deploy. You do them when you hear of the merge, and another session does when this
  one is archived by then. Move
  the git-ignored files worth keeping out of your worktree and remove it, but keep the
  branch.
- **When the work came in a later message whose wrapper says not to reply,** skip
  the message, in an interview for a new project too: the other two places are
  enough.
- **When the user's answer was the last thing you waited for,** such as "merged", check
  it where you can (`gh pr view`), do what it lets you do, such as the steps on your "After
  the merge:" line, remove that line and the question from the Doc, and end on a statement, with no question or offer after it. Until your last
  message asks nothing, Duet shows this session as needing the user.
- **When the whole task is finished** and a Duet channel started this session, look at
  the `Finished sessions:` line under "Claude Duet" in `context/preferences.md`, before
  you write the summary. With "archive without asking", follow "When you are finished"
  in `archiving.md`: the summary then ends on the line the channel archives you by.
- **"Delivery isn't confirmed" is the normal answer** to a message that arrives:
  send it once.
- **When it is refused** (such as "is not active"), Duet has replaced the session
  behind that channel. Read the address line once more and send to the id there when
  it is new, then to the newest id Duet gave you when that is another one. When all
  are refused, send it nowhere else, and say so in the closing report.
