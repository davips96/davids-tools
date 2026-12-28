# davids-tools

A way of working with Claude Code: you talk a project through with Claude,
then Claude plans it, builds it, checks it and reviews it while you are
away, and you steer from what you see. This repo is what every session
carries into every project to make that work: one global instructions
file, a few skills, and a shape for each project's planning files.

It grew out of real projects, and the lessons those projects taught are
written into the files. It assumes a **Mac** running Claude Code's
**desktop app**, and the machine notes are about macOS. **Claude Duet**,
connected to the Mac, can be how you work instead: you ask for work in its
channels and hear back there (see "Using Claude Duet").

**If you are an agent reading this for a newcomer:** read this file, then
run the setup skill in `.claude/skills/setup-toolkit/SKILL.md` with them.
Don't make the symlinks or write their profile before that conversation.

## How the work runs

- **Every session works in its own project:** the folder you open it in,
  or the project you name. It sizes each task first: a small one it just
  does, a medium one it builds while subagents read and review, and a
  large one it runs as a manager, mapping what depends on what and handing
  independent pieces to subagents in parallel (the `manage-subagents`
  skill). No session starts another: you open a session wherever you want
  work done, at the Mac or from your phone. Several sessions can share a project,
  each on its own branch; the last to finish merges the finished ones and
  cleans up (the `finish-session` skill).
- **A building session** runs a build, check and review loop with a
  reviewer subagent, and keeps going across tasks until something needs
  you. It leaves its report in its last message, at the top of the
  project's plan, and in the project's notes.
- **The notes live in `context/`,** a private git repo beside this one:
  one file per project, kept current by the session working there, with
  what the tools can't tell the next session (your answers and
  decisions, what waits on you, what was checked and how it came out).
  Its `README.md` is the index of what lives where. One file per project
  keeps parallel sessions out of each other's way.
- **Ask any session "what waits on me?"** or "where do my projects
  stand?": the `what-waits-on-me` skill reads `context/` and answers
  in about 20 seconds, quickest win first; it only changes a note to
  correct a fact a more direct note settles, or to remove a reminder it
  delivered. When you work through Claude Duet, the notes about projects are in a
  private Doc instead, and you ask Duet.
- **You choose how much usage goes to subagents and reviews:** whether
  work runs in sequence (the least usage) or in parallel and how wide,
  whether each subagent's model is matched to its piece (Sonnet for
  well-described work a check can prove, Opus for the rest and for every
  review), and how dense reviews are: how often a session reviews and
  checks by hand, how many rounds a review runs, and whether a phase ends
  with a review. Turning a setting up catches more and costs more. Tests
  and scripted runs always run. One more setting says whether an OK you give in one
  session lets it change another project's own instructions. Your
  defaults are in `context/preferences.md`, and a project can differ.
- **Your own skills go with you.** What a project teaches can become a skill
  that every later project loads: ask any session to "make this a skill of
  mine". It lives in `context/skills/`, private and backed up with your notes.
  Sessions also queue ideas for skills without interrupting you; one that works on
  this toolkit weighs them across your projects and recommends the good ones, and
  you decide. Starting a project picks the ones that fit it. A skill stays private
  until you choose to share it.
- **You talk to a project's session directly** to start a project (the
  `start-project` skill) and for design conversations that change what
  gets built; the same session then builds it.

The global file's "Sessions, subagents and context" has the details.
Each session starts by fast-forwarding this checkout to `origin/main`
(a hook, `hooks/sync-toolkit.sh`), so a change merged on GitHub is what
the next session runs; it leaves the checkout alone, and says so, when
it has local changes or is on another branch. Every change merged here
is a release with a semantic version (major: you need to act; minor:
something works differently; patch: fixes and wording), and
`CHANGES.md` says what each one means for you. The same hook compares it
with the version you last heard about, and the first session it tells about
a new one tells you what changed. A copy from before 1.1.0 has no hook yet: ask
any session to "pull davids-tools, then do what its `CHANGES.md` says". When a
copy stopped updating, for example because you added skills of your own to it, ask
any session: "In ~/Projects/davids-tools, run `git fetch`, then free the checkout
as `git show origin/main:CHANGES.md` says, keeping my skills".

**The global file holds 200 lines at most,** the size Anthropic advises, since
every session loads it and follows a short file better than a long one. What
one situation needs lives in a skill, and `bin/check-public` refuses a longer
file before a push.

## The files

### The shared side (tracked, the same for everyone)

```
global/CLAUDE.md          the global file, 200 lines at most: how to work with the user,
                          what needs their approval, sessions, subagents and context, how
                          projects run, the writing standard. ~/.claude/CLAUDE.md links here.
global/MACOS.md           macOS quirks that hold on any Mac (signing prompts, debugger
                          prompts, BSD sed, zsh, locked screens)
global/USER.example.md    the template for your profile
global/MACHINE.example.md the template for your machine notes
global/CONTEXT.example.md the template for the index of your context/ repo
global/PREFERENCES.example.md
                          the template for your usage preferences, with what each
                          choice costs, and whether you work through Claude Duet
duet/handover.md          the texts Claude Duet works by, which a session hands to it
CHANGES.md                each version and what changed, for a session to tell you
bin/check-duet            checks what the hook tells a session about Claude Duet, with the
                          setting off and on
hooks/sync-toolkit.sh     the SessionStart hook that fast-forwards this checkout to
                          origin/main, so a merged change is what the next session runs,
                          and says when CHANGES.md has news for you, or that you work
                          through Claude Duet
hooks/install.sh          adds that hook to ~/.claude/settings.json; with "duet", one that
                          repeats the Duet line after a session's context is cleared
bin/machine-lock          one machine-wide queue for heavy work (builds, test suites,
                          benchmarks, renders, captures), so each runs with the machine to
                          itself; `machine-lock help` says how sessions use it
bin/check-public          checks what a push would publish (committed files, unpushed
                          commits, the branch name) for the private words in
                          context/private-words.txt, and the global file's length
bin/personal-skills       links your own skills from context/skills/ into skills/, and takes
                          a new one in; the SessionStart hook runs it
bin/duet-tidy             says which session does the day's tidy of finished sessions, when
                          you work through Claude Duet, and counts it once it is done
bin/check-skills          checks in scratch copies that your own skills load, stay private
                          and survive an update
skills/                   ~/.claude/skills links here, so each is /<name> everywhere. Git
                          tracks the toolkit's own and ignores the rest
.claude/skills/setup-toolkit/   the setup skill, available in this repo only
CLAUDE.md, .claude/skills/review/
                          this repo's own project file and review skill, for sessions
                          that change the toolkit
agent/                    this repo's own intent and plan, in the shape every project uses
```

The global file says "the user" throughout and never names a person or a
project, so the repo can be shared as it is.

### The private side (git-ignored, yours alone)

```
global/USER.md      your profile: who you are, in your own words. The global file
                    imports it, so every session reads it at start.
global/MACHINE.md   facts about your machine: hardware, signing identities, which
                    tools are installed, how it behaves while you are away
context/            the sessions' notes about your projects, their own private git
                    repo: README.md (the index), projects/<name>.md one per
                    project, now.md for where you are and dated reminders,
                    preferences.md for your usage preferences,
                    standing.md for your standing OKs, which change only when
                    you say so, skills/ for your own skills, reviews/ for
                    reviews of the setup itself, and
                    private-words.txt, the names bin/check-public keeps out of
                    this repo
```

Your words stay as quotes in your profile: sessions quote it rather than
paraphrase it, since a paraphrase loses what you mean. Where the profile
and the global file differ about you, the profile wins.

### In each of your projects

Every project gets the same named parts under `agent/`, so you and any
session know where to look:

- `agent/INTENT.md`: what the product is for, who it is for, how it looks
  and feels, the MVP and what is out of scope. It changes only with your
  agreement.
- `agent/PLAN.md`: the phases, with the MVP marked. Its top says where
  things stand and where the next session starts.
- `agent/reports/`: one file per bug or change you report, in your words.
- `agent/proposals/`: one file per design talk, the session's written
  proposal with its questions; its top says where your answers went.
- specs and design files when the plan needs them.

Plus the project's own `CLAUDE.md` (how to build, run and check it) and its
review skill in `.claude/skills/review/`. `start-project` writes all of
these from a conversation with you; this repo's own `agent/` shows an
intent and a plan.

## Skills

| Skill | Source | What it does |
|---|---|---|
| `setup-toolkit` | this repo | Explains the toolkit, interviews you for your profile and machine notes, and makes the symlinks. Run it from this repo's folder. |
| `what-waits-on-me` | this repo | A status report across your projects, read from `context/`; loads when you ask "what waits on me?" or "where do my projects stand?" |
| `start-project` | this repo | The conversation that starts, extends or onboards a project; ends with the intent read back, the project's `CLAUDE.md`, its review skill and its plan |
| `manage-subagents` | this repo | How a session runs a large task: maps the pieces and what they need, runs rounds in parallel, picks a model for each, and checks what comes back |
| `finish-session` | this repo | The details of ending a session: where the status goes, what to carry out of a worktree, the backup, and merging when several sessions share a project |
| `work-with-duet` | this repo | How a session works when you use Claude Duet: where each fact is saved, what a go-ahead given there covers, where the closing summary goes, archiving finished sessions, starting a new project from Duet, and turning the setting on or off |
| `personal-skills` | this repo | How a skill of your own is suggested, made, changed, removed or shared |
| `tech-debt-pass` | this repo | A review of one area of existing code, run only when you ask: real issues go into the plan, small ones are built right away |

## Install

The paths in the files assume the clone lives at `~/Projects/davids-tools`.
Clone it there, open Claude Code in that folder, and run `/setup-toolkit`.
To do it from Claude Duet, see "Using Claude Duet" below.
It walks you through everything below, starting with what you already have
in `~/.claude`.

By hand, the install is below. First, if `~/.claude/CLAUDE.md` or
`~/.claude/skills` already exists as a real file or folder, move it aside
(for example to `~/.claude/CLAUDE.md.before-toolkit`) and fold what you
want to keep into your profile: the links replace them,
and `ln -s` onto an existing folder puts the link inside it instead. Your old
skills go in `context/skills/`, once the steps below have made `context/`.

```bash
git clone <this-repo> ~/Projects/davids-tools
```

```bash
cp ~/Projects/davids-tools/global/USER.example.md ~/Projects/davids-tools/global/USER.md
```

```bash
cp ~/Projects/davids-tools/global/MACHINE.example.md ~/Projects/davids-tools/global/MACHINE.md
```

```bash
ln -s ~/Projects/davids-tools/global/CLAUDE.md ~/.claude/CLAUDE.md
```

```bash
ln -s ~/Projects/davids-tools/skills ~/.claude/skills
```

```bash
mkdir -p ~/Projects/davids-tools/context/projects && git -C ~/Projects/davids-tools/context init
```

```bash
cp ~/Projects/davids-tools/global/CONTEXT.example.md ~/Projects/davids-tools/context/README.md
```

Then fill in the two private files, drop the index's comment and set its
version to the newest entry's in `CHANGES.md`, and commit the index in
`context/`. `now.md` and `standing.md` come as sessions need them. Write
`context/private-words.txt` too: your name and handles, your projects' names and
anything else that must stay out of this public repo, one per line. Then copy each
old skill's folder into `context/skills/`, and take it in:

```bash
~/Projects/davids-tools/bin/personal-skills add <name>
```

```bash
cp ~/Projects/davids-tools/global/PREFERENCES.example.md ~/Projects/davids-tools/context/preferences.md
```

Mark a choice for each setting in it, drop its comment, and commit it in
`context/`.

```bash
~/Projects/davids-tools/hooks/install.sh
```

That adds the sync hook to `~/.claude/settings.json` (it needs `jq`,
which ships with recent macOS). By hand, add this entry to the `"hooks"` object there, or append its
inner object to a `SessionStart` list you already have:

```json
"SessionStart": [{"matcher": "startup|resume", "hooks": [{"type": "command",
  "command": "~/Projects/davids-tools/hooks/sync-toolkit.sh", "timeout": 20}]}]
```

Sessions read the global file when they start, so a session that was
already open keeps the old one; open a new session to see the change.

## Working with sessions

Open a session whenever you have something to get done: in the desktop
app's Code tab, in a project's folder for work there, or in any folder to
ask "what waits on me?", "where is the X project?" or "spin up the Y
project". There is nothing to pin. Each session keeps its project's notes
in `context/` current, so the next one picks up from them.

## Using Claude Duet

The toolkit works from Claude Code alone, and that is the default. When you
follow your projects through Claude Duet instead, turn on its setting: ask any
session to "turn on Claude Duet in davids-tools", or say so during setup. Then:

- **You work in channels,** usually one per project. Ask for something there,
  and Duet starts a Claude Code session in the project's folder with your
  request. When the work is done and saved, or needs an answer from you, the
  session leaves its summary where Duet reads it, and tells that channel. You
  answer there, and an OK you give there counts: say go once, and a session starts
  whatever can be undone. It still asks before a deletion, a push or a merge you
  haven't OK'd.
- **Start a project by talking to Duet.** Say "start a new project" and what you
  have in mind, in your Everything channel. A session makes its repo and works
  out what is missing, Duet interviews you with its questions and reads the
  written intent back to you, and you are offered a channel for it. Building starts
  right away, and a fresh session takes it over from the one that held the
  interview. For Duet to
  start sessions in the new folder itself, add that folder once on your Mac, as
  below.
- **What sessions know, Duet knows.** Duet can't read files on your Mac, so the
  notes about your projects (where each stands, what waits on you, your
  decisions, reminders) live in a private Claude Doc, one tab per project, that
  sessions and Duet both read. What it takes to build a project stays in its
  `agent/` files, and your profile, machine notes and preferences stay on the Mac.
- **Ask Duet where things stand,** in a channel or in your morning brief: it
  reads the Doc.
- **Nothing gets lost when a message does.** Sessions leave their closing summary
  in the Doc and in their own conversation, where Duet reads it. Each channel keeps
  its current address in the Doc, so a session's message finds it after a restart.
  Duet also checks on open sessions through the day, and sooner after it passes your
  words to one that is running, until that is done and you have heard.
- **You choose when Duet checks.** Setup asks; unless you say otherwise it is every
  3 hours from 7:47 AM to 10:47 PM, and 15, 45 and 90 minutes after your words. To
  change it later, ask any session.
- **Finished sessions leave your list.** When one is done, or a newer one has taken
  over from it, its channel offers to archive it, and on your yes a session on your
  Mac does it right then. Or tell a session once that finished ones can go without
  asking: each then leaves Duet once everything is saved, its channel says so in a line,
  and its questions wait for you in the notes. One that the app still holds is tried again a few hours later. Once a day, a session that has finished
  its task also archives what is left from earlier days. You can reopen any of them.
- **Your answers reach the session.** Whatever you answer in a channel, even just
  "merged", goes to the session that asked, so it stops saying that it needs you.
- **Long sessions stay fresh.** A session that has filled up says so, and your next
  request goes to a new one. While a session works, it looks for your messages
  between steps.

**For Duet to start sessions on your Mac,** open Claude Desktop's Settings, under
Claude Code (Code in some versions). Set "Use Remote Control from your phone and other
devices" to "Continue and start new sessions", and add the folder of each project to
the folders there, `~/Projects/davids-tools` first. Some versions don't show that
menu: add the folders, and when Duet still can't start a session, ask any session
about "Let Duet start sessions on the Mac".

**Your Mac has to be awake, with Claude Desktop open,** for sessions that run on
it. When it isn't, Duet says so once and asks whether it should hold a queue of
sessions for you to run once Claude Desktop is open. Cloud sessions don't need
the Mac.

Duet learns its part from two texts in `duet/handover.md`: instructions for each
project's channel, and notes for its Everything channel. The session that turns
the setting on hands them to Duet, which shows you a card to accept for each
channel. An update that changes the texts hands them over again.

**To set up the toolkit from Duet,** send it this, from any project it can start
a session in:

```
Start a Claude Code session in any of my projects with this request: clone <this-repo> to ~/Projects/davids-tools and set it up with me, following .claude/skills/setup-toolkit/SKILL.md in it. I work through Claude Duet. End the prompt with this channel's name and its current session id, and ask the session to send its questions there with SendMessage.
```

**With the setting off,** Duet can still start a session for you, in a project's
folder or in `~/Projects/davids-tools` to ask "what waits on me?". You read the
result in the session, or ask Duet to read it to you. To have Duet write good
opening prompts, paste the "New sessions" part of `duet/handover.md` into its
instructions, without its last two points and the one on a session that filled up.

## License

MIT, in `LICENSE`.
