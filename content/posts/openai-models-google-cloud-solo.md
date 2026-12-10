---
title: "Access OpenAI, Anthropic & Gemini Models on One Cloud Bill | NCR"
date: 2026-10-31
draft: false
description: "Here's how I access OpenAI, Anthropic, and Gemini models on a single cloud bill—no separate accounts, no juggling invoices. My step-by-step setup, explained simply."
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
lastmod: 2026-12-10
---
I run OpenAI, Anthropic, and Gemini models out of one Google Cloud project now. One invoice, one set of credentials, one spend dashboard I actually check. The switch took me about twenty minutes and the only code I changed was the base URL in my client config.

Three vendors used to mean three accounts, three billing cycles, and three sets of rate limits to babysit. If you've gone looking for how to use OpenAI models on Google Cloud, the answer lives in Model Garden, and it's less dramatic than the launch post made it sound. No procurement committee. No new contract to sign.

Google's Model Garden added the GPT 6 family — Astra, Sol, Luna — to a catalog that already carried Gemini, Claude, and more than 200 open models. Google Cloud is now the only major platform where all three leading closed LLM families sit side by side, billed through a single Marketplace relationship. Microsoft still holds OpenAI's primary partnership. It just isn't the only door anymore.

Most solo builders scrolled past the announcement because it read like enterprise procurement news. I didn't, mostly because I was annoyed at reconciling four AI invoices that month. Twenty minutes of mapping which of my existing commitments already unlocked which models changed two things about how I'll buy AI this year.

The deal itself is simple. OpenAI's models run on Google's infrastructure, billed through the Marketplace. What Google built around it is the more interesting piece — dynamic routing between LLMs based on performance, latency, and cost. That's routing, not hosting. Which lab trained your model matters less than which platform can send each task to the cheapest one that still clears your quality bar. Same consolidation pressure behind [Google's internal AI shake-up](/posts/google-ai-shakeup-solo-builders/), same pricing squeeze behind [what AI subscriptions are actually worth](/posts/ai-subscription-price-war-what-to-pay-for/), and the $100/month [Google AI Ultra plan](/posts/google-ai-ultra-plan-100-dollars/) now has enterprise-grade backup for its positioning.

## How to use OpenAI models on Google Cloud (the actual steps)

The part I wish someone had written a week before I figured it out. You don't need an OpenAI account, and you never touch api.openai.com.

1. Open the Google Cloud Console and enable the **Vertex AI API** on your project.
2. Go to **Model Garden** (Console → Vertex AI → Model Garden), search the GPT 6 family, and accept the Marketplace terms. That click is what ties billing to your existing Google Cloud account.
3. Enable the model. For most workloads you want the pay-as-you-go endpoint; provisioned throughput only earns its keep once you're pushing tens of millions of tokens a day and your latency graph looks like a seismograph.
4. Authenticate with your Google credentials instead of an OpenAI API key. If you're on the Python SDK, point `base_url` at the Vertex endpoint and let Application Default Credentials handle the rest.
5. Log a `model` field on every request from day one. You'll want that column when you start comparing spend per task across the three families.

## What consolidation costs you, and when to skip it

Menlo Ventures' 2024 enterprise LLM survey put OpenAI at roughly 34% of enterprise API spend, Anthropic near 18%, and Google around 12% — and most of those companies were already running more than one provider. Fragmentation is the norm. One bill is the cleanup.

Run the math before you commit, though, because the savings aren't automatic. Marketplace drawdown is the real win: if you already have a Google Cloud commitment, model spend can count against money you've pledged rather than sitting on a fresh card. That's a discount only if you were going to spend the committed amount anyway.