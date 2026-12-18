---
title: "How to Turn a Meeting Into Finished Follow-Ups Automatically"
date: 2026-12-18
draft: false
description: "Pocket sold 600K notetaker pucks and is launching an agent that acts on your notes. Here's the 20-minute meeting-to-follow-ups pipeline that needs no hardware."
tags: ["automation", "AI tools", "productivity", "no-code"]
categories: ["tools"]
slug: "turn-meeting-into-follow-ups-automatically"
keywords: ["meeting notes automation", "turn notes into actions", "AI meeting follow-up", "automate meeting notes", "notetaker alternative"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/posts/turn-meeting-into-follow-ups-automatically.jpg"
  alt: "Zoe at a coffee-shop table with a phone voice-memo app open and a short list of meeting action items on paper, working carefully"
faqs:
  - q: "What is Pocket?"
    a: "Pocket is a Y Combinator-backed hardware startup that sells a credit-card-sized puck you attach to your phone. It listens to conversations and meetings, transcribes them, and surfaces important points. It says it has sold more than 600,000 devices and runs at a $200 million annual run rate."
  - q: "What is Pocket's new agent going to do?"
    a: "Pocket plans to unveil an agentic product at CES that suggests actions based on your notes: drafting emails, triaging Slack messages, copying reports between channels, and managing schedules. The idea is that the meeting context already lives in Pocket, so the agent can act on it without you re-explaining anything."
  - q: "Do I need a notetaker device to automate meeting follow-ups?"
    a: "No. Your phone already records audio, and a chat tool can transcribe and extract action items. The device adds convenience and a form factor, not a capability you can't reproduce with what you already have."
  - q: "How long does the meeting-to-follow-ups pipeline take to set up?"
    a: "About twenty minutes for the first run. Record the meeting, transcribe it, run a prompt that pulls out decisions, action items, and owners, then draft the follow-ups from that list. After the first pass it's a repeatable five-minute routine."
---

{{< audio src="/audio/turn-meeting-into-follow-ups-automatically.mp3" >}}

Pocket says it has sold more than 600,000 of its credit-card-sized pucks, almost five times what it reported in June, and it runs at a $200 million annual run rate. The device is simple: it sticks to the back of your phone, listens to your conversations and meetings, and transcribes them. The more interesting part is what's next. Pocket is unveiling an agentic product that suggests actions based on those notes — drafting email, triaging Slack, moving reports between channels, managing your calendar. The pitch is that your meeting context already lives in the tool, so the agent can act on it without you re-explaining the whole meeting to a chatbot afterward.

You don't need the puck to do that. You already record audio on your phone, and a chat tool will transcribe it and pull out what matters. The twenty-minute version of Pocket's promise is a pipeline you can build today, and it's the same idea as [every automation worth having](/posts/my-automation-pipeline/): capture the raw material once, then let the machine do the boring part.

## What Pocket is actually selling

Strip away the hardware and Pocket is selling two things: context capture and action. The device removes the friction of recording a meeting. The agent removes the friction of doing anything with the recording. CEO Akshay Narisetti's framing is sharp — most notetakers become a context layer that feeds ChatGPT and Claude, and he'd rather own the system of record so the actions happen inside his tool. That's a business argument. For you, it's a reminder that the value isn't the transcription. It's what happens after it.

## What I actually did

I ran the pipeline on a real call. I recorded it on my phone, dropped the audio into a chat tool, and asked for a transcript. Then I ran one prompt: list the decisions made, the action items, who owns each one, and the deadline if anyone named one. The output was a clean list of six items I'd otherwise have reconstructed from memory.

Then the part that makes it a pipeline instead of a transcript: I took that list back into the same chat and asked it to draft each follow-up message — the email to the client, the two Slack notes to my own team, the calendar event with the agreed date. I reviewed every draft, fixed two that had the wrong tone, and sent them. What used to be forty minutes of post-meeting cleanup took ten, and nothing got dropped.

## Do this yourself

Twenty minutes, a phone, a chat tool, no code.

1. **Record the meeting.** Your phone's voice-memo app is enough. Ask before you record anything with other people on it.
2. **Transcribe it.** Drop the audio into a chat tool and ask for a transcript, or use your phone's built-in transcription. Fix names it mangles.
3. **Extract the actions with one prompt.** Decisions made, action items, owner for each, deadline if named. One prompt, one clean list.
4. **Review the list before you act.** The model will invent an owner if none was stated. This is the step people skip, and it's the one that keeps you from sending a task to the wrong person.
5. **Draft the follow-ups from the list.** Emails, messages, calendar entries — all in one pass. Then edit, don't rewrite.
6. **Store the finished output somewhere you'll find it.** Not in the chat where it'll scroll away. The point of a system of record is that it's yours, which is why Pocket makes that argument and why you should [keep your tools transportable](/posts/delegate-to-ai-agent-without-losing-control/).

## What failed

The transcription ate the names. "Sarah" became "Sara" and two people got merged into one. If I'd trusted the extraction blindly, half my action items would have gone to the wrong person. Read the transcript before you trust the list.

The model invented deadlines. Nobody said "by Friday," but the agent helpfully added one, because a follow-up without a date looks unfinished. Every invented deadline is a commitment you didn't make. Cut them.

I nearly sent drafts unreviewed. The first pass of the client email was fine in content and off in tone — too terse for a relationship I care about. The whole reason to keep a human in the loop is exactly this. An [automation that runs itself](/posts/build-your-first-automation-in-15-minutes/) is great for internal notes and risky for anything a client reads.

And I let the first few recordings pile up as chat history, which is where context goes to die. The value shows up the day you can search every meeting for "did we commit to anything about pricing?" That only works if the output lands in a place you own.

## Who should skip this

If you're in meetings a few times a month, skip the pipeline. It pays off on volume, not on one call a week.

If you won't record — because of trust, consent, or company rules — skip it and take notes by hand. The pipeline requires audio.

And if you won't review the output, skip it entirely. An unreviewed action list is a fast way to send a confident, wrong follow-up to a client. If you already use [scheduled tasks](/posts/chatgpt-work-scheduled-tasks-automation/) cleanly, you've solved most of this; the meeting pipeline is just the input side.

## The bottom line

Pocket's 600,000 devices and its coming agent are a bet that the meeting is where work actually starts, and that whoever captures it can own what happens next. You can make the same bet for twenty minutes and the cost of a voice memo. Record, transcribe, extract, review, draft, store. The hardware is convenience; the pipeline is the capability, and you can build it before Pocket ships theirs. New to automating anything? [Start here](/start-here/), and keep the [tools you actually use](/posts/the-tools-i-actually-use-every-day/) small enough to actually run.