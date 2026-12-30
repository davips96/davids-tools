# Setting up the Duet side

For the session that turns the "Claude Duet" setting on or off, or hands Duet
its texts after an update. "The Doc" is the user's private notes Doc.

## Turn it on

1. **Check the tools.** The session needs the Claude Docs connector and
   `SendMessage`. When the connector is missing, ask the user to turn it on,
   and leave the setting Off until then.
2. **Check that Duet can start sessions on the Mac.** Duet starts new projects, and
   work in a folder it can't open yet, in `~/Projects/davids-tools`. Unless Duet
   started this session there, ask the user to do "Let Duet start sessions on the
   Mac" below for that folder.
3. **Make the Doc,** private, named "Project notes", with the tabs below, and put
   its link on the `Doc:` line under "Claude Duet" in `context/preferences.md` at
   once. When that line already holds a link, an earlier session began: use that
   Doc. The setting stays off until its choice is marked. A new user has no notes yet: make the "Everything" tab and one tab for each project
   they are working on now.
4. **Ask when Duet should check, and how finished sessions leave,** in one message, and
   write the answers on the "Check times:", "Follow-ups:" and "Finished sessions:" lines
   under "Claude Duet" in
   `context/preferences.md`: how often, and between which hours, it looks at open
   sessions; and how long after it passes on their words it looks at the session.
   Name the defaults there, which they get when they don't mind. "archive without
   asking" needs their own words, so write it only when they chose it: `Finished
   sessions: archive without asking (<name>, <date>, on "<the question>": "<their
   words>")`. Say with it that a finished session leaves Duet right away and the Mac's
   list with the daily tidy, and that the app's permission check may still refuse some
   there, which then wait for a yes by name. Only the user can loosen that check, in
   their own settings; don't change it for them.
5. **Move the notes** when `context/` already holds some ("Move the notes").
6. **Turn the setting on:** in `context/preferences.md`, under "Claude Duet",
   mark `Choice: On (<the user's name>, <date>)`, and commit it in `context/`. Run
   `~/Projects/davids-tools/hooks/install.sh duet`, which has a session told again
   after its context is cleared, then
   `~/Projects/davids-tools/hooks/sync-toolkit.sh`, and see it say that Claude
   Duet is on, with the link.
7. **Hand over the texts** ("Hand Duet its texts").

### Let Duet start sessions on the Mac

Two things in Claude Desktop, under Settings, Claude Code (Code in some versions).
Only the user can change them:

1. **The menu "Use Remote Control from your phone and other devices"** is on
   "Continue and start new sessions". "Only start new sessions" also lets Duet start
   them, but sessions the user starts at the Mac then don't connect. With the other
   two choices, Duet can't start sessions on the Mac. Some versions show no such menu: go on
   with the folder, and when Duet still can't start a session there, ask the user to
   run `claude remote-control` in that folder in a terminal and leave it running.
2. **The folder is in the list of folders** for Remote Control there. Adding it
   marks it as trusted.

Claude Desktop stays open and the Mac awake. The menu's names come from
`https://code.claude.com/docs/en/desktop`: when the app shows others, go by the app.

### The Doc's tabs

Keep the headings, so sessions and Duet find things; leave one empty with
"Nothing."

- **"Everything", first:** the address line of the Everything channel, "Waits on the user" (what belongs to no one
  project), "Where the user is", "Standing word", "Reminders", and "Quiet
  projects" (one line each: name, folder, state), so a dormant project needs no
  tab.
- **One tab per active project,** named as its folder: a first line with the
  folder and what the project is, the address line of its Duet channel (`SKILL.md`,
  "The channel's address"), then "Status", "Waits on the user", "Decisions and
  OKs", "Reminders".
- **Each project's Duet channel is named in the Doc,** since the names can differ:
  on the tab's address line, or, until there is one, as "Its Duet channel is
  <name>." in the tab's first line or in a quiet project's line. A project known to
  have none says "No Duet channel."
- **The toolkit's tab,** "davids-tools", has "Lessons queue" as well. It is made
  with the first lesson or the first work on the toolkit, not before.

## Move the notes

1. Note the commit you move from (`git -C ~/Projects/davids-tools/context
   rev-parse HEAD`), since other sessions keep writing there until step 6 of
   "Turn it on". Before marking the setting On, bring over what changed since:
   `git -C ~/Projects/davids-tools/context diff <commit> -- projects now.md
   standing.md`.
2. Give each part of each file its home, by the table in `SKILL.md`:
   - to the Doc: status as last verified, in a few lines; what still waits on
     the user; their words that settle something still in force, quoted and
     dated; reminders;
   - to that project's `agent/`: what a builder needs and the repo doesn't have
     yet. Check the repo first, since most of it is there. A session in that
     project makes the change; this one may when the "Changes to another project"
     preference would let it change that project's `CLAUDE.md`. Until it is made,
     list it under "Move into the project" at the end of its tab's "Status", with
     the old file it is in;
   - to `context/preferences.md`, under "Project overrides": a project's own
     usage preferences;
   - nowhere: what is settled, played, answered or superseded, and an old line on
     where the user is. It stays in `context/`'s git history.
   A reminder whose date has passed still moves, with its date.
3. Check it: read the Doc back, and go through each old file once more for a
   waiting item, a quoted decision still in force or a reminder that has no
   home. Fix what is missing.
4. Put a line at the top of `context/README.md`: "The notes about projects moved
   to the Doc on <date>, from commit <commit>. `projects/*.md`, `now.md` and
   `standing.md` are old copies, kept until the user OKs removing them." Bring
   its index in step.

### Clean up

Look for what older versions and the move left behind, and list it; delete
nothing yet:

- the old copies in `context/` that the move left;
- a `projects/` folder in the toolkit beside `context/`, and
  `~/.claude/CLAUDE.md.before-toolkit` or `skills.before-toolkit`;
- merged branches and worktrees of the toolkit, and merge notes
  (`agent/merges/`);
- text about the old ways: instructions pasted into Duet before these ones,
  notes that speak of a main agent.

Give the user the list in the closing summary: each item,
where its content is now, and whether it can come back. On their OK, remove what
it covers with a commit in `context/` (`git rm`), which keeps the history, and
move files outside a repo to the Trash. Before removing the old copies, diff them
against the commit in the README line once more, and bring over what sessions that
were open at the switch still wrote there.

## Hand Duet its texts

Only Duet can apply them. The texts are in
`~/Projects/davids-tools/duet/handover.md`; that file is their one home.

1. Fill in everything in angle brackets, and leave "(your current session id)" as it
   is:
   - the version (the newest entry in `CHANGES.md`) and the Doc's link;
   - the projects that have a tab or a channel, each with its folder and channel.
     Take the channel from the Doc ("The Doc's tabs"), and never look for a folder
     named as the channel. When the Doc doesn't name a project's channel, write
     "channel not named in the notes": Duet can see the channels and finds out;
   - one copy of the channel instructions for each channel, and one for each project
     with a tab whose channel isn't named, with the project's name for the channel's.
     A project that says "No Duet channel." gets none;
   - the two lines for finished sessions, from "The lines for finished sessions" at the
     end of `handover.md`, by the "Finished sessions:" line under "Claude Duet" in
     `context/preferences.md`;
   - the check times and follow-ups, from "Claude Duet" in
     `context/preferences.md`, or its defaults when the lines are missing. When the
     user wants no follow-ups, leave out the words about them in both texts.
   Count each filled channel text: a channel holds 2,000 characters. When one is
   over, shorten how the check times are written, then leave out the line that starts
   "Won't act on my go?", which the notes for Everything hold too.
2. Put the filled texts in the closing report, in one code block, where Duet can
   read it or the user can paste it. When a Duet channel started this session, also
   send them there first, as a message of their own (`SKILL.md`, "The channel's
   address"). Save them in the toolkit's tab too, in a code block under "Texts for
   Duet", in place of an earlier version's, since a message can fail to arrive. Duet
   removes that section once the texts are in place.
   When the `CHANGES.md` entry says only the "Notes for Everything" changed, hand
   over those alone: leave out the channel texts, the list of projects and point 1 of
   the opening, number the rest from 1, and in step 3 write only the status, since
   the notes need no card.
3. Under "Waits on the user" in the "Everything" tab, add: "Accept Duet's cards
   for the davids-tools <version> channel instructions." It replaces the line of an
   earlier version. Once they or Duet say it is done, it leaves. The status in the
   toolkit's tab says "The <version> texts are handed to Duet" now, and that they are
   in place once they are.

An update hands them over again only when its `CHANGES.md` entry says the texts
changed. A channel for a new project gets its text from the session that started
the project (`new-project.md`). When the user changes their check times or how finished
sessions leave, write it in `context/preferences.md` and hand the texts over again.

## Turn it off

Write each tab back to `context/projects/<name>.md` and the "Everything" tab to
`now.md` and `standing.md`, move each project's overrides back to "Preferences" in
its file, mark `Choice: Off`, empty the `Doc:` line, restore the index and commit.
Remove the `sync-toolkit.sh duet` entry from `~/.claude/settings.json`.
Tell the user to remove the davids-tools text from Duet's channels and notes, and
leave the Doc for them to delete.
