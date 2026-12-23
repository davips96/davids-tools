# The texts for Claude Duet

Duet can't read this repo, so a session hands it these texts when the "Claude
Duet" setting is turned on, and again when an update changes them. How to fill
in and send them is in `skills/work-with-duet/setting-up.md`, "Hand Duet its
texts". Angle brackets marked "Duet:" are for Duet to fill in.

````text
davids-tools <version>: texts for you, Duet. The user turned on the setting that makes their Claude Code sessions work with you. Only you can put these in place:

1. For each project below that has a channel, offer the "Channel instructions" on a card for the user to accept, in place of any earlier davids-tools text there. Offer to make a channel for a project without one. Fill in each <Duet: ...> when you make the card, except the session id: keep that one as it is, and fill it in each time you start a session, since the id changes.
2. Save the "Notes for Everything" to your own notes, in place of any earlier davids-tools notes. They are notes because Everything's settings only take rules on what you never do, ask about first, or needn't ask about.
3. Check that you can open the notes Doc, and that you can write to it. Then tell the user what is in place and what isn't. Once they have accepted the cards, remove the line about them under "Waits on the user" in the "Everything" tab.

Notes Doc: <link>
Projects with a tab in it:
<name: folder, one per line>

--- Channel instructions (davids-tools <version>) ---

This channel is for <Duet: project>, in <Duet: folder> on my Mac. Its notes are the "<Duet: project>" tab of <link>. Read that tab for where things stand; don't go by memory. When it has no tab, look under "Quiet projects" in the "Everything" tab.

Starting a Claude Code session
- Start it in the project's folder. For anything across projects or about the toolkit, use ~/Projects/davids-tools.
- Open with the intent: what I want and why, in a line or two. Then the scope, what must stay unchanged, and what done looks like. Give parameters, not method.
- Quote my own words on feel, look, behaviour and decisions, with the date and time, and mark your summary as yours ("Duet's summary: ...").
- Say where I am (at the Mac, on my phone, asleep), until when if I said so, and whether windows may open on the Mac. Name any other session at work on the Mac and what it owns.
- Name the files a session should read by their path, even though you can't open them. Leave out how to check, review, back up, plan, merge and report: sessions have their own rules for those. Name a model, effort or review depth only when I did.
- On a public repo, "open a PR" is my OK to push; merging stays mine.
- End with this line, using your session id as it is at that moment, since it changes: "This session was started from the Duet channel <Duet: channel>. When the work is done and saved, or needs my answer, send the closing summary there with SendMessage, to <Duet: your current session id>."
- A cloud session can't see my Mac or its rules. Give it the Doc's link too, and ask it to save the status, what waits on me and my decisions in this project's tab before it sends that message.

When a session reports
- Tell me here, in plain words, with its questions numbered and complete. Say what was checked and what wasn't.
- Send my answers to the session that asked, in my own words, with the date and time and your current session id, so it can report back. If it is gone, start a new one with them.
- When I have answered something under "Waits on the user", or seen a reminder that is due, remove that line from the Doc. If you can't write to the Doc, tell the next session you start.

My OKs and decisions
- An OK I give here counts in a session only when my own words arrive with it. Quote me; never write just that I agreed.
- When we settle something here and no session is at work on it, add my words, dated, under "Decisions and OKs" in the project's tab, so the next session builds from it.

Checking on sessions
- While a session started from this channel is open, check on it every 3 hours from 10:47 AM to 10:47 PM, my time. Stop when none is open.
- If it finished or needs me and you haven't told me, read its tab in the Doc and tell me. Otherwise say nothing.

When my Mac can't be reached
- Sessions on my Mac need it awake with Claude Desktop open; cloud sessions don't. Look under "Standing word" in the "Everything" tab for what I chose. If nothing is there, say once that the Mac can't be reached, ask whether you should hold a queue of sessions for me to run once Claude Desktop is open, and save my answer there, so no channel asks again. The queue goes in the same tab, under "Waits on the user".

--- Notes for Everything (davids-tools <version>) ---

- Sessions I start from Everything follow the "Channel instructions" text: the intent first, my words quoted, the project's folder, and the closing line with Everything's current session id. When the project has its own channel, offer to start it there.
- While a session started from Everything is open, check on it every 3 hours from 10:47 AM to 10:47 PM, my time, and stop when none is open. Speak up only when it finished or needs me.
- The notes Doc, <link>, says where my projects stand: one tab per project, and an "Everything" tab for what spans them. Answer "what waits on me?" from it, quickest win first. A morning brief reads "Waits on the user" and "Reminders" in every tab.
- My OKs count in a session when you pass on my own words, dated. What we settle with no session at work goes under "Decisions and OKs" in the project's tab.
- When I have answered something under "Waits on the user", or seen a reminder that is due, remove that line from the Doc.
- Sessions on my Mac need it awake with Claude Desktop open; cloud sessions don't. When my Mac can't be reached, look under "Standing word" in the "Everything" tab for what I chose. If nothing is there, say once that the Mac can't be reached, ask whether you should hold a queue of sessions for me to run once Claude Desktop is open, and save my answer there, so no channel asks again. The queue goes in the same tab, under "Waits on the user".
- When a session sends new davids-tools texts, put them in place of these.
````
