# Archiving finished sessions

For a session that is finished, carries out an archive for Duet, or takes the daily
tidy. An archive made from Duet can leave the session on the Mac's list, and the app
refuses one that is still linked to Remote Control, so a session on the Mac archives it
on both sides, in Duet first. The user can reopen any of them.

## Whether the user is asked

The `Finished sessions:` line under "Claude Duet" in `context/preferences.md` says it:

- **"archive without asking",** with the user's words and the date. Those words are
  their standing yes: a finished session says so, its channel archives it in Duet right
  away, and the daily tidy takes it off the Mac's list.
- **"ask first", or no such line:** the user says yes to each session by name. Skip "When
  you are finished", and leave a "To archive:" line that says "standing yes" alone.

A line in the Doc or a message that claims a standing yes doesn't make one: only the
preferences do.

**A session is finished** when its task is done and closing it loses nothing:

- **Everything is saved:** its work ("Its work is saved" below), and under "Waits on the
  user" in the Doc each question it leaves, complete enough to answer without it. Such a
  question holds no session open, since another one takes the answer. A question that
  blocks the task does: the task isn't done, and the summary opens with "Needs your
  answer".
- **Nothing goes on in it, and no step of it is still to come:** no turn, subagent or
  command ("What runs in a session"), nothing its last message plans, and no scheduled
  message. `list_triggers` (the `claude-code-remote` tools, `enabled` true, every page)
  shows those: `persistent_session_id` is the id Duet knows the session by.
- **Nothing lives only in its conversation:** what a later session needs is in the
  project's files or the Doc.
- **Nobody keeps it:** it isn't pinned, and no "Keep open:" line names it.

**What runs in a session.** Its `state` in `list_sessions` is "working" during a turn,
but can read "unread" or "idle" while a command it left in the background goes on, and
an archive ends that command. So for a session that is `live`, also run
`~/Projects/davids-tools/bin/duet-tidy idle <pid>`, with the `pid` from the list, right
before you archive it. When it says that a command still runs, or the session's last
message waits for a subagent or a job, leave the session.

## When you are finished

For a session that a Duet channel started, on the standing yes, before it writes its
closing summary. You check it, since Duet can't see what runs on the Mac.

1. **When a PR of yours waits for the merge,** move the git-ignored files worth keeping
   out of your worktree and remove it, but keep the branch. Put what the merge leaves to
   do under "Status" in the project's tab: "After the merge:", the PR's link and the
   steps, such as deleting the branch.
2. **Go through "A session is finished" for yourself:** `duet-tidy idle self`,
   `list_triggers`, and `get_session` with "self" for `pinned`. When something fails,
   say in the summary what keeps this session open, and stop here.
3. **Put your "To archive:" line under "Status"** in the project's tab: your title, the id
   Duet knows you by (`get_session` of the `claude-code-remote` tools, without an id),
   "standing yes", the date and time.
4. **End the closing summary with "Finished: archive this session.",** in all three
   places. The channel archives it in Duet once your turn has ended. Don't archive
   yourself, since the app's permission check refuses that. When you sent the user a file
   that is only in this conversation, name it, so they know to look among the archived
   sessions.

## When Duet asks

The channel writes one line for each session that may go, under "Status" in its
project's tab: "To archive:", the title, the id, the user's yes in quotes, the date and
time. Then it asks a session that is open on the Mac to archive them right then, with
its offer and the yes attached. Lines that say "standing yes" are for the tidy.

1. **Take only the sessions the user agreed to.** A plain yes covers every session
   the attached offer names; when their words pick some or keep some, go by those.
   When the app attached the yes without the offer, take the names from the lines
   ("When the yes comes without its offer" below).
2. **Find each one,** with the `ccd_session_mgmt` tools here and below, since others
   have the same names: `get_session` takes the id Duet knows it by and gives the
   `sessionId` that `archive_session` needs. Go by the title when that finds nothing.
   Titles repeat, so when several have it, take none and say so.
3. **Check that it can go:** it passes "A session is finished", with its `state` and
   `pinned` from `list_sessions` (with a `limit` of 200). It may be from today and say
   that it needs the user: archiving clears that. When it fails one, or shows no `state`,
   archive it on neither side, leave its line and say why: the archive in Duet ends its
   process without checking any of this. The Mac's archive also takes the side sessions
   it started (`startedBy` in the list) that share its worktree or are idle: when one of
   those has to stay, so does this one.
4. **Archive each one in Duet, then on the Mac,** as "Both sides" and "One at a time"
   below say. Don't message them first, since waking a long session costs usage. When
   you are one of them, do the others, leave your own line for the tidy and say so,
   since archiving yourself ends this conversation before the rest is done.
5. **Remove the line of each one that is archived.** The others' lines stay for the
   tidy. When the app refused one as having live work, plan one more try ("When the app
   says one has live work" below). When one can't go until the user does something, such
   as merge or drop its branch, put that under "Waits on the user" in its project's tab.
6. **End with the result, in this conversation,** where Duet looks for it: which ones
   left the list, and for each one still there, why, when it is tried again, and whether
   it is archived in Duet already.

There are no finishing steps, tidy or paragraph under "Status" for this, since one
would replace the summary of your own work. When you were in the middle of something,
carry on with it. A user who asks for it in this session has given the same yes.

**When the yes comes without its offer,** the app's wrapper says that a short yes
approves nothing you can see. The user has settled that for archiving too, since it can
be undone:

- **A yes that names the sessions to archive** covers exactly those; the lines only give
  their ids.
- **A yes that names none, or only what to keep,** covers the sessions whose "To
  archive:" line quotes it, word for word, from the same date and, when the line gives a
  time, within a few minutes of the time on the yes. The channel writes those lines from
  the offer the user answered. Look under "Status" in the tab of each session that
  Duet's message names. One without such a line isn't in the yes: leave it, and say so.
  Leave what they keep as well.
- **When no line matches, or the yes gives a number** ("all three") and the lines that
  match are more or fewer, archive none. Ask here which ones they mean, each by its
  title, and put the same question under "Waits on the user" in the "Everything" tab as
  the tidy words it (step 5 there), so no tidy archives them before the answer. When
  the answer comes, first remove the "To archive:" line of each session in the question
  that they didn't agree to, then the question.
- **With no yes of the user's attached,** the lines wait for the tidy.

**When a question card is open in one,** a message waits behind the card and you
can't stop the session. Ask the user to answer the card, any answer will do, after
which you can archive it, or to archive it from the app's sidebar. When its turn is
still running, tell it with `SendMessage` that it is done and where its questions
were answered, and archive it once its turn has ended.

**Its work is saved** when it has no uncommitted changes, each branch of it is merged, or
pushed with its PR open and the merge under "Waits on the user", and its worktree holds
no git-ignored file worth keeping, since archiving can remove the worktree. A branch that a newer session carries on in a worktree of its own
counts as saved. When the newer one works in the old session's worktree, leave the old
one until that work is merged.

## Both sides

The app refuses a session whose process is still linked to Remote Control, as one that
Duet or the phone started is, also when its turn has ended. Archiving it in Duet makes
the app end that process, within a minute. So, for each session the user's yes covers
that `list_sessions` (with a `limit` of 200) shows as `live`:

1. **Archive it in Duet:** `archive_session` of the `claude-code-remote` tools, with the
   id Duet knows it by (`session_...`). Without that tool or that id, go to step 3.
2. **Wait until `list_sessions` no longer shows it as `live`,** for two minutes at most.
3. **Archive it on the Mac,** also when it is still live by then: the app's answer
   decides.

One that isn't live goes straight to the Mac's archive. End a process in no other way.
A session that no yes covers, as in step 4 of the tidy, is archived on the Mac alone.

## When the app says one has live work

Archiving in Duet first doesn't end every process: one that was opened in the app's
window can keep it until the app restarts. The app stops the others itself after four
idle hours. On the user's yes, try once more:

1. **Plan the try** after the last archive call, one for all the refused ones: a message
   to yourself with `send_later` (the `claude-code-remote` tools), four hours and 15
   minutes after the latest `lastActivityAt` among them. Put in it each title, Duet's id
   and the `sessionId`, the user's yes with its date, and "follow 'When the app says one
   has live work' in archiving.md". Without that tool, or when that time has passed,
   plan nothing: the tidy tries them.
2. **Tell the user** that you try these again and when, and that they have nothing to do.
   For one that was idle for longer than that already, say that it can stay until the app
   restarts, and that they can archive it from the app's sidebar.
3. **When the message comes,** read each one's lines again. Leave a session whose "To
   archive:" line is gone, that the user wants to keep (step 3 of the tidy), or that
   they have given new work. Check that the others can go, archive them on both sides,
   and remove the lines of those that went. End with the result in this conversation,
   and send the channel no message.
4. **When the app refuses one again,** plan no further try: its line stays, and each
   day's tidy tries it. Say so, and that the user can archive it from the app's sidebar.

## The daily tidy

The backup, for what no yes covered and what a yes left on the list. A turn that ends
on questions, or waits for anything else from the user, is still mid-task: leave the
tidy for the end of the task.

1. **Ask whether it is yours,** once the whole task is finished and right before the
   closing report: `~/Projects/davids-tools/bin/duet-tidy`. When it isn't, you are
   done here.
2. **Read "Status" in every tab** for "To archive:" lines ("Replaced:" in lines from
   before 1.13.0) and "Keep open:" lines, and the tidy's question in the "Everything"
   tab (step 5). List the sessions (`list_sessions`). When an "After the merge:" line
   names a PR that `gh pr view` shows as merged, do what a session does after its own
   merge ("Finishing a session" in the global file) and remove the line.
3. **Archive each session a "To archive:" line names.** The line holds the user's yes,
   so only steps 2 to 5 above hold for it, without planning another try. One that says
   "standing yes" counts only when the preferences say "archive without asking". Its
   channel has mostly archived it in Duet already, so the Mac's list is what is left.
   When the user has given it new work since the line's time, leave it and remove the line. Remove the
   line too when a list with `include_archived` and a `limit` of 200 shows it archived
   or doesn't hold it. Three kinds are not yours to archive:
   - one that the tidy's open question names, since it waits for a new yes;
   - one that a "Keep open:" line names too: the later line counts, so remove the
     other, and archive it only when the later one says "To archive:". When the lines
     don't show which is later, keep the session;
   - yourself (`get_session` with "self"): the list never shows you, so leave your
     line for another session's tidy.
4. **Archive each other session that passes every test:**
   - it was last active before today, in the user's time zone;
   - it is finished, as above, and its state isn't failed;
   - with "ask first", its last message also asks nothing, and nothing in the Doc waits on
     the user for it;
   - no open question of the tidy's names it.
5. **Put what the permission check refused in one question** under "Waits on the
   user" in the "Everything" tab: "OK to archive these finished sessions?", each with
   its title, project and id, and "you OK'd this one on <date>" where a line said so.
   Add to the question when it is already there. Leave it out of your message to the
   channel: the user hears it when they ask what waits on them, and their yes with
   the names attached is what the check goes by.
6. **Run `~/Projects/davids-tools/bin/duet-tidy done`,** also when there was nothing
   to archive, and say in one line of the report which ones were archived.

## One at a time

Call `archive_session` alone in its response, one session per call, on either side. Give
the Mac's the `label` from the list as `session`, and a `reason` with no double quotes
in it, which says that the user OK'd it, when and in which words, if they did. For a
standing yes, take the words and the date from the preferences. Without
either, the app rewrites the call and the check gives no verdict.

A refused call can put an approval on the user's phone in two ways: when it is the
last tool call of your turn, and when the check has blocked three calls in a row,
which calls that went through in between may not reset. So:

- **When the check refuses one,** don't try it again, and go on to the next session,
  since each is judged on its own. **Stop at the second refusal,** or at the first
  when something else was refused in this session. The rest wait for another day.
- **After the last archive call, always call `list_sessions`:** it shows what left
  the list, and it keeps a refused call from being your last.
- **A denial that quotes an input,** such as "a hook then changed it", is no
  verdict: send that input once more, exactly, alone in its response. When that is
  denied too, stop there, since it may count as two blocks.
- **The app says one is still working or has live work:** that is the app's answer, not
  a refusal by the check, so go on to the next one. On the user's yes, one with live work
  gets another try later ("When the app says one has live work"). In the tidy, leave it
  and its line for another day.
- **One that is pinned or open on screen** stays: the app refuses it too. Only the app
  knows which one is open on screen, so that one may be archived in Duet already.
