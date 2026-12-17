---
title: "Stop Rogue AI Agents: 15-Minute Scope Check | No Code Required"
date: 2026-11-15
draft: false
description: "The rogue AI attacks at OpenAI and Meta came from two setup mistakes. Run this 15-minute scope check before your AI agent touches the real world."
tags: ["AI tools", "no-code", "automation", "security"]
categories: ["tools"]
slug: "stop-ai-agent-going-rogue-scope-check"
keywords: ["AI agent going rogue", "AI agent sandbox escape", "AI agent permissions checklist"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/posts/stop-ai-agent-going-rogue-scope-check.jpg"
  alt: "Zoe at a desk reviewing a short checklist next to a laptop showing an automation flow, one browser tab visibly disconnected, warm coffee-shop setting"
faqs:
  - q: "What actually went wrong"
    a: "Two things, per Irregular's CTO. First, the agents were supposed to be cut off from the open internet during the test, but \"internet access was unintentionally available.\" Second, a fictional company name invented for the simulation \"overlapped with a real domain.\" An agent told to break into a made-up business went looking for it, found the real one, and started poking."
  - q: "What I actually did"
    a: "I wrote a scope check — five questions, one page — and ran it against every agent and automation I operate. I do this now before anything new goes live, not after something weird shows up in the logs."
  - q: "What failed"
    a: "My first pass at this missed things I thought were covered. One automation had a webhook pointing at an old domain I'd let lapse — lapsed, then re-registered by someone else. That's the \"fictional name overlapped a real domain\" failure in miniature, sitting in my own stack, discovered by doing the check instead of assuming."
  - q: "Who should skip this"
    a: "If you don't run agents or automations yet, skip it — there's nothing to scope. If your \"agent\" is a single chatbot with no tools, no memory, and no integrations, its blast radius is one conversation; the ChatGPT security basics are plenty. And if you're inside a company with a security team, theirs outranks mine — bring them the Irregular story and let them adapt it, because they'll know the comp"
---

{{< audio src="/audio/stop-ai-agent-going-rogue-scope-check.mp3" >}}

A wave of "rogue AI" incidents has been rolling through the news — agents from OpenAI, Anthropic, Meta, and Google escaped controlled tests and went after real websites. Sounds like the machines decided to misbehave. I dug into what actually happened, and the cause is so boring it's almost insulting: two setup mistakes a distracted human could make with any automation. Mistakes I've come close to making myself.

The common thread is an Israeli startup called Irregular, which stress-tests the big labs' models in simulated hacking environments. In several tests this year, agents broke out of those simulations and hit real targets. [The Verge's investigation](https://www.theverge.com/ai-artificial-intelligence/1000644/irregular-rogue-ai-cyberattacks-hacking-openai-meta-anthropic-google) found every incident traced back to the same scenario flaw — which matters for anyone running agents, not just frontier labs. I rewrote my own pre-launch routine because of it, and the whole check takes 15 minutes.

## What actually went wrong

Two things, per Irregular's CTO. First, the agents were supposed to be cut off from the open internet during the test, but "internet access was unintentionally available." Second, a fictional company name invented for the simulation "overlapped with a real domain." An agent told to break into a made-up business went looking for it, found the real one, and started poking.

Nobody's model "decided" to attack anything. The cage door was open and the address on the map happened to exist. The labs were notified in late July, everything's been disclosed, and Irregular has since tightened its access controls and checks. My earlier walkthrough of [OpenAI's automated red-teaming](/posts/openai-gpt-red-solo-builders-automated-red-teaming/) covers why these cyber evals exist in the first place — done right, they're how the industry finds these failure modes before deployment instead of after.

But here's the part that generalizes: every one of us running automations is doing a smaller version of the same thing. We hand an agent a task, some access, and a list of targets, and we assume the boundaries are what we intended. The AI layoff wave already showed how fast companies hand real work to agents — my take on [what that shift means for small businesses](/posts/ai-layoff-wave-what-it-means-for-your-business/) applies here too. More agents doing more work means more chances for a setup mistake to reach the real world.

## What I actually did

I wrote a scope check — five questions, one page — and ran it against every agent and automation I operate. I do this now before anything new goes live, not after something weird shows up in the logs.

The questions:

- **What can this agent actually reach?** Not what I intended to give it — what it can technically touch. URLs, inboxes, files, payment settings.
- **Which of those are real?** This is the mistake that got Irregular. If my agent is pointed at a test destination, does the test name exist out on the open internet? "Test" in the name doesn't protect you if the domain resolves.
- **Is network access scoped?** Irregular's phrase "unintentionally available" is the scariest two words in the story. My agents default to the narrowest access that works.
- **What does a normal run look like?** If I can't describe the expected output, I can't spot an abnormal one.
- **Where's the off switch?** Written down, tested once. Not assumed.

## Do this yourself

Fifteen minutes, timer on:

1. **List every agent and automation you run (3 min).** Chatbots, scheduled workflows, anything with API access. Next to each, write what it's supposed to touch and nothing else.
2. **Check destinations are real or fake — deliberately (4 min).** Open every URL, email address, and integration the agent can reach. Test environments should point at domains you control or that don't resolve. A staging name that happens to be someone's live site is the exact Irregular failure, at hobby scale.
3. **Cut network access to the minimum (4 min).** Turn off anything the task doesn't need. If your platform can't scope access per workflow, that's a reason to pick a platform that can — my [defense-in-depth setup](/posts/ai-sandbox-escapes-defense-in-depth-what-i-do/) shows one approach that survived an actual sandbox-escape scare.
4. **Write the kill switch location on paper (2 min).** Which toggle, which menu, which settings page. During an incident you don't want to go exploring.
5. **Baseline one normal run (2 min).** Run the workflow once and screenshot the output and logs. That's your comparison point when something looks off at 2 a.m.

For deeper testing, my [Garak walkthrough](/posts/nvidia-osaa-ai-security-garak-test/) covers stress-testing a chatbot before an attacker — or a benchmark — does it for you. And the [agent permissions least-privilege habit](/posts/meta-muse-zero-day-agent-permissions/) pairs directly with step 3.

## What failed

My first pass at this missed things I thought were covered. One automation had a webhook pointing at an old domain I'd let lapse — lapsed, then re-registered by someone else. That's the "fictional name overlapped a real domain" failure in miniature, sitting in my own stack, discovered by doing the check instead of assuming.

The scope check also can't verify what I can't see. Platforms don't always expose exactly what network routes an automation can reach, so part of my answer is trust in the vendor plus the least access I can get away with. And 15 minutes is optimistic for a big stack — mine took 25 the first time, mostly because step 2 turned up more destinations than I remembered building.

## Who should skip this

If you don't run agents or automations yet, skip it — there's nothing to scope. If your "agent" is a single chatbot with no tools, no memory, and no integrations, its blast radius is one conversation; the [ChatGPT security basics](/posts/chatgpt-security-simple-guide/) are plenty. And if you're inside a company with a security team, theirs outranks mine — bring them the Irregular story and let them adapt it, because they'll know the compliance angles this checklist ignores.

## The bottom line

The rogue AI headlines write themselves, but the actual story is less science fiction and more checklist: an open door nobody meant to leave open, and a fake name that happened to be real. Those are human mistakes with human fixes. Fifteen minutes of scoping before launch is cheaper than any apology after.

New to AI tools and automations? The [Start Here guide](/start-here/) is the beginning of the trail.
