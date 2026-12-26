---
name: work-with-duet
description: How a session works when the user follows their projects through Claude Duet - where each fact is saved, what a go-ahead or an OK given in Duet covers, where the closing summary goes, starting a new project through Duet, and the daily tidy of finished sessions. Use when the SessionStart hook says Claude Duet is on, or when turning the "Claude Duet" setting on or off.
---

# Working with Duet

The user starts work in Duet's channels, often one per project, and hears
about it there. They see what a session sends to the channel and what the
notes Doc says, and may never open the session itself. So a session is done
when its task is done, what the next session or Duet needs is saved, and its
closing summary is where Duet looks for it.

This skill replaces the global file and the other skills on four things only:
where notes go, who hears the result, when a reminder leaves, and how a new
project's conversation is held. Two files in this skill's folder hold what one
situation needs:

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
  builds, test runs and a new version of a private page can be undone.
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

## Saving to the Doc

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
for progress, and not at the end of each turn. After the finishing steps, in this
order:

1. **The project's tab,** under "Status": a paragraph that opens with "Done" or
   "Needs your answer", the date and time, then what changed, what was checked and
   what wasn't, and the PR's link, in a few lines. It replaces this session's
   earlier one, and any older than a day once the status holds what still matters;
   a "Replaced:" line stays for the tidy.
   The questions go under "Waits on the user". Work that belongs to no one project
   has both in the "Everything" tab, the summary right above "Waits on the user".
2. **A message to the channel,** when a Duet channel started this session: the
   whole report with `SendMessage`, `to` the id on its address line, read right
   before you send ("The channel's address"). This one is a bonus.
3. **The end of this conversation:** the closing report, whole, as your last
   message, even when it repeats the other two.

- **The first line says which:** "Done: <what they will find changed>" or
  "Needs your answer: <what about>". The rest is complete in itself: what changed,
  what was checked and what wasn't, the PR's link, and the questions.
  Say when captures are in the session, since Duet may not show them.
- **When the work came in a later message whose wrapper says not to reply,** skip
  the message, in an interview for a new project too: the other two places are
  enough.
- **"Delivery isn't confirmed" is the normal answer** to a message that arrives:
  send it once.
- **When it is refused** (such as "is not active"), Duet has replaced the session
  behind that channel. Read the address line once more and send to the id there when
  it is new, then to the newest id Duet gave you when that is another one. When all
  are refused, send it nowhere else, and say so in the closing report.

## A session that a newer one replaced

A session that ended on a question goes on saying that it needs the user after a
newer one has their answers. The Duet channel that started it offers to archive it.
On the user's yes it does, and adds a line under "Status" in the project's tab:
"Replaced:", the session's title, its id, the date and the time. Archiving from Duet can leave the
session on the Mac's list, still asking, so the daily tidy archives it there too.

When the user asks you to close one:

1. Check that its work is saved (the tidy's test below) and that its questions were
   answered elsewhere. When something is left to save or do, tell the user first.
2. Archive it with `archive_session`, without messaging it, since waking a long
   session costs usage. One that ended its turn on a question archives like any
   other.
3. The app refuses one it counts as still working:
   - its turn is running: tell it with `SendMessage` that it is done and where its
     questions were answered, and archive it once its turn has ended;
   - a question card is open in it: a message waits behind the card, and you can't
     stop the session. Ask the user to answer the card with anything, after which
     you can archive it, or to archive it from the app's sidebar.

## The daily tidy

When the start line says the tidy is yours, do it once the whole task is finished,
right before the closing report. A turn that ends on questions, or that waits for
anything else from the user, is still mid-task: leave the tidy for the end. When that
end comes on a later day, skip it, since that day's first session has its own.

Read "Status" in every tab of the Doc for "Replaced:" lines, list the sessions
(`list_sessions`), and archive each one that passes every test:

- it was last active before today, in the user's time zone;
- nothing runs in it, and its state isn't waiting for input or failed;
- its last message reports finished work and asks nothing, and nothing in the
  Doc waits on the user for it;
- its work is saved: no uncommitted changes, unmerged branch or open PR, since
  archiving can remove its worktree;
- it isn't pinned or open on screen.

A session that a "Replaced:" line names has the user's yes already: it may be from
today, wait for input and end on a question, and only the tests on running, saved
work and being pinned or open hold. A branch that the newer session carries on in a
worktree of its own counts as saved. When it works in the old session's worktree,
leave the old one until that work is merged, since archiving can remove the
worktree. When the user has given the old session new work since the line's time,
leave it and remove the line.

Find it by the line's id (`get_session` takes the id Duet knows it
by), or by its title when that finds nothing. Titles repeat, so when several have
that title, take none and say so in the report. Remove the line once the session is
archived, or when a list with `include_archived` and a `limit` of 200 shows it
archived or doesn't hold it.

Archive them one at a time with `archive_session`. One that the app refuses as still
working stays for another day; never stop its process to force it. When a permission
check refuses one, end the tidy there and leave the rest for another day, since each
further try can put an approval on the user's phone: don't try again or ask about it.
Say in one line of the report which ones were archived. The user can reopen any of
them.
