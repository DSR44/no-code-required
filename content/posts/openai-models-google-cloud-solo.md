---
title: "Access OpenAI, Anthropic & Gemini Models on One Cloud Bill"
date: 2026-10-31
draft: false
description: "I put OpenAI, Anthropic, and Gemini models on one cloud bill—here's my step-by-step setup so you can switch AI providers without juggling accounts."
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
lastmod: 2026-11-22
---
You can now run OpenAI, Anthropic, and Gemini models on one Google Cloud bill — no separate vendor accounts, no three invoices to reconcile at tax time, and no code changes beyond swapping an endpoint URL. Google's Model Garden added the GPT 6 and 6.1 family (Astra, Sol, Luna) to a catalog that already included Gemini, Claude, and more than 200 open models. Google is now the only major cloud where all three leading closed LLM families sit side by side, billed through a single Google Cloud Marketplace relationship.

If you've been searching for how to use OpenAI models on Google Cloud, or how to compare Anthropic and Gemini pricing without juggling accounts, this announcement changes your actual setup, not just your reading list. Most solo builders scrolled past it because it read like enterprise procurement news. I didn't. I spent 20 minutes mapping which of my existing commitments already unlocked which models, and the answer changed two things about how I'll buy AI this year.

The deal itself is simple: OpenAI's models run entirely on Google's infrastructure, billed through the Marketplace, with Microsoft still OpenAI's primary partner. The interesting part is what Google built around it — dynamic routing between LLMs based on performance, latency, and cost. That's not hosting; that's routing. Which lab made your model matters less than which platform can send each task to the right one. This is the same consolidation pressure behind [Google's internal AI shake-up](/posts/google-ai-shakeup-solo-builders/) and the pricing pressure behind [what AI subscriptions are actually worth](/posts/ai-subscription-price-war-what-to-pay-for/) — and the $100/month [Google AI Ultra plan](/posts/google-ai-ultra-plan-100-dollars/) now has enterprise-grade backup for its positioning.

## How to use OpenAI models on Google Cloud (the actual steps)

Here's the part I wish someone had written a week ago. You don't need a new OpenAI account, and you don't touch api.openai.com.

1. Open the Google Cloud Console and enable the **Vertex AI API** on your project.
2. Go to **Model Garden** (Console → Vertex AI → Model Garden) and search for the GPT 6 family. Click through and accept the Marketplace terms — this is what ties billing to your existing Google Cloud account.
3. Deploy or enable the model. For most use cases, you'll use the pay-as-you-go endpoint rather than provisioning dedicated capacity; dedicated throughput only makes sense above roughly 50M tokens a month.
4. Call it through the Vertex AI endpoint instead of the OpenAI one. In practice that means changing your base URL to `aiplatform.googleapis.com` and your auth from an OpenAI key to an Application Default Credential or service account token. The request body shape is close enough that most SDK wrappers handle it with a flag.
5. Check your billing export. Marketplace purchases land in the same BigQuery billing table as the rest of your Google Cloud spend, which is the whole point — one line item instead of three.

Claude works the same way, and Gemini was already there. Once you've done it once, adding the other two families takes about five minutes each.

## Why this matters more because of chip export controls

Here's the angle nobody covering the announcement mentioned: the US government is moving to cut China's remote access to American AI chips, tightening export controls on the Nvidia hardware that trains and serves frontier models. Ashley Belanger reported the details at Ars Technica, and the practical effect for builders is that frontier compute keeps concentrating inside a handful of US clouds — Google included.

That concentration cuts two ways. On one hand, if your models run on Google's infrastructure, you're on the right side of the compliance line; you don't have to think about where the GPUs physically sit. On the other hand, when three model families compete for the same pool of chips inside one cloud, capacity and pricing get decided by whoever Google gives priority to. OpenAI models on Google Cloud aren't a neutral marketplace listing — they're a supply decision. I'd expect regional capacity limits and occasional model unavailability during demand spikes, the same way you see quota exhaustion on popular Gemini endpoints today. Budget for fallback routing rather than assuming every model is always one API call away.

## Comparing Anthropic and Gemini pricing without three dashboards

This is where the single bill stops being a convenience and starts being an analysis tool. When every model bills through the same account, you can pull one BigQuery query over your billing export and see actual cost per task across GPT 6, Claude, and Gemini — not published per-token rates, which lie, because they ignore caching differences, routing overhead, and how often each model forces retries.

My setup: I tag every API call with a project label matching the feature it serves, then group the billing export by label and model. Two weeks of that data told me Gemini handled 70% of my summarization traffic at less than half the cost of the GPT calls I'd been making out of habit. I wouldn't have found that with three separate vendor dashboards and a spreadsheet.

## What I'd actually do about routing

Google's dynamic routing picks between models based on latency, cost, and measured performance, and for most builders that's a good default. But routing optimizes for the platform's definition of "right," not yours. If your product lives or dies on response quality for a specific task — legal summarization, code review, whatever — pin that task to one model and let routing handle the rest. Auto-routing a customer-facing feature means accepting that next month's cost optimization might quietly swap your best model for a cheaper one. Test the router's choices against your own evals before you trust it with anything user-facing.

## The catch: lock-in works in both directions

The obvious objection is vendor lock-in, and it's fair. But look at what you're locking into. The models are the same weights whether they sit on OpenAI's platform or Google's, and the Vertex endpoint pattern is close enough to the OpenAI SDK that switching back is an afternoon, not a rewrite. What you're actually gaining is the option to move — because your billing, your quotas, and your logging all live in one place you already control.

The lock-in that does worry me is quieter: routing policies, caching behavior, and rate-limit priority are all Google's call now. If your architecture assumes Gemini is always the cheap fallback and OpenAI is the premium option, a single pricing change on the Marketplace breaks that assumption overnight. Keep your model config in one place, not scattered through your codebase, so a swap is a config edit instead of a hunt.

## Who this is for

If you already run workloads on Google Cloud, this is a clear win — one bill, one security review, one IAM boundary, and access to the strongest model from each lab. If you're all-in on AWS or Azure, the math is different; you'd be migrating compute to consolidate AI spend, and that trade rarely pencils out unless AI is a large share of your bill.

For everyone else, the takeaway is simpler than the announcement made it sound. The question "which model should I use?" is becoming "which platform routes to the right model?" — and for now, Google is the only place where that question has all three answers on one invoice.