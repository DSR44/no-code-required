---
title: "How to Tell When a Task Needs an App Instead of a Chat"
date: 2026-12-12
draft: false
description: "Wabi's pivot says chat-only agents get worse the more you use them. Here's the 20-minute rule for deciding what needs an interface, not a chat."
tags: ["AI agents", "workflow design", "no-code", "productivity"]
categories: ["tools"]
slug: "task-needs-an-app-instead-of-a-chat"
keywords: ["chat vs app", "AI agent interface", "Wabi 2.0", "when to build an app", "AI workflow design"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/posts/task-needs-an-app-instead-of-a-chat.jpg"
  alt: "Zoe at a coffee-shop table sorting sticky notes into a chat bubble pile and a small app-window pile, deciding expression"
faqs:
  - q: "What is Wabi 2.0?"
    a: "Wabi, the prompt-to-app startup founded by Replika's Eugenia Kuyda, is pivoting to an AI messenger. In Wabi 2.0, a personal agent does tasks for you and builds the interface you need in the moment, like a calorie tracker in a health thread or a kids' calendar in a family thread. It is invite-only at launch."
  - q: "Why do chat-only agents get worse over time?"
    a: "Because your history and open tasks pile into one endless scroll, so the thing you need is always buried. Kuyda's argument is that people don't only want to type; they want to tap, scroll, and look. The strongest agent combines conversation with a real interface on demand."
  - q: "How do I decide what belongs in a chat versus an app?"
    a: "Two tests. First, is the task a one-off or repeated? One-offs belong in chat. Second, for repeated tasks, do you have to scroll back through history to use it? If yes, it needs an interface, like a form, table, or small dashboard you can open directly."
  - q: "Do I need to code to build the app side?"
    a: "No. A spreadsheet, a Notion database, or a simple form is enough of an interface for most recurring tasks. The point is not a polished app; it is giving a repeated task a stable home instead of burying it in a chat thread."
---

{{< audio src="/audio/task-needs-an-app-instead-of-a-chat.mp3" >}}

Wabi started as the place you typed a prompt and got an app. This week it pivoted into an AI messenger. In Wabi 2.0, the agent does tasks for you and, in founder Eugenia Kuyda's words, "builds the interface you need in the moment" — a calorie tracker while you talk about health, a kids' calendar while you plan a family week. It's invite-only. But the interesting part isn't the product. It's the argument behind the pivot: the more you use a chat-only agent, the worse it gets, because your history and open tasks pile into one endless scroll. People don't just want to type, she says. They want to tap, scroll, and look.

That's a design thesis, and it doubles as a filter you can run on your own work in twenty minutes. If you've already made peace with [where your tools should live](/posts/pick-ai-agent-platform-without-lock-in/) and [what consumer AI will actually adopt](/posts/nouscoder-14b-open-source-coding-for-solo-builders/), this is the layer underneath: which tasks deserve a chat, and which are quietly begging for an interface.

## What Wabi's pivot is actually saying

Strip it down and there are three claims. Chat degrades with use, because everything lives in one thread. An interface beats typing for repeated work — you tap, you scroll, you see state. And the best setup combines both, rather than picking a side. Wabi's answer is an agent that mints a small UI on demand. You don't need Wabi to use the idea. You just need to notice which of your tasks are drowning in a chat.

## What I actually did

I opened my last two weeks of agent chats and listed every recurring task: meal planning, a workout log, tracking a handful of content ideas, and a weekly expense check. Then I tagged each one as one-off or repeated, and ran a second question on the repeats: to use it, do I have to scroll back to find it?

Four tasks, two piles. Meal planning and content ideas were one-offs-plus: I did them often, but each instance was genuinely different, so chat was right. The workout log and the expense check failed the second test. Every time I wanted to add a set or log a receipt, I was scrolling up to find the format I'd agreed on last week. That's the tell. Both belonged in an interface, not a conversation. I moved them into a simple table and a form, and the chat went back to being a chat.

## Do this yourself

Twenty minutes, a notes app, no code.

1. **List every recurring task you do with an agent.** Two weeks of history is enough. Write the task, not the prompt.
2. **Tag it one-off or repeated.** A one-off is different every time. A repeated task has the same shape: log a set, add a row, check a number.
3. **Run the scroll test on the repeats.** To use this task, do you scroll back through the thread to find the format, the sheet, or the last entry? If yes, it needs an interface.
4. **Give the interface a home.** A spreadsheet, a Notion database, or a simple form is enough. You are not building an app; you are giving a repeated task a stable front door.
5. **Keep the chat for one-offs.** Drafting, research, "help me think about this" — conversation is the right tool when the task never repeats. If you schedule recurring jobs, [scheduled tasks](/posts/chatgpt-work-scheduled-tasks-automation/) beat a chat you have to re-open.
6. **Re-run the audit in a month.** Tasks drift. Something you did once becomes weekly, and it should graduate from chat to interface when it does.

## What failed

I over-built twice. My first move was to spin up a mini-app for meal planning, because making an app is fun. But meal planning was a repeated task with a different answer every time, so a rigid interface made it worse than chat. The scroll test would have stopped me; I skipped it because building was more appealing than thinking.

The endless scroll is real, and I was living it. When I moved the workout log out of the chat, I found the last four entries had drifted into three different formats and one of them was missing entirely. A chat doesn't hold state well; it holds a story. If you need state, you need a surface.

Tracking interfaces have a maintenance tax. A form you don't fill in is worse than a chat you don't scroll. I killed one tracker after a week because I never actually used it. The right number of interfaces is small and honestly used.

And the invite gate is a reminder, not a barrier. Wabi 2.0 is invite-only, and you may never get a code. The workflow doesn't depend on it. Kuyda's argument is portable to whatever agent you already run. That's the same discipline as [building the smallest real thing](/posts/ai-agents-explained-what-tool-calling-actually-means/) instead of waiting for the perfect tool.

## Who should skip this

If your agent work is genuinely all one-offs — drafts, questions, research — skip it. You have no repeated task to move, and forcing an interface onto a one-off is the mistake I made twice.

If you already keep your recurring work in a spreadsheet or a database, skip it too. You solved this before chat existed. The pivot is a new name for an old instinct.

And if you won't maintain the interface, skip it and keep the chat honest. A half-filled tracker is just a slower version of the scroll you were trying to escape.

## The bottom line

Wabi's pivot is worth reading as a design lesson, not just a product launch: chat is where tasks go to die quietly. The fix is a twenty-minute audit and two questions. Is this task repeated, and do I have to scroll to use it? If both are yes, give it an interface; if not, keep talking. The best agents will combine chat and apps, but you can run the combination today with tools you already have. New to all this? [Start here](/start-here/), and keep the [stack you actually use](/posts/the-tools-i-actually-use-every-day/) small enough to audit.