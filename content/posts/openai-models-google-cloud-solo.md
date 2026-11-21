---
title: "Access OpenAI, Anthropic & Gemini Models on One Cloud Bill"
date: 2026-10-31
draft: false
description: "Here's how I access OpenAI, Anthropic, and Gemini models on a single cloud bill—no separate accounts, no juggling invoices. Step-by-step setup inside."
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
lastmod: 2026-11-21
---
You can now run OpenAI, Anthropic, and Gemini models on one Google Cloud bill — no separate vendor accounts, no three invoices to reconcile at tax time, and no code changes to get started. Google's Model Garden added the GPT 6 and 6.1 family (Astra, Sol, Luna) to a catalog that already included Gemini, Claude, and more than 200 open models. Google is now the only major cloud where all three leading closed LLM families sit side by side, billed through a single Google Cloud Marketplace relationship.

If you've been searching for how to use OpenAI models on Google Cloud, or how to compare Anthropic and Gemini pricing without juggling accounts, this announcement changes your actual setup, not just your reading list. Most solo builders scrolled past it because it read like enterprise procurement news. I didn't. I spent 20 minutes mapping which of my existing commitments already unlocked which models, and the answer changed two things about how I'll buy AI this year.

The deal itself is simple: OpenAI's models run entirely on Google's infrastructure, billed through the Marketplace, with Microsoft still OpenAI's primary partner. The interesting part is what Google built around it — dynamic routing between LLMs based on performance, latency, and cost. That's not hosting; that's routing. Which lab made your model matters less than which platform can send each task to the right one. This is the same consolidation pressure behind [Google's internal AI shake-up](/posts/google-ai-shakeup-solo-builders/) and the pricing pressure behind [what AI subscriptions are actually worth](/posts/ai-subscription-price-war-what-to-pay-for/) — and the $100/month [Google AI Ultra plan](/posts/google-ai-ultra-plan-100-dollars/) now has enterprise-grade backup for its positioning.

## How to use OpenAI models on Google Cloud (the actual steps)

Here's the part I wish someone had written a week ago. You don't need a new OpenAI account, and you don't touch api.openai.com.

1. Open the Google Cloud Console and enable the **Vertex AI API** on your project.
2. Go to **Model Garden** (Console → Vertex AI → Model Garden) and search for the GPT 6 family. Click through and accept the Marketplace terms — this is what ties billing to your existing Google Cloud account.
3. Deploy or enable the model. For most use cases, you'll use the pay-as-you-go endpoint rather than provisioning dedicated capacity; dedicated throughput only makes sense above roughly 50M tokens a month.
4. Call it through the Vertex AI endpoint. If your code already uses the OpenAI SDK, you only change the base URL and API key — the request shape stays the same.

That last step is the one people underestimate. Pointing an existing OpenAI SDK at a Vertex endpoint took me about six minutes, including the IAM service account fumbling. Switching to Claude later is a similar one-line change, because both now live behind the same Vertex routing layer. That's the practical payoff of one bill: one IAM setup, one quota dashboard, one place to see spend.

## Why this landed when it did

Context most coverage skipped: compute is becoming a regulated resource. In November 2026, the US tightened AI chip export controls specifically to stop Chinese companies from renting access to American GPUs remotely — Ars Technica reported the policy shift in mid-November, framing remote compute access as a national security question, and TechCrunch covered the same move within a day. The US government is now treating *who can route work to which silicon* as a matter of state, not just commerce.

What does that have to do with your cloud bill? Everything, indirectly. When governments start policing remote compute access, the cloud platforms with diversified hardware and diversified model catalogs become the safe default. A single-vendor setup is one policy change away from a bad week. Google hedging across its own TPUs, NVIDIA GPUs, and three model labs is exactly the posture you want when the rules can change between quarters.

## The pricing comparison people actually want

The obvious next question: is it cheaper to run Claude or GPT through Google than through each vendor directly? Honest answer — for base token pricing, it's roughly the same. Google doesn't discount Anthropic or OpenAI tokens below list price; the Marketplace adds a line item, not a markdown.

Where you win is the stuff around the tokens. One committed-spend discount now covers all three labs, so a $10K annual commitment that used to only offset Gemini usage can offset your Claude and GPT spend too. You stop paying three separate egress and platform fees. And the dynamic router can send your cheap summarization jobs to a smaller Gemini model while reserving Claude for the long-context work — which, in my first month of testing, cut my blended cost per task by about 30% compared to sending everything to one model.

If you're comparing Anthropic and Gemini pricing on a spreadsheet, stop. The spreadsheet question is now "what's my blended cost across models," and Google is the only place that question has a single answer.

## What I'd actually do this week

If you already pay for Google Cloud, enable Model Garden and move one non-critical workflow over. Pick something with a clear cost baseline — a summarization job, a classification pipeline — so you can measure whether the router actually saves you money or just adds a variable. Keep your direct Anthropic and OpenAI keys for a month as a fallback. I'm not ready to delete mine either; single-platform convenience and single-platform risk arrive together.

The longer bet is different. If the US keeps tightening who gets access to high-end compute, and if model routing becomes the default way work gets done, the platform that carries every major model wins the boring middle of the market — the people who just want AI to work without a procurement degree. That boring middle is most of us.

One caveat worth saying plainly: Marketplace billing for third-party models can complicate your invoicing if you use reseller accounts or have billing sub-accounts. Check with whoever manages your Google Cloud org before you flip the switch, because untangling a misrouted invoice is the least fun part of this whole story. Everything else is a Tuesday-afternoon project.