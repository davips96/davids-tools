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
status in place of the old one, and go on from the step it had reached.

## 1. Make its two homes

- **The repo:** a folder under `~/Projects/` with the name the user gave, or a
  short working name, and `git init`. When the folder already holds something,
  ask whether they mean that project. Work there with absolute paths and leave
  this session where it is, since moving it can bring up an approval.
- **The tab,** named as the folder, with the headings in `setting-up.md`, "The
  Doc's tabs". Its status says that the intent is being written and which session
  holds the interview, by its title (`get_session` with "self"), so a new Duet
  session knows where to send the answers. The user's opening words go under
  "Decisions and OKs", quoted and dated.
- **The name's line in `context/private-words.txt`,** committed now, since the
  toolkit is public.
- When the user picks another name later, change all three before you offer the
  channel.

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
- **Always ask** whether the repo will be public or private, the name when it is
  yours, and whether the project should differ from the user's usual reviews and
  parallel work.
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
     offers on a card: fill in the version, project, folder and link, and leave
     the channel's name and the session id in angle brackets for Duet.
   - **A step at the Mac, whenever they are next at it:** add the project's folder
     in Claude Desktop, under Settings, Claude Code, Remote Control, so Duet can
     start sessions in it. Until then Duet starts them in
     `~/Projects/davids-tools`, and they work in the project's folder from there.
3. Send "Needs your answer: a channel for <project>?" with what now exists, where
   the plan starts, both things above, the channel text, and a request for the new
   channel's session id.
4. Carry on into the plan's first task without waiting for the answer, unless the
   user asked to stop at the intent. "At the start" in `SKILL.md` says how to work
   in a folder this session wasn't opened in. Once the project has a channel,
   report there, to its newest session id, and until then to the one that started
   you.
