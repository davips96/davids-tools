# davids-tools

A way of working with Claude Code: you talk a project through with Claude,
then Claude plans it, builds it, checks it and reviews it while you are
away, and you steer from what you see. This repo is what every session
carries into every project to make that work: one global instructions
file, a few skills, and a shape for each project's planning files.

It grew out of real projects, and the lessons those projects taught are
written into the files. It assumes a **Mac** running Claude Code's
**desktop app**: the main agent starts and messages other sessions through
their session tools, and the machine notes are about macOS. **Claude
Duet**, connected to the Mac, can be your front door from your phone: it
starts a Claude Code session for anything that needs the files (see
"Using Claude Duet").

**If you are an agent reading this for a newcomer:** read this file, then
run the setup skill in `.claude/skills/setup-toolkit/SKILL.md` with them.
Don't make the symlinks or write their profile before that conversation.

## How the work runs

- **The main agent is whichever conversation you open.** There is no
  one long thread to keep alive: you open a new conversation, ask a
  question or ask for work, and it answers from its tools (which sessions
  are running, a project's git history and plan) and from the notes in
  `projects/`. What the tools can't tell the next conversation (your
  answers and decisions, what waits on you, what was checked and how it
  came out) it writes into `projects/`. Each conversation starts fresh,
  so none of them grows long and expensive.
- **It starts a work session** in a project's folder for each piece of
  work, with a brief that quotes you. A work session leaves its report in
  its last message and at the top of the project's plan, so any later
  conversation can check it, record the result and tell you what needs
  you.
- **Work sessions** do the work inside projects: they dig into docs, plan,
  or build. A building session runs a build, check and review loop with a
  reviewer subagent, and keeps going across tasks until something needs
  you. One session writes in a project at a time.
- **You talk to a project's session directly** to start a project (the
  `start-project` skill) and for design conversations that change what
  gets built. When you opened that conversation yourself, it is a main
  agent too, so it keeps the notes in `projects/` up to date itself.

The `main-agent` skill has the details, and every main-agent
conversation loads it: what goes in the notes, where you are (at the Mac
or on your phone), which turns can start sessions, and how Claude Duet
fits in. Work sessions don't load it, so they don't pay for it.

## The files

### The shared side (tracked, the same for everyone)

```
global/CLAUDE.md          the global file: how to work with the user, what needs their
                          approval, sessions and memory, the agent/ files, how projects
                          run, the writing standard. ~/.claude/CLAUDE.md links here.
global/MACOS.md           macOS quirks that hold on any Mac (signing prompts, debugger
                          prompts, BSD sed, zsh, locked screens)
global/USER.example.md    the template for your profile
global/MACHINE.example.md the template for your machine notes
skills/                   ~/.claude/skills links here, so each is /<name> everywhere
.claude/skills/setup-toolkit/   the setup skill, available in this repo only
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
projects/           the main agent's notes, their own local git repo: one file per
                    project, now.md for what is live across projects, and
                    standing.md for your standing OKs, which change only when
                    you say so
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
- specs and design files when the plan needs them.

Plus the project's own `CLAUDE.md` (how to build, run and check it) and its
review skill in `.claude/skills/review/`. `start-project` writes all of
these from a conversation with you; this repo's own `agent/` shows the
shape.

## Skills

| Skill | Source | What it does |
|---|---|---|
| `setup-toolkit` | this repo | Explains the toolkit, interviews you for your profile and machine notes, and makes the symlinks. Run it from this repo's folder. |
| `main-agent` | this repo | How the main agent answers, what it records in `projects/`, and how it starts, checks and archives work sessions; every conversation you open loads it |
| `start-project` | this repo | The conversation that starts, extends or onboards a project; ends with the intent read back, the project's `CLAUDE.md`, its review skill and its plan |
| `tech-debt-pass` | this repo | A review of one area of existing code, run only when you ask: real issues go into the plan, small ones are built right away |

## Install

The paths in the files assume the clone lives at `~/Projects/davids-tools`.
Clone it there, open Claude Code in that folder, and run `/setup-toolkit`.
With Claude Duet, see "Using Claude Duet" below first.
It walks you through everything below, starting with what you already have
in `~/.claude`.

By hand, the install is below. First, if `~/.claude/CLAUDE.md` or
`~/.claude/skills` already exists as a real file or folder, move it aside
(for example to `~/.claude/CLAUDE.md.before-toolkit`) and fold what you
want to keep into your profile and into `skills/`: the links replace them,
and `ln -s` onto an existing folder puts the link inside it instead.
`skills/` is tracked, so add a skill you keep private to `.gitignore`.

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
mkdir -p ~/Projects/davids-tools/projects && git -C ~/Projects/davids-tools/projects init
```

Then fill in the two private files.

Sessions read the global file when they start, so a session that was
already open keeps the old one; open a new session to see the change.

## Using the main agent

Open a new conversation whenever you have a question or something to get
done: in the desktop app's Code tab, in any folder or none, or through
Claude Duet (below). There is nothing to pin. The first time, ask it to
set up `~/Projects/davids-tools/projects/` with a `now.md` and a
`standing.md` in the shape the `main-agent` skill describes, and to commit
them. After that, just ask: "where is the X project?", "spin up the Y
project", "what waits on me?".

## Using Claude Duet

Claude Duet, connected to your Mac, is a front door you can reach from
your phone. It needs no setup from this repo, and it doesn't act as the
main agent itself: its main chat can't read or write files inside git
checkouts on the Mac (so not this repo, `projects/` or your profile),
can't run git or commands, and doesn't load the global file. With account
memory off, it also starts each conversation knowing nothing from the
last.

What it can do is work the sessions: see your Claude Code sessions and
read their transcripts, offer to start a session in a folder you choose
(you press Start), message or stop sessions, archive them once you say
so, run cloud helpers that read GitHub, and keep tasks, reminders and
routines. So:

- **Ask Duet directly** what a session is doing or how its last turn
  ended; it reads that from the transcript.
- **For anything that needs files or git** ("what waits on me?", "spin up
  the X project", recording an answer), ask Duet to start a Claude Code
  session in `~/Projects/davids-tools` with your request, for example:

  ```
  Start a Claude Code session in ~/Projects/davids-tools as my main agent, with this request: what waits on me?
  ```

  That session is the main agent: it loads the global file and the
  `main-agent` skill, works from `projects/`, and ends with a closing
  message that Duet can read back to you.
- **To set up the toolkit from Duet,** ask it to start a Claude Code
  session in the clone that runs `/setup-toolkit`, and answer the
  interview there.

## License

MIT, in `LICENSE`.
