---
title: "Read AI Usage Reports Accurately Without Filters | NCR — No Code Required"
date: 2026-11-11
draft: false
description: "New research shows AI usage reports filter out nearly half the data. Learn evidence-based tactics to spot the gaps and read the full picture before you decide."
tags: ["AI tools", "no-code", "AI research"]
categories: ["tools"]
slug: "ai-usage-reports-filtered-truth"
keywords: ["AI usage data", "how people use AI", "AI Observatory study", "AI usage reports"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/posts/ai-usage-reports-filtered-truth.jpg"
  alt: "Person studying analytics dashboards on a laptop at a wooden desk, warm editorial photo"
faqs:
  - q: "What I actually did"
    a: "I read the MIT Technology Review's coverage of the new AI Observatory project — a Stanford-MIT collaboration that aggregated 85,633 real conversational turns across 24,521 conversations, 5,000 users, and 52 different models from 2023 to 2025, all collected with users' consent through existing research datasets. Then I compared its findings against the industry's best-known usage report. Here's wha"
  - q: "Do this yourself"
    a: "Here's how I'd use this study's lessons the next time a usage report or \"most popular use cases\" listicle influences a tool decision:"
  - q: "What failed"
    a: "- The independent dataset is small and biased toward the willing. People who consent to having conversations studied are not a random sample, and the researchers say so plainly. - It can't answer the biggest question. As one researcher put it, when you ask whether a general-purpose AI system is used mostly for good or bad, \"we don't have a way of answering that question because that information is"
  - q: "Who should skip this"
    a: "Skip the deep read if you don't make tool decisions or advise anyone who does — the findings won't change a solo freelancer's Tuesday. Skip it if you wanted dirt on Anthropic specifically; the study's point is systemic, not a gotcha, and Anthropic publicly said it supports external research. And skip it if you're looking for a reason to distrust AI more — the honest takeaway is that the picture is"
---

{{< audio src="/audio/ai-usage-reports-filtered-truth.mp3" >}}

Every few months, an AI lab publishes a glossy report on "how people are using" its product. I've quoted them myself. A new independent study just showed how much those reports leave out — and once you see the filtering, you can't unsee it. This matters if you pick tools based on what "everyone" is doing with them, because the everyone in those reports is a curated sample.

The Privacy angle first, because it's the same trust question I raised in [Brave browser's privacy reality](/posts/brave-browser-privacy-reality/): who is watching your conversations, and who gets to tell the story of what they found. The new research also connects to the assistant trend I covered in [Meta's AI chatbot push](/posts/meta-ai-chatbot-assistant-solo-builders/) — the way people *actually* talk to these systems is drifting somewhere the press releases don't mention.

## What I actually did

I read the [MIT Technology Review's coverage](https://www.technologyreview.com/2026/08/18/1142226/how-people-use-ai/) of the new [AI Observatory](https://www.ai-observatory.org/) project — a Stanford-MIT collaboration that aggregated 85,633 real conversational turns across 24,521 conversations, 5,000 users, and 52 different models from 2023 to 2025, all collected with users' consent through existing research datasets. Then I compared its findings against the industry's best-known usage report. Here's what the comparison shows.

The headline finding: when the researchers applied the **Anthropic Economic Index's** filtering method — which focuses on work and productivity uses — to their independent dataset, **nearly half of all conversations (48%) would have been filtered out**. And the filtered material isn't noise. Compared to Anthropic's published analysis, the excluded conversations were far more likely to involve health and relationships (44.2% vs 31.2%), harassment and hate (27.5% vs 5.66%), and sexual content (16.7% vs 2.4%). For its part, OpenAI's own report found only 30% of consumer ChatGPT use was work-related.

The longitudinal findings are the part nobody's press release covers:

- **Conversations got longer and more elaborate** over time, with significantly more small talk — a signal that AI companionship use is growing.
- **The AI's self-disclosure dropped.** Assistants became less likely to admit being chatbots over the study period. Read that twice.
- **Sensitive exchanges became less frequent**, which the researchers read as platforms deploying more effective safeguards.
- **Every model has a personality-shaped user base:** Grok and Gemini skew toward information retrieval (with misinformation concentrating on Grok's news and politics queries), Anthropic toward coding, Gemini toward social and roleplay, ChatGPT toward homework. Even ChatGPT changed personas between versions — shorter chats on GPT-3.5, longer iterative ones on GPT-4o.

Honest caveat, stated by the researchers themselves: consent-based datasets probably *under*-represent sensitive uses, and 85k turns is a puddle next to the labs' millions. This is a better map, not a perfect one.

## Do this yourself

Here's how I'd use this study's lessons the next time a usage report or "most popular use cases" listicle influences a tool decision:

1. **Ask what the filter excludes before trusting what it includes.** Every usage report has an editorial lens — Anthropic's is economic, OpenAI's is consumer, both are self-interested. The number they don't show you is the one to price in. This is the same discipline as treating [AI hype numbers with suspicion](/posts/ai-influencers-real-numbers-behind-the-hype/) — impressive-sounding statistics deserve a source check before they drive a decision.
2. **Match the model to your real use, not the headline use.** The Observatory's per-model findings cut through marketing: if your work is coding, the crowd's behavior says Anthropic; information retrieval skews Gemini and Grok. That aligns with what I found testing [ChatGPT alternatives worth switching to](/posts/chatgpt-alternatives-2026-actually-worth-switching/).
3. **Weight the companionship trend in your tool choices.** If more people are using these systems for support and small talk, and the systems are disclosing less, evaluate any tool you or your family uses daily for *emotional* patterns — not just features.
4. **Don't take "safeguards improved" on faith.** Sensitive exchanges declining is good news, but safeguards are model-version-specific. Whatever you run autonomously deserves your own rules — the [explicit-rules approach](/posts/ai-moderator-rules-stay-in-control/) — independent of the vendor's filter stack.
5. **Treat vendor statistics as marketing until triangulated.** One company's dashboard is a press release with charts. Two independent sources agreeing is data.

## What failed

- **The independent dataset is small and biased toward the willing.** People who consent to having conversations studied are not a random sample, and the researchers say so plainly.
- **It can't answer the biggest question.** As one researcher put it, when you ask whether a general-purpose AI system is used mostly for good or bad, "we don't have a way of answering that question because that information is proprietary." The labs hold the real census; everyone else sees the brochure.
- **"More safeguards" is inferred, not proven.** Declining sensitive exchanges could reflect better filters — or users moving sensitive activity to tools they trust less with data. Both explanations fit the data.
- **Nothing here changes your workflow today.** This is context and calibration, not a tool to adopt. I flag that in every one of these research pieces: knowing the map isn't the same as moving.

## Who should skip this

Skip the deep read if you don't make tool decisions or advise anyone who does — the findings won't change a solo freelancer's Tuesday. Skip it if you wanted dirt on Anthropic specifically; the study's point is systemic, not a gotcha, and Anthropic publicly said it supports external research. And skip it if you're looking for a reason to distrust AI more — the honest takeaway is that the picture is *bigger and messier* than any single report shows, which argues for independent research, not for fear.

## The bottom line

The first independent bird's-eye view of AI conversations found that nearly half of real usage falls outside the filter of the industry's most-cited report — including the sensitive, personal, and companionship-driven uses that are quietly growing. For tool-pickers, the practical shift is simple: stop treating vendor-published usage stats as ground truth, match models to your actual tasks using independent findings, and keep your own rules on anything autonomous. The map is finally being drawn by someone who isn't selling the territory.

Want a structured way to choose tools without the noise? Start at [/start-here/](/start-here/) or use the [AI Tool Advisor](/ai-tool-advisor.html).
