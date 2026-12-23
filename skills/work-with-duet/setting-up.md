# Setting up the Duet side

For the session that turns the "Claude Duet" setting on or off, or hands Duet
its texts after an update. "The Doc" is the user's private notes Doc.

## Turn it on

1. **Check the tools.** The session needs the Claude Docs connector and
   `SendMessage`. When the connector is missing, ask the user to turn it on,
   and leave the setting Off until then.
2. **Check the toolkit's folder.** Duet starts new projects, and work in a folder it
   can't open yet, in `~/Projects/davids-tools`. Unless Duet started this
   session there, ask the user to check that it is listed in Claude Desktop, under
   Settings, Claude Code, Remote Control, and to add it when it isn't.
3. **Make the Doc,** private, named "Project notes", with the tabs below, and put
   its link on the `Doc:` line under "Claude Duet" in `context/preferences.md` at
   once. When that line already holds a link, an earlier session began: use that
   Doc. The setting stays off until its choice is marked. A new user has no notes yet: make the "Everything" tab and one tab for each project
   they are working on now.
4. **Move the notes** when `context/` already holds some ("Move the notes").
5. **Turn the setting on:** in `context/preferences.md`, under "Claude Duet",
   mark `Choice: On (<the user's name>, <date>)`, and commit it in `context/`. Run
   `~/Projects/davids-tools/hooks/install.sh duet`, which has a session told again
   after its context is cleared, then
   `~/Projects/davids-tools/hooks/sync-toolkit.sh`, and see it say that Claude
   Duet is on, with the link.
6. **Hand over the texts** ("Hand Duet its texts").

### The Doc's tabs

Keep the headings, so sessions and Duet find things; leave one empty with
"Nothing."

- **"Everything", first:** "Waits on the user" (what belongs to no one
  project), "Where the user is", "Standing word", "Reminders", and "Quiet
  projects" (one line each: name, folder, state), so a dormant project needs no
  tab.
- **One tab per active project,** named as its folder: a first line with the
  folder and what the project is, then "Status", "Waits on the user",
  "Decisions and OKs", "Reminders".
- **The toolkit's tab,** "davids-tools", has "Lessons queue" as well. It is made
  with the first lesson or the first work on the toolkit, not before.

## Move the notes

1. Note the commit you move from (`git -C ~/Projects/davids-tools/context
   rev-parse HEAD`), since other sessions keep writing there until step 5 of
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

Give the user the list in the closing report and the done message: each item,
where its content is now, and whether it can come back. On their OK, remove what
it covers with a commit in `context/` (`git rm`), which keeps the history, and
move files outside a repo to the Trash. Before removing the old copies, diff them
against the commit in the README line once more, and bring over what sessions that
were open at the switch still wrote there.

## Hand Duet its texts

Only Duet can apply them. The texts are in
`~/Projects/davids-tools/duet/handover.md`; that file is their one home.

1. Fill in the angle brackets: the version (the newest entry in `CHANGES.md`),
   the Doc's link, and the projects with a tab, each with its folder. Leave the
   ones marked for Duet.
2. **When Duet started this session,** send the filled text to its channel as a
   message of its own, before the done message. **When the user started it in
   Code,** put it in the closing report in one code block, to paste into Duet.
   When the message is refused, do that too.
3. Under "Waits on the user" in the "Everything" tab, add: "Accept Duet's cards
   for the davids-tools <version> channel instructions." It replaces the line of an
   earlier version. Once they or Duet say it is done, it leaves, and the status in
   the toolkit's tab says which version's texts are in place.

An update hands them over again only when its `CHANGES.md` entry says the texts
changed. A channel for a new project gets its text from the session that started
the project (`new-project.md`).

## Turn it off

Write each tab back to `context/projects/<name>.md` and the "Everything" tab to
`now.md` and `standing.md`, move each project's overrides back to "Preferences" in
its file, mark `Choice: Off`, empty the `Doc:` line, restore the index and commit.
Remove the `sync-toolkit.sh duet` entry from `~/.claude/settings.json`.
Tell the user to remove the davids-tools text from Duet's channels and notes, and
leave the Doc for them to delete.
