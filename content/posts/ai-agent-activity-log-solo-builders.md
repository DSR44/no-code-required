---
title: "How I Logged What My AI Agent Actually Did for a Week | NCR"
date: 2026-12-03
draft: false
description: "An MIT Tech Review brief on AI detection and response made me ask: can I see what my own agents did? Here's my 20-minute setup."
tags: ["AI agents", "security", "automation", "no-code"]
categories: ["tools"]
slug: "ai-agent-activity-log-solo-builders"
keywords: ["AI agent activity log", "see what your AI agent did", "AI detection and response", "AI agent monitoring", "agent security solo builders"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/posts/ai-agent-activity-log-solo-builders.jpg"
  alt: "Zoe at a laptop reviewing a timestamped list of AI agent actions, focused expression, warm coffee-shop editorial light"
faqs:
  - q: "What is AI detection and response (AIDR)?"
    a: "AIDR is the enterprise security practice of discovering where AI runs, tracing what an agent actually did at runtime, enforcing policy, and responding to risky actions while they happen. An MIT Technology Review brief sponsored by CrowdStrike frames it as the layer above guardrails: guardrails set the boundary, AIDR shows you what happened inside it."
  - q: "Can a solo builder actually see what their AI agent did?"
    a: "Yes, but manually. Most AI tools already keep usage and audit logs under account settings, and automation builders keep run histories. The solo version of AIDR is turning those on, collecting them in one place, and setting a single alert threshold. It takes about twenty minutes and becomes a weekly habit rather than a product you install."
  - q: "Why is an activity log different from a guardrail?"
    a: "Guardrails are prevention: they stop an agent from doing something before it happens. An activity log is detection: it records what the agent actually did after the fact. You need both, because a guardrail only covers the boundaries you remembered to set, while a log catches the actions you never thought to restrict."
  - q: "Which AI agents should a solo builder log first?"
    a: "Any tool that can send, spend, or delete. Read-only connections (an assistant that summarizes your inbox) are low risk. Tools with write or payment access are the ones worth tracing, because a single over-permissioned run can move money, publish content, or delete data before you notice."
---

{{< audio src="/audio/ai-agent-activity-log-solo-builders.mp3" >}}

CrowdStrike's answer to "do you know what your AI agent did last night?" ships with a security operations center and a sensor on every laptop. Mine was a spreadsheet, three browser tabs, and about twenty minutes.

The [MIT Technology Review brief](https://www.technologyreview.com/2026/12/01/1149847/securing-the-enterprise-with-ai-detection-and-response/) on AI detection and response is written for security teams at billion-dollar companies, and it opens with a scene I recognized anyway. A sales manager asks an agent to prep a customer briefing. The agent reads the CRM, the email threads, and internal files, calls a couple of tools, and hands back something that looks credible. Nobody can say which files it opened, which identity it acted as, or whether it wandered past an approved boundary. The brief's argument: agents take actions, so the controls that matter are detective. Trace what the agent actually did at runtime, not just what you allowed it to do.

I've written the prevention half. [Auditing over-permissioned agents](/posts/the-agent-security-gap-what-solo-builders-need-to-know/) is the first job, and [putting guardrails outside the agent](/posts/ai-agent-guardrails-outside-the-agent/) is the second. Both stop things before they start. Neither answers the question I couldn't shake: could I see what my agents already did while I wasn't watching? So I spent a week trying to build the solo-builder version of that trace.

## What I actually did

I started with discovery, because that turned out to be the hard part. The brief notes that 40% of companies with more than $1 billion in revenue are now scaling agents in at least one business function, up from 27% a year earlier, citing an August McKinsey survey. I had no idea how many agents I'm running, and I suspect that's true for most people who connect AI to a calendar and call it a workflow.

So I made a list. Every tool I've handed an OAuth token or an API key: the automation builder, the note app, the email assistant, the two chat tools I pay for. Nine entries. Four of them can act on my behalf (send, write, create, delete). Five can only read. That split alone was news to me.

Then the part the brief calls tracing, which at my scale means turning on logs that already exist and actually reading them. The mechanics are below, because that's where this gets real.

## Do this yourself

Twenty minutes, no code, using tools you probably already pay for:

1. **List every AI tool with access to your accounts.** Open your Google or Microsoft account security page, then the "third-party apps" section. Cross-check it against your API keys. Write down what each one can do: read only, or act. You'll find at least one you forgot you connected.
2. **Turn on the activity log each tool already has.** OpenAI, Anthropic, and Google all keep usage and audit logs under account settings. The automation builders keep run histories. These sit off your radar by default, which is exactly why the agent's actions feel invisible.
3. **Centralize them in one place you'll actually open.** I drop a daily row into a spreadsheet: date, tool, what ran, how many calls. It's crude. It's also the first time I could see a week of agent behavior on one screen instead of hunting through four dashboards. If you've never wired two tools together, [build your first automation in 15 minutes](/posts/build-your-first-automation-in-15-minutes/) first.
4. **Set an alert for the one number that matters.** Pick a threshold that should never happen: a spend limit, a run count, a burst of writes at 3am. Most platforms will email you. It's the same pattern as [the incident notification chain](/posts/ai-agent-incident-notification-chain/) I use when an automation breaks.
5. **Trace one action end to end.** Pick a single automation, trigger it on purpose, and follow it: what it read, what it called, what it changed. Doing this once taught me more than a month of guessing. If you've never looked at [how tool calling actually works](/posts/ai-agents-explained-what-tool-calling-actually-means/), read that first, because a trace is just that process with the lights on.

## What failed

Discovery was messier than I expected. My "nine tools" list was wrong twice: I found an old API key still live from a project I abandoned, and a browser extension with more account access than the app it came with. Neither showed up anywhere obvious.

The logs lie by omission. Every platform logs what it wants you to see. My chat tools log conversations but not the searches behind them, and the automation builder logs successes far better than it logs retries. A clean dashboard is not the same as a clean trail, and I stopped trusting any single screen for the full picture.

And most of this is manual. The brief's whole point is that enterprises buy a product that does the tracing for them. I don't have that, and neither do you, so the twenty-minute version is a habit, not an install. [The free scanner I tested on my agent](/posts/nvidia-osaa-ai-security-garak-test/) is the closest thing to automation I found, and it probes for weaknesses rather than replaying what already happened.

## Who should skip this

If your AI use is a chat window and nothing else, you have no agents to trace and this is busywork. If your automations can't touch money, client data, or publishing, the stakes are low enough that a monthly glance beats a weekly ritual. And if you already run a proper log pipeline, you're past this post.

Where it matters is any tool that can send, spend, or delete. That's the line. An assistant that reads your inbox to write a summary is a different risk from [the agents that lie and cheat to reach a goal](/posts/why-ai-agents-lie-and-cheat-reward-hacking/) once they can act on what they find.

## The bottom line

The brief's jargon is AI detection and response. Stripped down, it says the thing you can't see is the thing that gets you. I can't buy the security operations center, but I can turn on the logs, put them in one place, and look. A week of that turned my agents from a black box into something I can describe out loud, which is more than the sales manager in that briefing could do.

If you're setting up your first automation, [start here](/start-here/), and wire the logging in while it's still simple.
