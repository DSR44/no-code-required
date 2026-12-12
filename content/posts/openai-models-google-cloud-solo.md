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
lastmod: 2026-12-12
---
I run OpenAI, Anthropic, and Gemini models out of a single Google Cloud project. One invoice, one set of credentials, one spend dashboard I actually open on Monday mornings. Switching over took about twenty minutes, and the only line of code I touched was the base URL in my client config.

If you've gone looking for how to use OpenAI models on Google Cloud, the answer lives in Vertex AI Model Garden, and it's quieter than the launch post made it sound. No procurement committee. No new contract. No third API key to rotate.

Three vendors used to mean three accounts, three billing cycles, and three sets of rate limits to babysit. That's the part nobody warns you about. You don't feel the overhead until you're reconciling four AI invoices at 11pm and none of them match your usage logs.

Google's Model Garden now carries OpenAI's GPT family next to Gemini, Claude, and more than 200 open-weight models. Google Cloud is the only major platform where all three leading closed LLM families sit side by side, billed through a single Marketplace relationship. Microsoft still holds OpenAI's primary partnership. It just isn't the only door anymore.

## What the single bill actually buys you

The deal is straightforward: OpenAI's models run on Google's infrastructure and bill through the Marketplace. Google announced the OpenAI integration at Cloud Next in April 2025 and shipped it in preview, which means it arrived without a press cycle most solo builders noticed. Claude has been on Vertex AI since 2023, so Anthropic was already there when I moved.

What Google built around the models is the more interesting piece — dynamic routing between LLMs based on performance, latency, and cost. You define a policy, and Vertex picks the model. That's routing. Which lab trained the weights stops mattering at the request level.

The practical upside is billing. Every model call lands under one service line in Billing → Reports, and you can label requests by model so your cost-per-feature chart finally means something. I stopped guessing which vendor ate my margin.

## The setup, step by step

Here's the sequence I ran, in order.

1. Open the Google Cloud console and go to **Vertex AI → Model Garden**.
2. Filter by provider. Enable the OpenAI, Anthropic, and Gemini models you want — each one has a terms checkbox.
3. Make sure your service account has the **Vertex AI User** role. That's the permission that trips most people up.
4. Pull a token with `gcloud auth print-access-token`, or use Application Default Credentials if you're running on Cloud Run.
5. Point your client at the Vertex endpoint. For OpenAI-compatible SDKs, swap `base_url` to the Vertex OpenAI-compatible endpoint. For Anthropic, use the `AnthropicVertex` client class instead of the standard one.
6. Set quotas per model in **IAM & Admin → Quotas**. Default limits are conservative.

Two things to know before you commit. Not every model exists in every region, so pin your project to `us-central1` or `europe-west4` if you want the widest selection. And first-party features sometimes land on the vendor's own API weeks before they show up on Vertex — prompt caching behavior and beta tool-calling are the usual laggards.

The switch paid for itself in the first month, mostly because I stopped paying three separate minimum commitments. If you're running more than one model family in production, the math gets obvious fast.