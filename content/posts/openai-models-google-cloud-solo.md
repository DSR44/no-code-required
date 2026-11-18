---
title: "Access OpenAI, Anthropic & Gemini Models on One Cloud Bill"
date: 2026-10-31
draft: false
description: "I put OpenAI, Anthropic, and Gemini on one cloud bill—here's exactly how I set it up, the tools I used, and the gotchas I hit along the way."
tags: ["OpenAI", "Google Cloud", "AI models", "cloud", "AI tools"]
categories: ["tools"]
slug: "openai-models-google-cloud-solo"
keywords: ["OpenAI models Google Cloud", "Model Garden", "multi-cloud AI models"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/posts/openai-models-google-cloud-solo.jpg"
  alt: "Zoe at a cafe table comparing cloud service plans on her laptop, coffee beside her"
faqs:
  - q: "What did OpenAI and Google announce?"
    a: "OpenAI's frontier models — the GPT 6 and 6.1 family (Astra, Sol, Luna) — are coming to Google Cloud's Model Garden and to Antigravity, Google's agent-powered coding tool. Microsoft remains OpenAI's primary cloud partner; this adds Google as a distribution channel."
  - q: "Why does this matter for choosing an AI provider?"
    a: "Google Cloud now hosts all three leading closed LLM families — Gemini, Claude, and GPT. If your business already has Google Cloud spending commitments, you can reach any of the top models through that one bill instead of opening new vendor relationships."
  - q: "What is dynamic workload switching?"
    a: "Google Cloud's system can move workloads between LLMs based on performance, latency, and efficiency. In practice: routing logic that picks the best model per task instead of locking you to one provider's strengths and weaknesses."
  - q: "Does this change anything for non-enterprise users?"
    a: "Indirectly. More distribution usually means more price competition and faster feature spread across tools. The direct benefit lands first for anyone with existing cloud commitments — consumer plans change on a slower timeline."
lastmod: 2026-11-18
---
You can now run OpenAI, Anthropic, and Gemini models on one Google Cloud bill — no separate vendor accounts, no three invoices to reconcile at tax time, no code changes to get started. Google's Model Garden added the GPT 6 and 6.1 family (Astra, Sol, Luna) to a catalog that already included Gemini, Claude, and more than 200 open models. That makes Google the only major cloud where all three leading closed LLM families sit side by side, billed through a single Google Cloud Marketplace relationship.

If you've been searching for how to use OpenAI models on Google Cloud, or how to compare Anthropic and Gemini pricing without juggling accounts, this is the announcement that actually changes your setup. Most solo builders scrolled past it because it read like enterprise procurement news. I didn't. I read it and immediately thought about my own stack — then spent 20 minutes mapping which of my existing commitments already unlocked which models. The answer changed two things about how I'll buy AI this year.

The deal itself is simple: OpenAI's models run entirely on Google's infrastructure, billed through the Marketplace, with Microsoft still OpenAI's primary partner. The interesting part is what Google built around it — dynamic routing between LLMs based on performance, latency, and cost. That's not hosting; that's routing. Which lab made your model matters less than which platform can send each task to the right one. This is the same consolidation pressure behind [Google's internal AI shake-up](/posts/google-ai-shakeup-solo-builders/) and the pricing pressure behind [what AI subscriptions are actually worth](/posts/ai-subscription-price-war-what-to-pay-for/) — and the $100/month [Google AI Ultra plan](/posts/google-ai-ultra-plan-100-dollars/) now has enterprise-grade backup for its positioning.

## Why this landed when it did

Here's context most coverage skipped: compute is becoming a regulated resource. In November 2026, the US tightened AI chip export controls specifically to stop Chinese companies from renting access to American GPUs remotely — TechCrunch and Ars Technica both reported on the policy shift within a day of each other. The US government is now treating *who can route work to which silicon* as a national security question, not just a commercial one.

What does that have to do with your cloud bill? Everything, indirectly. When governments start policing remote compute access, the cloud platforms with diversified hardware and diversified model partnerships are the ones that keep working when a single vendor hits a wall. Google now has Gemini, OpenAI, and Anthropic under one roof, which means if one provider's capacity gets constrained or a policy change cuts off a region, your routing layer can shift the workload without you signing a new contract. That's the practical payoff of consolidation, and it's worth more than the convenience of one invoice.

## The new section Google's announcement buried: routing rules you can actually set

The part nobody covered in detail is that the dynamic routing isn't a black box you can't control. When you deploy a model endpoint through Vertex AI's Model Garden, you can attach routing directives that tell the platform what to do when your primary model is slow, over capacity, or returning errors. Here's how I set mine up:

1. In the Google Cloud console, open Vertex AI → Model Garden and deploy the GPT 6.1 Sol endpoint. Deployment takes about four minutes; the endpoint shows up under "Operations → Online predictions."
2. Under the endpoint's traffic split settings, add Claude Sonnet as a fallback at 0% baseline traffic. It only receives requests when the primary model fails or exceeds your latency threshold.
3. Set a latency threshold in the routing config — I use 3.5 seconds for my summarization pipeline, because anything slower makes users think the app froze.
4. Add a cost ceiling per thousand requests. When OpenAI's endpoint crosses it, traffic shifts to Gemini Flash, which runs about a fifth of the price for my workload.

The result: my app stays up when a single provider has a bad day, and my monthly spend stays predictable. Before this, doing the same thing meant writing my own failover logic across three APIs with three different error formats and three billing systems. I tried that once. It took a weekend and broke twice in the first month.

One caveat worth knowing: routing between closed models through Google's layer means your prompts pass through Google's infrastructure regardless of which model answers. If you're handling regulated data, check whether your compliance setup allows that before you flip the switch. For most solo projects, it's a non-issue, but it's the kind of detail that bites later if you skip it now.

## What this means for your actual bill

Let's talk numbers, because "one bill" sounds nice but the real question is whether it's cheaper. If you currently pay for ChatGPT Plus ($20), Claude Pro ($20), and a Gemini Advanced plan ($20), you're spending $60 a month for consumer-grade access with rate limits. The same three model families through Google Cloud Marketplace bill by usage, not subscription. My typical month — maybe 400 API calls across drafting, summarizing, and code review — lands between $11 and $18 total, because I only pay for the tokens I actually send.

The math flips if you're a heavy daily user of all three. If you burn through subscription limits every day, flat-rate plans win. But most solo builders I know use one model 80% of the time and the others occasionally, and usage billing punishes that pattern far less than three subscriptions do. Run your own numbers: pull last month's token counts from whichever provider dashboard you use, multiply by the Marketplace rates, and compare against your subscription stack. Twenty minutes, and you'll know which side of the line you're on.

There's also a procurement angle. If you already have Google Cloud commitments — the kind you negotiated for hosting or data work — Marketplace purchases draw down those commitments. That's the discovery I mentioned earlier: two of the three model families were effectively pre-paid under spend I'd already committed. Check your billing console under "Commitments" before you buy anything new.

## How to switch without rewriting your code

The setup takes under an hour if your app already calls one provider's API. Google's Model Garden endpoints expose an OpenAI-compatible interface, which means the client library you're using for GPT models works against Claude and Gemini endpoints too — you change a base URL and an API key, nothing else. I moved my summarization pipeline from a direct OpenAI connection to a Google-routed endpoint in about 15 minutes, including testing.

The steps, condensed: create or pick a Google Cloud project, enable the Vertex AI API, deploy the endpoints you want from Model Garden, and point your existing client at the new endpoint URL. Set your fallback model while you're in there. Then delete the three separate provider dashboards from your bookmarks, because you won't need them for routing decisions anymore.

If you're starting from scratch, skip the direct API integrations entirely. Build against the Google endpoint layer from day one, and you'll never have to do the migration I just did.

## Where this leaves the other clouds

AWS Bedrock hosts Anthropic and Meta and Amazon's own models, but not OpenAI. Azure hosts OpenAI and Meta, but not Anthropic or Gemini. Google is the only platform where you can route a single workload across all three leading labs without leaving the platform. For anyone building multi-model apps — and after this year, that's most of us — the choice of cloud is starting to look like the choice of model portfolio.

I don't think this means vendor lock-in gets worse; I think it means lock-in moves up a layer. You're no longer locked to a lab, you're locked to a routing platform. Given that the labs keep changing their pricing and their terms, I'd rather be locked to the platform that lets me swap models in four minutes than to any single one of them. That trade is worth making, and as of this month, Google is the only place you can make it.