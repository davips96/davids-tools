---
name: finish-session
description: The details of ending a session that changed files - which status goes where, what to carry out of a worktree, the backup, and how branches are merged when several sessions work in one project. Use when the work is done and about to be merged or cleaned up, or when another session is at work in the same project.
---

# Finishing a session

The steps and their order are in the global file, "Finishing a session".
This adds what each one needs, then the merge when several sessions share
a project. Skip a step with nothing to do.

## The steps in detail

- **Status.** The top of `agent/PLAN.md` says what changed, where the next
  session starts and how to resume; commit it on the branch, so it rides in
  the merge or PR. The project's file in `context/` gets the status as last
  verified and what waits on the user, committed there with
  `git -C ~/Projects/davids-tools/context commit -- <file>` (`git add` first
  for a new one). Replace old lines, since stacked snapshots bury open
  items. On a taken git lock, wait and retry; when another session's edit
  lands first, keep both.
- **Only finished work is merged,** and once a product has shipped,
  incomplete work stays off main. On a public repo without a request for a
  PR, leave the branch ready and say so.
- **Before removing a worktree,** move the git-ignored files worth keeping
  (captures, logs) into the main checkout and fix the pointers to them:
  removing the worktree deletes them.
- **Remove every merged worktree and its branch,** since a leftover reads as
  live work to the next session and holds disk.
- **The private side** (`context/`, `global/USER.md`, `global/MACHINE.md`)
  has no remote. Its backup is a `git bundle` of `context/` plus copies of
  the two files, only the latest, in the folder `global/MACHINE.md` names.

## Several sessions in one project

- **Shared places change only in a merge:** the plan's top, the status lines
  of the project's file in `context/`, and shared files such as a version
  number. Each session adds its own entries under what waits on the user,
  and the user's words, as they come.
- **A session that finds another writing in the main checkout** makes its
  own worktree and carries on.
- **Take a `machine-lock hold` before merging,** then see whether another
  session is still at work in the project: one the session tools show working,
  whose branch the project's file in `context/` doesn't call finished.
- **When one is still at work,** leave your branch and worktree in place.
  Add a line to the project's file in `context/`: the branch, that it is
  finished, how it was checked, and the git-ignored files to carry over.
  Release the hold and say so in the closing report.
- **When none is,** merge your own branch and every branch that file calls
  finished, run the whole check, write the status for all of them, then
  remove those lines, worktrees and branches. A merge note from before 1.7.0
  (`agent/merges/<branch>.md`) counts as such a line; remove it too. On a
  public repo they go into one branch for one PR, never into `main`.
- **A branch nothing calls finished** belongs to a live session, perhaps
  paused on a question, or was kept on purpose. It doesn't hold up the merge:
  leave it and its worktree, and name it in the closing report.
- **A message to another session** reaches it while it works, so say what
  changed and that it can take it in at a clean point. Quote the user.
