# Archiving finished sessions

For the session that carries out the user's yes to an archive, or takes the daily
tidy. An archive made from Duet can leave the session on the Mac's list, so a
session on the Mac does it. The user can reopen any of them.

## On the user's yes

When the user OKs an archive in Duet, the channel writes one line for each session
they agreed to, under "Status" in its project's tab: "To archive:", the title, the
id, the user's yes in quotes, the date and time. Then it asks a session that is open
on the Mac to archive them right then, with its offer and the yes attached.

1. **Take only the sessions the user agreed to.** A plain yes covers every session
   the attached offer names; when their words pick some or keep some, go by those. A
   name that stands only in Duet's note isn't in the yes: leave it, and say so.
2. **Find each one:** `get_session` takes the id Duet knows it by and gives the
   `sessionId` that `archive_session` needs. Go by the title when that finds nothing.
   Titles repeat, so when several have it, take none and say so.
3. **Check that it can go:** no turn runs in it, its questions were answered or
   dropped, and its work is saved (below). It may be from today and say that it needs
   the user.
4. **Archive them** as "One at a time" below says. Don't message them first, since
   waking a long session costs usage. When you are one of them, do the others, leave
   your own line for the tidy and say so, since archiving yourself ends this
   conversation before the rest is done.
5. **Remove the line of each one that is archived.** The others' lines stay for the
   tidy. When one can't go until the user does something, such as merge or drop its
   branch, put that under "Waits on the user" in its project's tab.
6. **End with the result, in this conversation,** where Duet looks for it: which ones
   left the list, and for each one still there, why.

There are no finishing steps, tidy or paragraph under "Status" for this, since one
would replace the summary of your own work. When you were in the middle of something,
carry on with it. A user who asks for it in this session has given the same yes.

**When a question card is open in one,** a message waits behind the card and you
can't stop the session. Ask the user to answer the card, any answer will do, after
which you can archive it, or to archive it from the app's sidebar. When its turn is
still running, tell it with `SendMessage` that it is done and where its questions
were answered, and archive it once its turn has ended.

**Its work is saved** when it has no uncommitted changes, unmerged branch or open
PR, since archiving can remove its worktree. A branch that a newer session carries on
in a worktree of its own counts as saved. When the newer one works in the old
session's worktree, leave the old one until that work is merged.

## The daily tidy

The backup, for what no yes covered and what a yes left on the list. A turn that ends
on questions, or waits for anything else from the user, is still mid-task: leave the
tidy for the end of the task.

1. **Ask whether it is yours,** once the whole task is finished and right before the
   closing report: `~/Projects/davids-tools/bin/duet-tidy`. When it isn't, you are
   done here.
2. **Read "Status" in every tab** for "To archive:" lines ("Replaced:" in lines from
   before 1.13.0) and "Keep open:" lines, and the tidy's question in the "Everything"
   tab (step 5). List the sessions (`list_sessions`).
3. **Archive each session a "To archive:" line names.** The line holds the user's yes,
   so only steps 2, 3 and 5 above hold for it. When the user has given it new work
   since the line's time, leave it and remove the line. Remove the line too when a
   list with `include_archived` and a `limit` of 200 shows it archived or doesn't
   hold it. Three kinds are not yours to archive:
   - one that the tidy's open question names, since it waits for a new yes;
   - one that a "Keep open:" line names too: the later line counts, so remove the
     other, and archive it only when the later one says "To archive:";
   - yourself (`get_session` with "self"): the list never shows you, so leave your
     line for another session's tidy.
4. **Archive each other session that passes every test:**
   - it was last active before today, in the user's time zone;
   - nothing runs in it, and its state isn't waiting for input or failed;
   - its last message reports finished work and asks nothing, and nothing in the
     Doc waits on the user for it;
   - its work is saved;
   - no "Keep open:" line and no open question of the tidy's names it.
5. **Put what the permission check refused in one question** under "Waits on the
   user" in the "Everything" tab: "OK to archive these finished sessions?", each with
   its title, project and id, and "you OK'd this one on <date>" where a line said so.
   Add to the question when it is already there. Leave it out of your message to the
   channel: the user hears it when they ask what waits on them, and their yes with
   the names attached is what the check goes by.
6. **Run `~/Projects/davids-tools/bin/duet-tidy done`,** also when there was nothing
   to archive, and say in one line of the report which ones were archived.

## One at a time

Call `archive_session` alone in its response, one session per call. Give it the
`label` from the list as `session`, and a `reason` with no double quotes in it, which
says that the user OK'd it by name and when, if they did. Without either, the app
rewrites the call and the check gives no verdict.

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
- **The app says one is still working or has live work:** leave it and its line for
  another day, and never stop its process to force it. When the user OK'd that one by
  name, tell them they can archive it from the app's sidebar.
- **One that is pinned or open on screen** stays: the app refuses it too.
