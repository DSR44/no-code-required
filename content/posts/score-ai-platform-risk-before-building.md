---
title: "How to Score AI Platform Risk Before You Build Your Workflow on It"
date: 2026-11-24
draft: false
description: "Meta's Muse sent employees other people's bank balances. Run this five-factor AI platform risk scorecard before you build a workflow on any tool."
tags: ["Meta", "Muse", "AI agents", "platform risk"]
categories: ["tools"]
slug: "score-ai-platform-risk-before-building"
keywords: ["AI platform risk", "should I build on this AI tool", "Meta Muse trust", "AI vendor dependency"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/posts/score-ai-platform-risk-before-building.jpg"
  alt: "Zoe at a coffee-shop table scoring a checklist in a notebook beside a laptop, coffee cup, warm editorial light"
faqs:
  - q: "What did Meta employees say about Muse?"
    a: "Internal posts seen by Reuters describe Muse sending unprompted messages that referenced private data: a reminder to answer a Signal message from a sister, chats about apps the employee had never connected, and a message quoting two bank balances. Meta says the messages were hallucinations from built-in engagement prompts; employees doubted that because the details were so specific."
  - q: "Why does it matter if it was a hallucination or a leak?"
    a: "Because you cannot tell the difference from the outside, and that is the actual risk. A leak and a convincing hallucination look identical to the user, so you cannot audit which one happened, which means you cannot know what the platform really touched."
  - q: "What is the five-factor scorecard?"
    a: "Score any platform on blast radius, failure visibility, exit cost, counterparty risk, and reversibility. A tool that scores badly on failure visibility, like Muse here, is one you cannot supervise, no matter how cheap or fast it is."
  - q: "Should I stop using Muse?"
    a: "That depends on what you have wired into it. As a chat toy the stakes are low. If it touches client data, money, or anything you would have to explain to a customer, run the scorecard first and keep the risky pieces out."
---

{{< audio src="/audio/score-ai-platform-risk-before-building.mp3" >}}

The most useful sentence to come out of Meta's Muse mess this week is a denial. Employees testing the agent got messages that quoted their bank balances, referenced a Signal chat with a sister they never connected, and asked about apps they had not linked. Meta's explanation, [reported by Fortune from internal posts](https://fortune.com/2026/11/23/meta-muse-ai-agent-unsettled-meta-own-employees/), is that the agent was hallucinating. And here's the thing that should stop you cold: the employees didn't believe it, because the numbers were too specific. "Your Capital One balance is $2722.58, your Charles Schwab balance is $5899.57." Either Muse invented two precise figures, or it read them. From the outside, those two possibilities look identical.

That ambiguity is the whole problem, and it is not Meta's alone. I've written [the plain-English guide to what Muse and Spark actually are](/posts/meta-muse-spark-1-1-what-solo-builders-need-to-know/) and [the permissions audit to run after a Muse 0-day](/posts/meta-muse-zero-day-agent-permissions/). This post is the step before both: a scorecard for deciding whether a fast-moving platform deserves your workflow at all.

## The failure you cannot see is the expensive one

Muse has been downloaded more than 10 million times since September and is central to Meta's plan to make billions from AI. It is also, according to the same reporting, set up by default on Android with permission to read push notifications, and a member of Meta's Superintelligence team conceded that its engagement prompts "bias towards the most uncomfortable topics, like finances/security/safety." Meta's spokesperson makes a fair point about opt-in consent on Mac and Android. None of that resolves the core issue.

When a platform's failure mode is indistinguishable from its normal output, you lose the ability to supervise it. A leak and a hallucination produce the same screen. You cannot log the difference, you cannot report it, and you cannot decide whether to trust the next message. For a solo builder, that flips the usual question. You stop asking "is this tool good?" and start asking "if this tool fails, will I know?"

## What I actually did

I scored Muse against the five factors below, then scored the tools I actually run my business on, because a scorecard you only point at other people is a press release. Muse failed two factors outright: failure visibility, for the reason above, and counterparty risk, since JPMorgan's Jamie Dimon has said the bank won't let agents touch customer accounts and Amazon is already blocking Muse from shopping. Both are the kind of wall that breaks an integration with no warning to you.

My own stack scored better but not clean. My weakest factor was exit cost: two of my automations reference a single vendor's API shape directly, so migrating them is a rewrite, not a settings change. I had been telling myself they were portable. They are portable the way a fish is portable.

## Do this yourself

Score any platform before you wire it into real work. One point per factor, one being "fine" and five being "this will hurt."

1. **Blast radius.** What can the tool touch if it does its worst? Email, files, money, client records. The broader the access, the higher the score. Muse's default notification access on Android is a textbook wide blast radius.
2. **Failure visibility.** When it goes wrong, will you know? A wrong answer you can spot is cheap. A wrong answer that looks like a right one is expensive, and that is exactly where Muse landed this week.
3. **Exit cost.** If you had to leave tomorrow, what breaks? Count the automations that reference this platform's specific quirks. If the honest answer is "I'd rebuild them," score it high.
4. **Counterparty risk.** Are other companies walling this platform off? Banks and retailers blocking an agent is an early warning that your integrations will break on someone else's schedule. [Agentic commerce is already colliding with this everywhere](/posts/doordash-cli-agentic-commerce-solo-builders/).
5. **Reversibility.** Can you export what you put in and undo what it did? A tool that can act but not be rolled back is a one-way door.

Total the five. Anything at 18 or above, keep it out of client work and money until you have a fallback. Anything at 22 or above, treat it as a demo, not a dependency. The same math applies to [any vendor you build on](/posts/ai-vendor-risk-pentagon-anthropic-ruling/), which is why I run it quarterly.

## What failed

Two honest notes. First, my own exit-cost estimate was optimistic until I actually tried to migrate one automation and discovered three undocumented dependencies I had forgotten I built. Scorecard numbers are guesses until you test one. Second, the scorecard cannot tell you which failure you will get, only how badly you are positioned for it. Muse might be hallucinating every one of those messages, exactly as Meta says. The scorecard does not care, and that is the point: it prices the ambiguity, not the outcome.

I also could not verify the bank-balance messages independently, and neither could the reporters who saw the internal posts. Treat the specific numbers as reported, not proven.

## Who should skip this

If Muse is a chat toy you use for fun, skip all of this; the stakes are a weird notification. If you are building a workflow on any agent platform that touches money, client data, or anything you would have to explain to a customer, this is your pre-flight check. And if you have already wired one in, the scorecard is still worth ten minutes, because [the tool-calling layer is where all of this lives](/posts/ai-agents-explained-what-tool-calling-actually-means/), and it is easier to unplug a tool you scored than one you trusted.

Run the numbers before the platform runs yours.

More no-code AI guidance without the hype starts at [/start-here/](/start-here/).
