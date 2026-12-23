# Starting a project through Duet

For the session Duet starts in `~/Projects/davids-tools` when the user asks for
a new project. Load `start-project` and follow it, with this file for what
changes when the user is in a Duet channel, often on their phone: Duet
interviews them and sends you their words. "The tab" is the project's tab in
the notes Doc.

An interview can last days, and Duet can replace the session behind the channel
at any time. So everything the user has to answer is in the tab before it is
sent, where any Duet session finds it.

## 1. Make its two homes

- **The repo:** a folder under `~/Projects/` with the name the user gave, or a
  short working name, and `git init`. When the folder already holds something,
  ask whether they mean that project. Work there with absolute paths and leave
  this session where it is, since moving it can bring up an approval.
- **The tab,** named as the folder, with the headings in `setting-up.md`, "The
  Doc's tabs". Its status says that the intent is being written, and the user's
  opening words go under "Decisions and OKs", quoted and dated.
- When the user picks another name later, rename the folder and the tab before
  you offer the channel.

## 2. Ask

1. Write the proposal and the draft intent, as `start-project` says, and commit
   them.
2. Put the questions in the tab, numbered, under "Waits on the user".
3. Send the same questions to the channel: "Needs your answer: <how many>
   questions about <project>". Then end the turn; the answers arrive as a
   message.

- **Ask everything that can be asked now in one message,** grouped by topic,
  since each round waits until the user looks at their phone. Hold back only
  what depends on another answer. Include the name when it is yours, and how
  usage preferences should differ.
- **Say what each question decides,** so Duet can follow up on a vague answer
  without coming back to you.
- **Show a design** as a private artifact page, with its link in the message and
  in the tab.

## 3. Take the answers in

- **Read the tab as well as the message,** since Duet saves answers there as the
  user gives them. Only the user's quoted words are answers: ask again when all
  you have is Duet's summary.
- Work them into the draft intent and commit. In the tab, add any quoted answer
  it lacks, and take the answered questions out of "Waits on the user".
- Send another round only for what the plan test in `start-project` still
  needs.
- **When the opening prompt brings answers to an interview another session
  began,** the tab, the draft intent and the proposal hold where it stands.
  Carry on from there instead of starting over.

## 4. Read the intent back

1. Put the whole intent, in prose, in the tab under a heading "Intent to read
   back", with a line under "Waits on the user": "Hear the intent of <project>
   and say what is wrong or missing."
2. Send it whole to the channel, with the same request as its first line, and
   ask Duet to read all of it to the user, not a summary.
3. It is settled when the user's own words say so. When they correct one thing
   and accept the rest, fix it and tell them what it says now; the rest is
   settled.
4. Then remove the draft mark and commit. Move the quoted answers from the
   tab to the proposal; when the repo will be public, keep them in the tab. In
   the tab, delete the read-back and leave one dated line saying the intent is
   settled and where it is, and the user's words on decisions that later work
   must respect.

## 5. Offer the channel

Do "After the read-back" in `start-project`, up to and including the plan, and
save the status to the tab. Then send "Needs your answer: a channel for
<project>?", holding:

1. What now exists: the repo, the settled intent, the tab, and where the plan
   starts.
2. The suggestion to make a channel named as the project, which is the user's to
   decide.
3. The "Channel instructions" text from `duet/handover.md`, for Duet to offer on
   a card. Fill in the version, project, folder and link; leave the channel's
   name and the session id to Duet.
4. The step at the Mac: Duet can start sessions in the project's own folder once
   the user adds it in Claude Desktop, under Settings, Claude Code, Remote
   Control. It can wait: until then Duet starts them in
   `~/Projects/davids-tools`, and they work in the project's folder from there.
5. A request for the new channel's session id, so you report there from then on.

The channel and the step at the Mac go under "Waits on the user" in the tab too,
until each is done or turned down.

Then carry on into the plan's first task without waiting for the answer, unless
the user asked to stop at the intent. Report to the project's channel when you
have its id, and to the one that started you otherwise.
