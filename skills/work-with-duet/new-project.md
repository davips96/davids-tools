# Starting a project through Duet

For the session Duet starts in `~/Projects/davids-tools` when the user asks for
a new project, or to carry on a new one. Load `start-project` and follow it; this
file wins where they differ, because the user is in a Duet channel, often on
their phone. Duet interviews them and sends you their words; you direct the
interview and are responsible for the intent, until it passes the plan test in
`start-project` and the project can be started. "The tab" is the project's tab in
the notes Doc.

An interview can last days, and Duet can replace the session behind the channel
at any time. So whatever the user has to answer is in the tab before it is sent,
where any Duet session finds it. When the message you answer says not to reply to
its sender, the tab and the end of your turn stand in for each "send" below.

**When the opening prompt says to carry on a project,** the tab, the draft intent
and the proposal hold where it stands. Put your session's title in the tab's
status in place of the old one, and in the build session's prompt when there is one
(step 6), and go on from the step it had reached.

## 1. Make its two homes

- **The repo:** a folder under `~/Projects/` with the name the user gave, or a
  short working name, and `git init`. When the folder already holds something,
  ask whether they mean that project. Work there with absolute paths and leave
  this session where it is, since moving it can bring up an approval. When a tool
  refuses the project's files because they are outside this session's folder, as
  publishing a page can, ask for the folder with `request_directory` and try again.
- **The tab,** named as the folder, with the headings in `setting-up.md`, "The
  Doc's tabs". Its status says that the intent is being written and which session
  holds the interview, by its title (`get_session` with "self"), so a new Duet
  session knows where to send the answers. The user's opening words go under
  "Decisions and OKs", quoted and dated.
- **The name's line in `context/private-words.txt`,** committed now, since the
  toolkit is public.
- When the user picks another name later, change all three, and the GitHub repo when
  there is one, before you offer the channel.

## 2. Ask

1. Write the proposal and the draft intent, as `start-project` says, and commit
   them. Tell the user's story in your words there: their quotes stay in the tab
   until you know whether the repo will be public, since git keeps what is
   committed.
2. Put the questions in the tab, numbered when there are several, under "Waits on the user". While the
   interview runs, the tab may be longer than a minute's read.
3. Send them to the channel, "Needs your answer: <how many> questions about
   <project>", with the tab's name, and a line on what exists so far. Then end
   the turn; the answers arrive as a message.

- **Ask everything that can be asked now in one message,** grouped by topic,
  since each round waits until the user looks at their phone. Hold back only what
  depends on another answer. Put first what the rest depends on, and ask only
  what changes what you would build; what you can decide yourself goes in a short
  list, "Assumed unless you object", in the message and the tab.
- **Always ask** where the project is kept ("Settle the backup early" in
  `start-project`: act on it as soon as the answer is in, during the interview), the
  name when it is yours, and whether the project should differ from the user's usual
  reviews and parallel work.
- **Say what each question decides,** so Duet can follow up on a vague answer
  without coming back to you, and say which option you suggest and why.
- **Show a design** as a private artifact page, with its link in the message and
  in the tab, once the user has said how it should feel or that they don't know.

## 3. Take the answers in

- **Read the tab as well as the message:** Duet writes each answer under its
  question there, and objections under your assumptions. The user's quoted words
  are the answers. When all you have is Duet's summary, ask Duet for the words.
- Work them into the draft intent and commit. Take the questions out of "Waits on
  the user", and keep each quoted answer with its question in a few words: in the
  proposal once you know the repo is private, and until then, or when it will be
  public, under "Decisions and OKs" in the tab.
- **More answers can follow while the user is on a call.** Take in everything that
  has arrived before you send the next round or the read-back, and answer several
  messages with one.
- Add each new round's questions to the proposal, and send one only for what the
  plan test in `start-project` still needs.
- **When the user said "that's enough" with questions open,** decide those
  yourself, and any small gap the answers leave. Mark each in the intent as your
  choice, so the read-back brings it up.

## 4. Read the intent back

1. Put the whole intent, in prose, in the tab under a heading "Intent to read
   back", with a line under "Waits on the user": "Hear the intent of <project>
   and say what is wrong or missing."
2. Send it whole to the channel, "Needs your answer: is this the intent of
   <project>?", and ask Duet to read all of it to the user, not a summary.
3. It is settled when the user's own words say so. When they correct something and
   accept the rest, fix the file; it is settled, and the next message says what
   the changed parts say now. When they don't say whether the rest is right, or
   what they want isn't clear, fix what you can in the file and the tab and ask.
4. Then remove the draft mark and commit. In the tab, delete the read-back and
   leave one dated line under "Decisions and OKs" saying the intent is settled and
   where it is, with the user's words on decisions that later work must respect.

## 5. Offer the channel

1. Do "After the read-back" in `start-project`, all but its last point, and save
   the status to the tab.
2. Under "Waits on the user" in the tab, put the two things below, so they survive
   a lost message and a "not now". The filled-in channel text goes at the end of
   the tab under its own heading, "Channel instructions". Each leaves when it is
   done or turned down.
   - **A channel named as the project,** if the user wants one. Its instructions
     are the "Channel instructions" text from `duet/handover.md`, which Duet
     offers on a card: fill it in as `setting-up.md`, "Hand Duet its texts", says,
     with the channel named as the project.
   - **A step at the Mac, whenever they are next at it:** "Let Duet start sessions
     on the Mac" in `setting-up.md`, for the project's folder, with its steps
     written out. Until then Duet starts them in
     `~/Projects/davids-tools`, and they work in the project's folder from there.
3. Send "Needs your answer: a channel for <project>?" with what now exists, where
   the plan starts, both things above, the channel text, the build session's opening
   prompt (step 6), and a request that the new channel write its address line at the
   top of the tab.
4. Carry on into the plan's first task without waiting for the answer, unless the
   user asked to stop at the intent. "At the start" in `SKILL.md` says how to work
   in a folder this session wasn't opened in. Once the project has a channel,
   report there, and until then to the one that started you, each at its address
   line.

## 6. Hand the build to a fresh session

An interview fills most of a session's context, so a fresh one builds better from
the files. Duet offers its card as soon as it gets your message, the user presses
Start on it, and you build until it is there, so work never waits. When the user
asked to stop at the intent, skip this.

**The session that held the interview:**

1. Put this prompt in the tab, under a heading "Build session", filled in: "Work in
   <folder>. Take over the build of the new project <name>, from Duet. The session
   <your title> (<your id>) is building there. Load `work-with-duet` and follow
   "Hand the build to a fresh session" in its `new-project.md`."
2. Commit each finished step and keep the top of `agent/PLAN.md` true, so another
   session can take over at any commit.
3. Before each new task, and when the build session writes to you, read the tab's
   status. When it already names the build session, that one took over while you were
   stuck: change nothing in the project and go to step 5.
4. Otherwise, when the build session writes, stop your subagents and background runs,
   and commit what works. Put unfinished work in a commit on a branch of its own and
   switch back. Release the machine lock, and do your finishing steps now, without
   the tidy. Then answer with the last commit, that branch, and what the user said
   that isn't in the files yet. From then on change nothing in the project.
5. End with the tidy, when it isn't done yet (`archiving.md`), and your closing
   summary: the interview is done, and which session builds. Leave that session's title in the status.
6. When no build session comes, go on with the plan as any session does.

**The build session:**

1. Read, and change nothing yet. When the tab's status names another build session,
   stop and say so. Tell the session that held the interview that you have started,
   with `SendMessage` and `notify_when_idle`, and end your turn: its answer or the
   notice wakes you.
2. Take over when it has answered, when the message is refused, or when the notice
   says it is idle or gone. On a notice that only says it expired, look at its state
   with `get_session`: when it is `working`, ask for another notice and wait; in any
   other state, such as `needs_input` behind a question card or an approval, take
   over.
3. Before you change anything else, put your title in the tab's status in place of
   the other one and remove the "Build session" section.
4. Go by its answer, or else by `git status`, the log and the plan. Uncommitted work
   it left goes on a branch of its own first. Then carry on with the plan, and report
   to the project's channel once it has one.
