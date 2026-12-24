---
name: work-with-duet
description: How a session works when the user follows their projects through Claude Duet - where each fact is saved, the done message to the Duet channel that started it, what an OK given in Duet covers, starting a new project through Duet, and the daily tidy of finished sessions. Use when the SessionStart hook says Claude Duet is on, or when turning the "Claude Duet" setting on or off.
---

# Working with Duet

The user starts work in Duet's channels, often one per project, and hears
about it there. They see what a session sends to the channel and what the
notes Doc says, and may never open the session itself. So a session is done
when its task is done, what the next session or Duet needs is saved, and the
channel has been told.

This skill replaces the global file and the other skills on four things only:
where notes go, who hears the result, when a reminder leaves, and how a new
project's conversation is held. Two files in this skill's folder hold what one
situation needs:

- `new-project.md`, when the opening prompt asks to start a new project, or to
  carry on a new one;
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
2. Note the session id of the Duet channel that started this session, from the
   opening prompt. A later message from Duet carries its current id: use the
   newest one. With no id, the user started the session in Code: they hear the
   result here, and it is saved to the Doc all the same.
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

## An OK given in Duet

- **Name each item when you ask for one:** each file to delete, branch to push or
  PR to merge, so a short yes covers something definite.
- **A short yes ("yes to all three") covers what the user was shown.** Act on it
  when the message carries the question with its items, or when it answers a
  question you sent yourself in this session.
- **When the question is missing,** don't work out from notes what the yes meant.
  Ask Duet to send the question the user was answering, item by item, with their
  yes, and carry on with the rest. Ask the user again only when Duet has no such
  question.
- **When a permission check refuses something the user OK'd in Duet,** leave it
  undone and ask for it in the done message, saying they need to OK it in this
  session.

## Saving to the Doc

- Save before the done message, so the result is there even when the message
  doesn't arrive.
- Change only the lines that settled: replace a line by quoting it, or insert
  under its heading. Other sessions and Duet write there too, so when an edit is
  refused because the line changed, read it again and keep both.
- Write each item to be answered from the Doc alone, on a phone: what it is,
  the options and what each means, the numbers, the date. Number the questions.
- A due reminder sent in a done message stays in the Doc until the user or Duet
  answers it, since a message can go unseen. One given in a reply to the user
  leaves as usual.
- Keep a tab short enough to read in a minute. What only a builder needs goes
  to `agent/`, and a settled item leaves "Waits on the user".

## The done message

After the finishing steps and before the closing report, send the report to the
channel with `SendMessage`, `to` the channel's session id.

- **Send it when the work is done, or when it stops on the user's answer.** Not
  for progress, and not at the end of each turn.
- **The first line says which:** "Done: <what they will find changed>" or
  "Needs your answer: <what about>". The rest is the closing report, complete
  in itself: what changed, what was checked and what wasn't, the PR's link, and
  the questions, numbered. Say when captures are in the session, since Duet may
  not show them.
- **"Delivery isn't confirmed" is the normal answer** to a message that
  arrives: send it once.
- **When it is refused** (such as "is not active"), Duet has replaced the
  session behind that channel. The result is in the Doc, where Duet's own check
  finds it, so send it nowhere else and say in the closing report that the
  message was refused.

## The daily tidy

When the start line says the tidy is yours, do it once your task is finished,
before the closing report. List the sessions (`list_sessions`) and archive each
one that passes every test:

- it was last active before today, in the user's time zone;
- nothing runs in it, and its state isn't waiting for input or failed;
- its last message reports finished work and asks nothing, and nothing in the
  Doc waits on the user for it;
- its work is saved: no uncommitted changes, unmerged branch or open PR, since
  archiving can remove its worktree;
- it isn't pinned or open on screen.

Archive it with `archive_session`. When the app refuses, leave it for another
day; never stop its process to force it. Say in one line of the report which
ones were archived. The user can reopen any of them.
