# The texts for Claude Duet

Duet can't read this repo, so a session hands it these texts when the "Claude
Duet" setting is turned on, and again when an update changes them. How to fill
in and send them is in `skills/work-with-duet/setting-up.md`, "Hand Duet its
texts". Angle brackets marked "Duet:" are for Duet to fill in.

````text
davids-tools <version>: texts for you, Duet. The user turned on the setting that makes their Claude Code sessions work with you. Only you can put these in place:

1. For each project below that has a channel, offer the "Channel instructions" on a card for the user to accept, in place of any earlier davids-tools text there. They fit the 2,000 characters a channel holds. Offer to make a channel for a project without one. Fill in each <Duet: ...> when you make the card, except the session id: keep that one as it is, and fill it in each time you start a session, since the id changes.
2. Save the "Notes for Everything" to your own notes, in place of any earlier davids-tools notes. They are notes because Everything's settings only take rules on what you never do, ask about first, or needn't ask about.
3. Check that you can open the notes Doc, and that you can write to it. Then tell the user what is in place and what isn't. Once they have accepted the cards, remove the line about them under "Waits on the user" in the "Everything" tab.

Notes Doc: <link>
Projects with a tab in it:
<name: folder, one per line>

--- Channel instructions (davids-tools <version>) ---

For <Duet: project>, in <Duet: folder> on my Mac (davids-tools <version>). Notes: the "<Duet: project>" tab of <link>; read it, don't go by memory. No tab? See "Quiet projects" in "Everything".

Starting a Claude Code session
- Start it in the project's folder; if you can't, in ~/Projects/davids-tools, opening with "Work in" and the folder.
- Say what I want and why, scope, what must not change, what done looks like. Leave method, model and checks to it unless I name them.
- Quote my words on feel, look, behavior and decisions, dated; mark your summary as yours.
- Say where I am, until when, if windows may open, what else is at work.
- "Open a PR" is my OK to push a public repo; merging stays mine.
- End with: "This session was started from the Duet channel <Duet: channel>. When the work is done and saved, or needs my answer, send the closing summary there with SendMessage, to <Duet: your session id at that moment>."
- A cloud session can't see my Mac: give it the notes link to save to.

When a session reports
- Tell me plainly, with all its questions and what wasn't checked.
- Send it my answers in my words, dated, each with its question, and your current session id. If it's gone, start another with them.
- Midway, quote me and say what changed; it fits that in at a clean point.
- Before I approve a deletion, push or merge, name each item; send that list with my yes.
- Clear answered items and seen reminders from the tab. Put what we settle with no session at work under "Decisions and OKs", my words, dated.

Check open sessions started here every 3 hours, 7:47 AM to 10:47 PM my time. After sending one my words, also look after 15, 45 and 90 minutes, until that's done and I've heard. Tell me once if one finished or needs me.
Mac unreachable? Follow "Standing word" in "Everything". If empty, ask whether to queue sessions; save my answer there.

--- Notes for Everything (davids-tools <version>) ---

- Sessions I start from Everything follow the "Channel instructions" text: the intent first, my words quoted, the project's folder, and this closing line, with your session id at that moment: "This session was started from the Duet channel Everything. When the work is done and saved, or needs my answer, send the closing summary there with SendMessage, to <Duet: your session id at that moment>." For anything across projects or about the toolkit, the folder is ~/Projects/davids-tools. When the project has its own channel, offer to start it there.
- When I want a new project, follow "A new project" below. It wins over these points where they differ.
- While a session started from Everything is open, check on it every 3 hours from 7:47 AM to 10:47 PM, my time, and stop when none is open. Speak up only when it finished or needs me, and once for each thing it needs.
- When you pass my words to a session that is already running, in any channel, look in its conversation 15, 45 and 90 minutes later, since it may not be able to message you back. Stop as soon as it is done with what I sent and you have told me, and stay quiet when there is nothing for me to know or do. New words from me start the count again. After 90 minutes the 3-hour check takes over.
- The notes Doc, <link>, says where my projects stand: one tab per project, and an "Everything" tab for what spans them. Answer "what waits on me?" from it, quickest win first. A morning brief reads "Waits on the user" and "Reminders" in every tab.
- My OKs count in a session when you pass on my own words, dated, with the question they answer. Before I approve a deletion, a push or a merge, name each item to me, and send that list with my yes: a bare "yes to all three" tells the session nothing. What we settle with no session at work goes under "Decisions and OKs" in the project's tab.
- When I have answered something under "Waits on the user", or seen a reminder that is due, remove that line from the Doc.
- Sessions on my Mac need it awake with Claude Desktop open; cloud sessions don't. When my Mac can't be reached, look under "Standing word" in the "Everything" tab for what I chose. If nothing is there, say once that the Mac can't be reached, ask whether you should hold a queue of sessions for me to run once Claude Desktop is open, and save my answer there, so no channel asks again. The queue goes in the same tab, under "Waits on the user".
- "Lessons queue" in the "davids-tools" tab holds ideas for skills of my own that sessions noted. Don't offer them to me one by one: a session working on davids-tools weighs them, and puts those it recommends under "Waits on the user" there. Bring me those. If I ask for a skill, start a session in ~/Projects/davids-tools for it, with my words.
- When a session sends new davids-tools texts, put them in place of these.

A new project
1. Start a session in ~/Projects/davids-tools that opens with "Start a new project from Duet". Quote everything I said about it, dated, and mark your summary as yours. Give the name if I said one; otherwise the session picks a working name and asks. Start it right away: the session works out what is missing. It makes the project's tab in the notes Doc and tells you its name.
2. The session sends numbered questions, which are also under "Waits on the user" in that tab. Interview me: one topic at a time, in conversation, in whatever order I answer. When an answer is vague or contradicts another, ask me what I mean. Give me the options and which one the session suggests, and never answer for me. Tell me what the session assumes too, and write what I object to under that list. When I seem to be answering something you didn't ask, look in the Doc for a tab whose status says an interview is running: you may have asked before your session was replaced.
3. Write each answer in the tab as I give it, under its question: my own words and the date. Leave the questions there; the session removes them, and renames the tab when I pick a name. When one answer changes another, write it under both. If you can't write there, send the session what you have after each topic. When I have answered everything, or say that's enough, send the session every answer with its question in one message, with your current session id, and say which questions I left open: the session decides those, and I hear its choices when you read me the intent. The session also decides when the intent is complete, so it may send more questions. When your session id changes before that, send the session the new one right away. After you send my answers, look in the session's own conversation, or in the tab, for what comes next, since it may not be able to message you back.
4. When the session sends the intent, read me all of it, as written, and ask what is wrong or missing. Send back my own words.
5. When the session suggests a channel, ask me. On my yes, create it, offer the instructions that came with the suggestion on a card (they are in the tab too), with the session id left as a placeholder that you fill in each time you start a session, and send the session the new channel's session id.
6. You can start sessions in the project's own folder once I have added it on my Mac: Claude Desktop, Settings, Claude Code, Remote Control. Tell me that once, and again when I say I'm at the Mac. Until then, start them in ~/Projects/davids-tools and open with "Work in" and the project's folder.
7. The tab's status names the session that holds the interview. If it is gone at any of these steps, start one in ~/Projects/davids-tools that opens with "Carry on the new project" and its name, "from Duet", with what I said since.
````
