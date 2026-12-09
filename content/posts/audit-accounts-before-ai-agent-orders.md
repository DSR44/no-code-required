---
title: "How I Audited My Accounts Before Letting an AI Agent Order for Me"
date: 2026-12-09
draft: false
description: "Instinct can now order DoorDash from a text, pulling from your digital life, right after a 273M-user breach. Run this 20-minute access audit first."
tags: ["AI agents", "privacy", "DoorDash", "no-code"]
categories: ["tools"]
slug: "audit-accounts-before-ai-agent-orders"
keywords: ["AI agent account access", "DoorDash agent privacy", "connect accounts to AI agent", "AI agent security checklist", "agentic commerce privacy"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/posts/audit-accounts-before-ai-agent-orders.jpg"
  alt: "Zoe at a coffee-shop table reviewing a checklist of connected apps on her laptop with a phone showing a text-based AI agent, careful expression"
faqs:
  - q: "What is the Instinct and DoorDash partnership?"
    a: "Instinct, an AI agent startup, now connects to DoorDash. You link your DoorDash account once, then text the agent what you need and it orders from restaurants, grocery stores, and retail shops. It can also pull details like a date and address from an invite, or read a screenshot of a grocery list and fill the cart."
  - q: "Why does the DoorDash breach matter for AI agents?"
    a: "DoorDash disclosed a breach affecting more than 273 million customers, exposing names, emails, phone numbers, and physical addresses, with hackers reportedly using AI tools to gain access. Connecting that account to an agent that also pulls context from your calendar and messages widens what a single compromise could reach, which is why an access audit matters before you link anything."
  - q: "How long does the access audit take?"
    a: "About twenty minutes. List the accounts you would connect, check what each one exposes and what scopes the agent requests, move the connection onto a separate payment card, enable an activity log, and place one low-stakes order before trusting it with anything real."
  - q: "Should I connect my DoorDash account to an AI agent?"
    a: "Only after you have audited what it exposes and limited the blast radius. If you would not hand a stranger the same access, do not hand it to an agent you cannot inspect, and never let it use your primary payment method."
---

{{< audio src="/audio/audit-accounts-before-ai-agent-orders.mp3" >}}

Instinct, the AI agent startup now valued in the billions, announced a partnership with DoorDash this week. You connect your DoorDash account once, then text the agent what you need and it orders from restaurants, grocery stores, and retail shops. It can pull a date and address from a party invite, or read a screenshot of a grocery list and fill your cart. That's a genuinely useful shortcut. It also lands weeks after DoorDash disclosed a breach affecting more than 273 million customers, exposing names, emails, phones, and physical addresses, with hackers reportedly using AI tools to get in. So the question isn't whether the agent is convenient. It's what you're opening when you connect it.

I've written about [DoorDash and agentic commerce](/posts/doordash-cli-agentic-commerce-solo-builders/) before, and about [delegating to an agent without losing control](/posts/delegate-to-ai-agent-without-losing-control/). This post is the part that comes first: the twenty-minute audit I run before I let any agent touch a real account.

## What the deal actually changes

Three things. You link an account once, which usually means a standing authorization, not a one-time handshake. The agent gets cross-app context, reading your calendar and messages to find an address or a date. And it can act on an image, turning a screenshot of a recipe into a filled cart. Convenience aside, each of those is a data path you're opening. The Uber comparison is worth holding onto: the company said only about 500 of 320 million trips and orders involved an agent last quarter. The capability is early, and early features tend to have early rough edges.

## What I actually did

Before connecting anything, I listed the accounts an ordering agent would want: the delivery app, my calendar, my messages, and a payment method. Four surfaces. Then I checked each one the way I'd check a new employee's access, not a new app's onboarding.

The delivery account was the eye-opener. It already held years of addresses and order history, and the breach notice made clear that history is exactly what leaked elsewhere. My calendar and messages were worse: they contain addresses, names, and travel dates that have nothing to do with food. And my payment method was my primary card, shared with everything else. By minute fifteen I'd decided the agent could have a scoped connection and a single-purpose card, or nothing at all. That's the whole value of the audit: it turns "connect once" from a tap into a decision.

## Do this yourself

Twenty minutes, a notes app, no code.

1. **List every account the agent would touch.** Not just the delivery app. Calendar, messages, contacts, and payment. Write them down; the list is usually longer than you expect.
2. **Check what each one exposes.** Open each app's privacy settings and note what it holds: addresses, order history, travel dates, card numbers. If a surface has data unrelated to the task, that's a reason to scope it out.
3. **Read the permission screen, not the marketing.** When you connect, look at exactly what scopes the agent requests. "Order for you" and "read your calendar and messages" are different asks. Decline anything broader than the job.
4. **Use a single-purpose card.** Give the agent a card with a low limit, used only for this. If something goes wrong, you cancel one card, not your whole financial life.
5. **Turn on an activity log.** Whatever the agent does should leave a trail you can review. If it can act and you can't see what it did, that's [the logging problem I wrote about](/posts/ai-agent-activity-log-solo-builders/), and it's disqualifying.
6. **Place one low-stakes order first.** A coffee, not a holiday delivery to a friend's address you pulled from an invite. Watch what it does, check the log, then decide whether to widen access.

## What failed

"Connect once" is doing a lot of work in that sentence. Standing authorizations can outlive the task, and they're easy to forget. I found two OAuth connections from old experiments still holding access I thought I'd revoked. Audit your existing connections too, not just the new one.

The breach timing wrecked my first instinct to trust it. DoorDash says the incident is contained, and I have no reason to doubt the specifics, but "hackers used AI tools" is a preview of the exact threat model an ordering agent lives inside. Trust the audit, not the apology.

Cross-app context cuts both ways. The feature that pulls an address from an invite is the feature that reads your invites. If you wouldn't want an agent summarizing your messages for a vendor, don't enable that scope for a grocery run.

And the adoption number is a warning, not a joke. If almost nobody uses agents to order, the happy paths are the only paths that have been tested. You are the edge case. Plan for it.

## Who should skip this

If you won't do the audit, skip the agent. Connecting your primary accounts to something you can't inspect is not a time-saver; it's a liability with a nice interface.

If you only order takeout twice a month, skip it. Saving a few taps a month doesn't justify a standing authorization. The math only works if the agent does real, repeated work.

And if your payment method is one card for everything, fix that before you connect anything. A dedicated card is the cheapest insurance in this entire workflow, and it's the same logic as [putting guardrails outside the agent](/posts/ai-agent-guardrails-outside-the-agent/) instead of trusting the prompt to behave.

## The bottom line

The Instinct and DoorDash deal is a real preview of where consumer AI is going: you text a need, an agent handles the errand. That's fine, and it's coming whether or not this specific partnership sticks. What you control is the surface you hand over. Twenty minutes of auditing, a scoped connection, and a single-purpose card turn a blind "connect once" into a decision you can defend. Do that, and the convenience is worth it. Skip it, and you've just given an early feature a key to everything. New to agents? [Start here](/start-here/), and keep the [stack you actually use](/posts/the-tools-i-actually-use-every-day/) as small as the access you grant.