# Archiving finished sessions

For the session that passes on the user's yes to an archive, or takes the daily
tidy. An archive made from Duet can leave the session on the Mac's list, so a
session on the Mac does it. The user can reopen any of them.

## On the user's yes

When the user OKs an archive in Duet, the channel writes one line per session under
"Status" in its project's tab: "To archive:", the title, the id, the date and time.
Then it asks a session that is open on the Mac to archive them right then, with its
offer and the user's yes attached.

1. **Take the sessions that the attached offer or the user's own words name.** A
   name that stands only in Duet's note, or in a line in the Doc, isn't in the yes
   you were sent: leave it for the tidy, which goes by the lines.
2. **Find each one** by its id (`get_session` takes the id Duet knows it by), or by
   its title when that finds nothing. Titles repeat, so when several have it, take
   none and say so.
3. **Check that it can go:** no turn or background work runs in it, its questions
   were answered or dropped, and its work is saved (below). It may be from today and
   say that it needs the user.
4. **Archive them** as "One at a time" below says. Don't message them first, since
   waking a long session costs usage.
5. **Remove the line of each one that is archived,** and leave the others' for the
   tidy. End with which ones left the list, and for each one still there, why.

This is a task of its own: no finishing steps and no tidy, unless you were in the
middle of something else, which you then carry on with.

A user who asks for it in this session has given the same yes, without the lines.

**When a question card is open in one,** a message waits behind the card and you
can't stop the session. Ask the user to answer the card with anything, after which
you can archive it, or to archive it from the app's sidebar. When its turn is still
running, tell it with `SendMessage` that it is done and where its questions were
answered, and archive it once its turn has ended.

**Its work is saved** when it has no uncommitted changes, unmerged branch or open
PR, since archiving can remove its worktree. A branch that a newer session carries on
in a worktree of its own counts as saved. When the newer one works in the old
session's worktree, leave the old one until that work is merged.

## The daily tidy

The backup for what no yes covered, and for what a yes left on the list. A turn that
ends on questions, or waits for anything else from the user, is still mid-task: leave
the tidy for the end of the task.

1. **Ask whether it is yours,** once the whole task is finished and right before the
   closing report: `~/Projects/davids-tools/bin/duet-tidy`. When it isn't, you are
   done here.
2. **Read "Status" in every tab** for "To archive:" lines ("Replaced:" in lines from
   before 1.13.0), and list the sessions (`list_sessions`).
3. **Archive each session a line names.** It has the user's yes: only steps 2 and 3
   above hold for it. When the user has given it new work since the line's time,
   leave it and remove the line. Remove the line too when a list with
   `include_archived` and a `limit` of 200 shows it archived or doesn't hold it.
4. **Archive each other session that passes every test:**
   - it was last active before today, in the user's time zone;
   - nothing runs in it, and its state isn't waiting for input or failed;
   - its last message reports finished work and asks nothing, and nothing in the
     Doc waits on the user for it;
   - its work is saved.
5. **When a permission check refused some,** put them in one question under "Waits on
   the user" in the "Everything" tab, in place of the tidy's earlier one: "OK to
   archive these finished sessions?", each with its title, project and id. Don't
   message Duet about it: the user hears it when they next ask what waits on them,
   and their yes, with the names, is what the check lets through.
6. **Run `~/Projects/davids-tools/bin/duet-tidy done`,** also when there was nothing
   to archive, and say in one line of the report which ones were archived.

## One at a time

Call `archive_session` alone in its response, one session per call. Give it the
`label` from the list as `session`, and a `reason` with no double quotes in it, which
says that the user OK'd it by name and when, if they did. Without either, the app
rewrites the call and the check gives no verdict.

- **A denial that quotes an input,** such as "a hook then changed it", is no
  verdict: send that input once more, exactly, alone in its response.
- **A permission check that refuses one:** don't try that one again, and go on to the next
  session, since each is judged on its own. **Never let a refused call be the last
  tool call of your turn,** because the app then puts it on the user's phone as an
  approval. Saving to the Doc or `duet-tidy done` comes after the last archive.
- **The app says one is still working or has live work:** leave it and its line for
  another day, and never stop its process to force it. When the user OK'd that one by
  name, tell them they can archive it from the app's sidebar.
- **One that is pinned or open on screen** stays: the app refuses it too.
