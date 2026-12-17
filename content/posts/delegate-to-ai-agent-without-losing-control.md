---
title: "Delegate Tasks to AI Agents Without Losing Identity | No Code Required"
date: 2026-12-01
draft: false
description: "Instinct hit a $10B valuation on agents that act as you. Here's how to delegate tasks to an AI agent without handing over your identity, spend, or accounts."
tags: ["AI agents", "Instinct", "privacy", "automation"]
categories: ["tools"]
slug: "delegate-to-ai-agent-without-losing-control"
keywords: ["AI agent delegation", "personal AI agent", "AI agent identity", "give AI agent access safely"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/posts/delegate-to-ai-agent-without-losing-control.jpg"
  alt: "Zoe at a coffee-shop table handing a small key-shaped card to a laptop on the table, notebook open, warm editorial light"
faqs:
  - q: "What is Instinct?"
    a: "Instinct is a consumer AI agent that launched invite-only in August 2026. It books travel, makes purchases, pays bills, cancels subscriptions, and runs research, using its own phone number and computer on your behalf. It raised a $1B Series C at a $10B valuation from Sequoia, Benchmark, and Coatue."
  - q: "What is the 'trusted person network'?"
    a: "A feature that lets one person's agent coordinate directly with their friends' agents to plan things. It's the clearest sign yet that agents are becoming entities that talk to other agents, not just tools you type into."
  - q: "What's the risk of an agent acting as me?"
    a: "An agent with your credentials can speak as you, spend as you, and sign up for things as you, so any mistake wears your name. The fix is a separate identity, a hard spend limit, and a human gate on anything that sends money or messages to strangers."
  - q: "Do I need a tool like Instinct to use this?"
    a: "No. The same rules apply to any automation you already run: give it its own login where you can, cap what it can spend, and keep an approval step between the agent and your money or reputation."
---

{{< audio src="/audio/delegate-to-ai-agent-without-losing-control.mp3" >}}

A startup called Instinct just raised a billion dollars at a ten-billion valuation, and the pitch is simple enough to be uncomfortable. Instinct is an AI agent that acts as you. It books your travel, pays your bills, cancels your subscriptions, and makes phone calls using its own number and computer, [as TechCrunch reported](https://techcrunch.com/2026/09/28/viral-ai-agent-instinct-raises-1b-series-c-at-a-10b-valuation/). It even has a "trusted person network" where your agent coordinates plans with your friends' agents directly, machine to machine. We have written about [agents that browse the web for you](/posts/chrome-ai-browse-web-for-you/) and the [rules governments are starting to write](/posts/eu-ai-act-transparency-solo-builders/), but this is the part that lands on your desk: the moment your agent starts wearing your identity, every mistake it makes is signed with your name.

You don't need a ten-billion-dollar product to run into this. If you have any automation that posts as your brand, sends email from your address, or spends on your card, you already delegate identity. This post is about doing it on purpose.

## The two things you are actually handing over

Instinct's growth story hides a useful distinction. There's the data you disclose (the privacy complaint that followed Instinct's launch, when its first privacy policy overreached before being rewritten), and there's the authority you grant. Data is what the agent knows. Authority is what it can *do* as you. Most people worry about the first and ignore the second, which is backwards, because authority compounds.

Every capability Instinct advertises is a grant of authority: pay this bill, order this thing, call this business, plan with this person's agent. Hand a single credential to an agent that can both read your inbox and spend your card, and one compromised or confused agent can drain an account before you finish your coffee. The "[trusted person network](/posts/doordash-cli-agentic-commerce-solo-builders/)" turns it up again, because now your authority travels to someone else's agent, on their schedule, with your name attached.

The uncomfortable fact underneath the valuation: agents are being built to be *you*, and almost nobody is being taught to design that delegation. So design it yourself.

## What I actually did

I inventoried every place an automation of mine can speak or spend as the brand. The list was shorter than I feared and worse than I hoped. My content pipelines can post to social, send email through the brand's mail service, push code, and trigger deploys, all without a human in the loop. Nothing on the list could spend money, which was the one piece of luck. Everything on the list could *say something in public as the brand*, which is the risk that keeps me up later than a rogue purchase would.

Then I sorted each item by one question: what is the worst sentence this automation could post in the brand's name tonight while I sleep? For the posting tools, the answer was bad enough that I added two things. A daily send limit, so a stuck loop can't flood a channel. And a rule that anything going to a person I haven't messaged before gets held for review, which is the same idea as [giving an agent its own boundaries](/posts/ai-agent-guardrails-outside-the-agent/) rather than trusting it to self-police.

I also did the thing Instinct's own auditors would recommend: I stopped sharing my primary credentials. Two automations had been running on an account I also use personally. I moved them to their own logins, so when one of them does something stupid, the blast radius is a throwaway identity and not my actual one.

## Do this yourself

Four moves, one sitting:

1. **List every "as you" action.** Posting, emailing, paying, signing up, messaging. For each, write whether a human approves it or it just happens. Honest lists are uncomfortable; that's the point.
2. **Split the identity.** Wherever you can, give the agent its own login, its own phone number, its own email alias, its own card. Instinct does this with its own number and computer. You can do a poor version of the same thing today, and a separate identity is the single biggest brake on a runaway agent. (Meta's Muse taught the same lesson when [a broken permission let a single command seize a whole account](/posts/meta-muse-zero-day-agent-permissions/).)
3. **Cap the spend and the volume.** A hard limit on money, and a limit on outbound messages per day. Limits turn an emergency into an inconvenience. No agent should be able to spend without a ceiling you set while calm.
4. **Put a human gate on the irreversible.** Anything that sends money, posts publicly, or contacts someone new gets an approval step. If your agent lives in a chat app, that gate can be a single yes/no message to you. Keep [the same scorecard you'd use on any platform](/posts/score-ai-platform-risk-before-building/) for reversibility, because "can I undo this" is the whole question.

## What failed

My first draft of the send limit was too clever: I capped total messages per day, which meant a genuine busy day could lock out the approvals I actually wanted. I switched to capping only *new-recipient* messages, which is where the real risk sat anyway. Also honest: moving two automations to their own logins broke one integration that quietly depended on my personal account's cookies. I found it in an hour, but it's a reminder that separating identity costs a little plumbing.

And I can't verify any of this holds under a real prompt-injection attack. Instinct's investors are betting the agents get safe; I'm betting that limits and separate identities buy me enough time to notice.

## Who should skip this

If you don't run automations that act under your name, skip it. If you use a personal agent like Instinct or Muse as a convenience, do step two and step three at minimum, because the privacy policy is not the part that can hurt you. And if you sell a service where your reputation is the product, this is not optional: your agent's worst night is your worst review, and the ten-billion-dollar agents are about to make acting-as-you the default rather than the exception.

Delegate the task. Keep the identity.

More no-code AI guidance without the hype starts at [/start-here/](/start-here/).
