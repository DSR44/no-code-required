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
lastmod: 2026-12-09
---
You can run OpenAI, Anthropic, and Gemini models on one Google Cloud bill now. No separate vendor accounts. No three invoices to reconcile in January, and no code changes beyond swapping an endpoint URL.

Google's Model Garden added the GPT 6 family — Astra, Sol, Luna — to a catalog that already carried Gemini, Claude, and more than 200 open models. That makes Google Cloud the only major platform where all three leading closed LLM families sit side by side, billed through a single Google Cloud Marketplace relationship. Microsoft still runs OpenAI's primary partnership, but it stopped being the only door into those models.

If you've been searching for how to use OpenAI models on Google Cloud, this is the part that matters: your existing Google Cloud commitment already unlocks them. Most solo builders scrolled past the announcement because it read like enterprise procurement news. I didn't. I spent 20 minutes mapping which of my current commitments already unlocked which models, and the answer changed two things about how I'll buy AI this year.

The deal itself is simple. OpenAI's models run entirely on Google's infrastructure, billed through the Marketplace. The interesting part is what Google built around it — dynamic routing between LLMs based on performance, latency, and cost. That's not hosting; that's routing. Which lab made your model matters less than which platform can send each task to the right one. This is the same consolidation pressure behind [Google's internal AI shake-up](/posts/google-ai-shakeup-solo-builders/) and the pricing pressure behind [what AI subscriptions are actually worth](/posts/ai-subscription-price-war-what-to-pay-for/) — and the $100/month [Google AI Ultra plan](/posts/google-ai-ultra-plan-100-dollars/) now has enterprise-grade backup for its positioning.

## How to use OpenAI models on Google Cloud (the actual steps)

Here's the part I wish someone had written a week ago. You don't need a new OpenAI account, and you don't touch api.openai.com.

1. Open the Google Cloud Console and enable the **Vertex AI API** on your project.
2. Go to **Model Garden** (Console → Vertex AI → Model Garden) and search for the GPT 6 family. Click through and accept the Marketplace terms — this is what ties billing to your existing Google Cloud account.
3. Deploy or enable the model. For most use cases, you'll use the pay-as-you-go endpoint rather than provisioning dedicated capacity; dedicated throughput only makes sense above roughly 50M tokens a month.
4. Call it. Swap your base URL from `api.openai.com` to the Vertex AI endpoint, keep your request shape, and authenticate with your Google Cloud credentials instead of an OpenAI key. The OpenAI SDK works if you point `base_url` at the Vertex endpoint and pass an access token.
5. Watch the first week of spend in the Billing console. Marketplace charges show up as line items, not as a separate invoice, which is the whole point.

One gotcha: model names differ. `gpt-6-luna` on OpenAI's API isn't necessarily the string Vertex expects. Check Model Garden's model card for the exact identifier before you hardcode anything.

## Anthropic and Gemini pricing on one invoice: what actually changes

Comparing Anthropic and Gemini pricing used to mean opening two billing dashboards, converting two currencies of "tokens" into something comparable, and guessing which committed-spend discount actually applied. Now both land in the same Google Cloud invoice, which sounds boring until you realize it means one committed use agreement can absorb both.

That's the real shift. If you've already committed to a certain Google Cloud spend, every Claude call and every Gemini call draws down the same bucket. You stop treating AI vendors as separate line items in your budget and start treating them as one pool of capacity you route work through.

The catch is that list prices still don't compare cleanly. Anthropic counts tokens differently than Google does for Gemini, and OpenAI's cached-input pricing changes the effective rate for anything with a long system prompt. So the honest comparison isn't "which is cheaper per million tokens" — it's "which is cheaper for *this* workload, after caching and routing."

Dynamic routing is what makes that answerable in practice. You set a policy — latency ceiling, cost ceiling, quality floor — and let the platform pick. I've been running a three-tier setup: Luna for classification and extraction, Gemini Flash for anything touching a long document, Claude for the writing tasks where tone matters. Same invoice, three vendors, one routing rule.

Two things I'd flag before you copy that. First, routing adds a hop, and for interactive apps that hop shows up in p95 latency. Second, if you're on a startup credit program, confirm the OpenAI models are covered — some credits apply to first-party Google models only.

If you're still paying three separate AI bills, the setup above takes about 20 minutes and removes an entire category of admin work from your month. That's the trade.