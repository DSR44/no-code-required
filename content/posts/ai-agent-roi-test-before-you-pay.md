---
title: "How I Tested Whether OpenAI&#39;s $100 AI Agent Is Worth It | NCR"
date: 2026-12-04
draft: false
description: "OpenAI's Dots puts an AI agent behind a $100/month paywall. Before you pay, run the 20-minute time audit that tells you if it's worth it."
tags: ["OpenAI", "AI agents", "subscriptions", "productivity"]
categories: ["tools"]
slug: "ai-agent-roi-test-before-you-pay"
keywords: ["AI agent subscription", "is an AI agent worth it", "OpenAI Dots price", "AI agent ROI", "AI agent time audit"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/posts/ai-agent-roi-test-before-you-pay.jpg"
  alt: "Zoe at a coffee-shop table with a notebook listing weekly tasks and a calculator beside a laptop showing an AI agent chat, warm editorial light"
faqs:
  - q: "Is OpenAI's Dots worth $100 a month?"
    a: "Only if the time it hands back is worth more than the subscription. Run a quick audit of your recurring tasks: count the agent-able ones, estimate the minutes per week, multiply by your effective hourly rate. If that monthly number clears $100 with room to spare, the entry tier can pay for itself. If it doesn't, the answer is no."
  - q: "What is the difference between the $100 and $500 ChatGPT tiers?"
    a: "The $500 Pro tier buys higher usage limits and Ultrafast mode, a speed feature. It does not unlock a fundamentally different agent. If you are not already hitting the $100 tier's limits, the $500 tier is headroom you are not using."
  - q: "Do I need a paid agent if Meta's Muse is free?"
    a: "Not necessarily. If a free agent already handles your agent-able tasks, a paid tier buys polish and convenience rather than new capability. That can be worth $100, but it is a different purchase than 'I need an agent to do my work.'"
  - q: "How long does the audit take?"
    a: "About twenty minutes. Open last week's calendar and sent mail, list the tasks you did more than twice, tag each as agent-able or human-only, estimate weekly minutes for the agent-able pile, then compare the monthly value to the subscription price."
---

{{< audio src="/audio/ai-agent-roi-test-before-you-pay.mp3" >}}

OpenAI spent its DevDay keynote making the case for an always-on agent, then put that agent behind a paywall most of its users can't reach. Dots, the company's answer to Meta's Muse, launched for ChatGPT Pro, Business Premium, and Enterprise subscribers only. The Pro floor is $100 a month. A new $500-a-month tier sits above it, with an "Ultrafast" mode and the highest usage limits OpenAI sells. ChatGPT crossed 1.2 billion weekly users around the same event, almost none of whom are on the plan that unlocks the thing the keynote spent an hour pitching.

The keynote answers "what can it do." It can't answer "should you pay for it." That depends on one number OpenAI doesn't know and no launch post prints: what an hour of your time is actually worth. I've written about [picking an agent platform without getting locked in](/posts/pick-ai-agent-platform-without-lock-in/) and [the tools worth watching into 2027](/posts/whats-next-tools-2026/). Neither answers the buying question. So I ran the audit on my own week, and this post is the twenty-minute version you can run before you enter a card number.

## The keynote sold the agent, not the math

Dots is impressive on paper. GPT-6 Astra underneath, its own cloud computer, a browser, access to more than 4,000 apps, Slack and Teams hooks, a text-like interface with voice calls. Casey Newton, who [tested it for The Verge](https://www.theverge.com/ai-artificial-intelligence/1002033/openai-dots-launch-muse-competitor), called it the most impressive agent he's tried. That's a real signal, and it still isn't a buying decision.

What's missing from every launch post is the denominator. [What an agent actually is under the hood](/posts/ai-agents-explained-what-tool-calling-actually-means/) matters less than how many hours it hands back. $100 a month is cheap if it returns ten hours and expensive if it returns two. $500 a month is a rounding error for someone billing $300 an hour and a bad joke for someone whose busywork is ten minutes a day. The price is fixed. The value isn't.

Meta's [Muse](https://www.theverge.com/ai-artificial-intelligence/1003399/meta-openai-ai-agents-muse-dots-battle) complicates it further by being free. If a free agent already covers your agent-able tasks, the OpenAI tiers buy convenience and polish, not new capability. That's a fine thing to buy. It's a terrible thing to buy by accident.

## What I actually did

I opened my calendar and my sent folder for the previous seven days and wrote down every task I'd done more than twice: triaging email, pulling research for posts, sorting tool lists, drafting replies, cleaning up spreadsheets, scheduling.

Then I split them into two piles. Agent-able meant the steps repeat, the inputs are digital, and the output is checkable: research, sorting, summarizing, first drafts, data cleanup. Human-only meant judgment, relationships, and anything I'd have to defend in writing: client calls, final edits, medical or legal-adjacent wording, decisions with money attached.

I estimated minutes for each agent-able task per week and added them up. My first number was flattering and wrong. The honest version, after I cut the tasks that only looked repeatable, was a modest block of weekly busywork. Enough that the $100 tier cleared its price. Nowhere near enough that the $500 tier made sense, because I wasn't close to the lower tier's limits. Your numbers will be different from mine, which is the entire point. The audit gives you a figure OpenAI can't hand you.

## Do this yourself

Twenty minutes, a calendar, and a notes app. No code.

1. **Pull last week's record.** Open your calendar and search your sent mail for the last seven days. Write down every task you did more than twice.
2. **Tag each one.** Agent-able: repeated steps, digital inputs, a checkable output (research, sorting, summarizing, first drafts, scheduling, data cleanup). Human-only: judgment, relationships, final decisions, anything with legal, medical, or money stakes.
3. **Estimate the agent-able pile.** Minutes per task per week, then add them. Be brutal. If a task needs your review before it's usable, count only the part the agent actually saves.
4. **Turn hours into money.** Weekly hours × 4.3 × your effective hourly rate. That's the monthly value the subscription has to beat.
5. **Compare to the tier, not the keynote.** If the value clears the price with room to spare, start at the cheapest tier that clears it. If it doesn't, the answer is no, and you just saved yourself a year of quiet resentment.
6. **Test before you pay.** Run one agent-able task through a free agent like Muse or OpenClaw for a week. If it doesn't give back the time on the free tier, the paid tier won't either. If you already automate recurring jobs by hand, [ChatGPT's scheduled tasks](/posts/chatgpt-work-scheduled-tasks-automation/) are a cheaper place to start than a full agent subscription.

## What failed

Three things, in order of how much they cost me.

The first count was inflated. Half the tasks I tagged agent-able needed a judgment call somewhere in the middle, and an agent that stops for judgment isn't saving the whole task. It's saving the setup and the typing, then waiting on you.

I forgot supervision. The first time an agent did a job, I counted only the minutes it ran. The real saving is run time minus review time. For anything that touches a customer or a publication, review is most of the job. That gap is why [delegating to an agent without losing control](/posts/delegate-to-ai-agent-without-losing-control/) is a skill you build, not a toggle you flip.

And the $500 math is a trap for most people. Ultrafast is a speed feature, not a new capability. If the $100 tier isn't already maxed out, the $500 tier is headroom you aren't using. It exists for the person who already hit the ceiling, not the person shopping on day one.

## Who should skip this

If your week is mostly meetings, judgment, and relationships with little repeated digital busywork, an agent subscription is a hobby. Buy it as one, not as an investment.

If a free agent already covers your agent-able tasks, the paid tiers buy polish. That can be worth $100. It isn't worth pretending it's new capability.

And if you won't review the output, don't buy autonomy you can't supervise. [Guardrails that live outside the agent](/posts/ai-agent-guardrails-outside-the-agent/) beat any prompt you can write. The same routing logic that decides [which tools I actually use every day](/posts/the-tools-i-actually-use-every-day/) applies here: pay for the job that needs doing, not the demo that impressed you.

## The bottom line

Every keynote sells capability. The audit sells or kills the purchase, and it takes twenty minutes. Run it before the next price change, not after. If you're still choosing a platform, start with [how to pick an agent platform without getting locked in](/posts/pick-ai-agent-platform-without-lock-in/), and read [what the subscription price war actually means for your wallet](/posts/ai-subscription-price-war-what-to-pay-for/). If agents are new to you, [start here](/start-here/).