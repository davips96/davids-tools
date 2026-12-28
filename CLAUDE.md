# The toolkit

This repo is the toolkit every session carries into every project: the
global file (`global/CLAUDE.md`, linked as `~/.claude/CLAUDE.md`), the
skills (`skills/`, linked as `~/.claude/skills`, plus
`.claude/skills/setup-toolkit/` and `.claude/skills/review/` for this
repo alone), the SessionStart
hook (`hooks/`), the tools (`bin/machine-lock`, `bin/personal-skills`,
`bin/duet-tidy` and the checks), the texts for Claude Duet (`duet/handover.md`) and `CHANGES.md`. `README.md` explains it for a newcomer; `agent/INTENT.md`
says what it is for and `agent/PLAN.md` where it stands.

## Public, with a private side

- **The repo is public.** Tracked files never name the user, their
  handles, their projects or their own skills: say "the user" and "a project". Claude Duet,
  the product, can be named.
- **The private side is git-ignored and lives in the main checkout
  only:** `global/USER.md` (the profile), `global/MACHINE.md` (machine
  notes) and `context/` (the sessions' notes and the user's own skills, its own
  private git repo).
  Read it for evidence; never copy its names or quotes into tracked files.

## Changing it

- **The global file is for what every session needs,** in 200 lines at most.
  What one situation needs goes in a skill or a tool's `help`, what a script
  can do goes in the script, and what only toolkit work needs goes here. A
  rule earns its place from what real sessions did with it or without it.
- **Write for an agent:** "when X, do Y", with the reason in one clause when
  it changes what the reader would do; present tense, current state, one idea
  per entry. When the user corrects something, record what to do in that
  situation. Describe the shape wanted, not a count, and reduce output by
  naming where each kind goes. The story of an incident goes in the commit.
- **The lessons queue** in `context/projects/davids-tools.md` holds the
  lessons other projects found; fold them in here, and weigh its "Skill idea"
  lines as the `personal-skills` skill says. Tidying `context/` across projects is
  this repo's work too.
- **A new skill of the toolkit's** needs its line in `.gitignore`, which hides
  everything else in `skills/`, and its row in `README.md`.
- **With the "Claude Duet" setting Off, nothing about Duet reaches a
  session** beyond one line in the global file: the rest is in
  `work-with-duet`, which loads when the hook says the setting is On.
- **A change to the texts in `duet/handover.md`** gets a step in its
  `CHANGES.md` entry: "When Claude Duet is On, hand Duet its texts again
  (`skills/work-with-duet/setting-up.md`)." Only Duet can apply them.
- **Work in a worktree on its own branch,** so the main checkout stays
  on a clean `main` and the SessionStart sync keeps fast-forwarding it,
  and so another session's start never moves files under work.
- **Each change carries its `CHANGES.md` entry and version,** sized as
  the header of `CHANGES.md` says.
- **Run `~/Projects/davids-tools/bin/check-public` before every push**
  (from a worktree, its own copy, `bin/check-public`, checks that
  worktree). It searches what the push would publish (HEAD's files, the
  lines and messages of unpushed commits, authors, the branch name) for
  the words in `context/private-words.txt`. A hit in HEAD is fixed in the
  file; a hit in an earlier commit stays in history, so rewrite that
  commit before pushing.
- **Pushing, the PR and the merge** follow the global file: the user's OK
  to push and open a PR (a request for a PR is that OK); the merge is
  theirs.
- **Check the PR before the last report.** Once it is merged, run
  `~/Projects/davids-tools/hooks/sync-toolkit.sh` so the checkout runs the
  merged version, and say so; while it is open, say the next session
  start picks it up after the merge.
- **Remove the worktree and its branch once merged** ("Finishing a
  session" in the global file), since a leftover reads as live work. A
  session that finds a toolkit worktree whose PR has merged removes it.

## Checking it

- `bin/check-public` (above).
- For a change to `.gitignore`, `bin/personal-skills` or the hook,
  `bin/check-skills`.
- For a change to the Duet side or `bin/duet-tidy`, `bin/check-duet`, and a session run with the
  setting On in a scratch copy: it saves to a test Doc, ends on its closing
  summary, and its message arrives.
- `sh -n` on each changed shell script, and a run of the commands it
  changed (for `bin/machine-lock`, `help`, `status` and a short `run`).
- The review skill, `.claude/skills/review/`, on every change: a
  reviewer subagent reads the diff against its bar.
- `wc -l global/CLAUDE.md` before and after a change to the global file: say
  both in the report. `bin/check-public` refuses more than 200.
