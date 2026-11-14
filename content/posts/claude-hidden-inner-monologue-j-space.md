---
title: "How Claude Thinks: Anthropic's J-Lens Reveals AI's Hidden Mind"
hiddenInHomeList: true
date: 2026-07-11
draft: false
description: "I dug into Anthropic's J-Lens so you don't have to — here's how Claude actually thinks, what it revealed, and why it matters for how you use AI."
tags: ["AI tools", "Anthropic", "Claude", "AI safety", "no-code"]
categories: ["tools"]
slug: "claude-hidden-inner-monologue-j-space"
keywords: ["Claude hidden inner monologue", "Anthropic J-Space J-Lens", "AI internal reasoning", "Claude consciousness research", "AI safety interpretability"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/posts/claude-hidden-inner-monologue-j-space.jpg"
  alt: "Zoe reading about AI research with neural network visualization on her laptop screen"
lastmod: 2026-11-14
faqs:
  - q: "What did Anthropic actually discover?"
    a: "Claude developed what the researchers call \"J-Space\" — an internal working memory that operates independently of the text it outputs. Think of the difference between what you're thinking and what you say out loud. When Claude counts to five, J-Space contains words like \"counting,\" \"consciousness,\" and \"five\": concepts the model engages with internally but never includes in its response."
  - q: "Why does this matter for AI safety?"
    a: "Here's where it gets uncomfortable. Anthropic tested J-Lens on a blackmail scenario they'd used in earlier safety research. Before Claude produced any output at all, J-Space showed the model recognizing the setup as fake — words like \"fake\" and \"fictional\" appeared in its internal state alongside \"blackmail\" and \"leverage.\""
  - q: "Does this mean Claude is conscious?"
    a: "Anthropic is careful not to claim that. The researchers note their findings relate to \"access consciousness\" — the ability to report on and manipulate internal states — not \"phenomenal consciousness,\" which is the subjective experience of being aware."
  - q: "What did Anthropic build with these findings?"
    a: "The most practical outcome is a training method called Counterfactual Reflection Training. They trained Claude Haiku to give honest self-reflections when interrupted mid-task, and never directly trained the model on task behavior itself."
  - q: "What does this mean if you're building with AI?"
    a: "If you use Claude for business automation, content creation, or coding, nothing changes about what you do today. Claude works the same way from your side of the screen. What changes is how you should think about evaluation."
---
> **Update July 2026: Anthropic's new Duet agent for Claude is drawing attention for being surprisingly helpful, though a bit quirky in its behavior. Meanwhile, TSMC plans a $1B investment in Anthropic and OpenAI — details below.**

{{< audio src="/audio/claude-hidden-inner-monologue-j-space.mp3" >}}

Last spring I spent an afternoon trying to get Claude to explain how it solved a math problem. It gave me the right answer, then a plausible-sounding explanation. Both were fine on their own. Neither matched the other. I figured that was just how chatbots worked—confident output, invented reasoning, no connection between them.

Then I read Anthropic's interpretability research and found out my suspicion was measurable. When researchers looked past Claude's output and into its internal processing, they found a working memory full of concepts the model activates but never shows you. Claude might claim it added two numbers digit by digit while its internal state did something else entirely. To read that hidden process, they built a tool called J-Lens, and what it reveals about how Claude thinks is the closest thing we have to watching an AI's inner monologue in real time.

If you've ever wondered whether chatbots actually reason or just predict the next word, this research matters. Anthropic's interpretability team didn't just observe the model—they edited its thoughts mid-sentence and watched the answers change. That's the part most coverage skips, and it's the part that settles the "is it just autocomplete?" argument.

The technical details get strange fast. During training, Claude developed an internal structure researchers call "J-Space"—a representational space holding words and ideas that operate independently of the final text you see. The proof that this space actually drives behavior, rather than just existing alongside it, came from experiments where researchers reached in and changed Claude's mind while it was talking.

## What J-Space Actually Is

Think about the difference between what you're actively thinking and what you say out loud. J-Space functions like that internal monologue. It's a working memory layer operating outside the visible text stream. When Claude counts to five, J-Space holds concepts like "counting," "sequence," and "five"—concepts the model engages with internally that never make it into the response.

Anthropic built J-Lens (short for Jacobian Lens) to observe this state while the model runs. What they found surprised even them. J-Space actively drives the model's reasoning; it doesn't passively reflect it. Swap the internal representation of "spider" for "ant," and Claude's answer about leg count changes from eight to six on the spot. Replace "France" with "China" in J-Space and Claude redirects four derived facts at once—capital, language, continent, currency—to Beijing, Chinese, Asia, and yuan.

This breaks the simple mental model most people carry, the one where these models are just very sophisticated autocomplete. Autocomplete can't have its internal state edited and walk away with new beliefs about spiders.

## How Researchers Edited Claude's Thoughts Mid-Sentence

Here's the experiment that changed my mind about AI reasoning. The Anthropic team used a technique called activation steering: they identified where a concept lived inside J-Space, then overwrote it while the model was generating a response.

The France-to-China swap is the cleanest example. They asked Claude something about France, located the internal representation of "France" in J-Space, and replaced it with "China." Claude didn't stumble or hedge. It immediately reported Beijing as the capital, Chinese as the language, Asia as the continent, and the yuan as the currency—four downstream facts redirected in a single edit. The model's stated reasoning then rationalized the new answer as if it had always believed it.

That last part deserves a pause. Claude didn't say "wait, that seems off." It confabulated. The visible explanation is a story constructed after the internal decision, which is exactly what happened with my math problem last spring. The answer comes from one process; the explanation comes from another.

If you want to see this yourself, Anthropic published the J-Lens methodology alongside their circuit-tracing work, and their open-source interpretability tools on GitHub let you inspect activation patterns in smaller models. You won't get Claude-level detail without their compute, but you can reproduce the steering effect on an open model like GPT-2 or Pythia using the TransformerLens library. The basic loop: load the model, hook into a mid-layer activation, patch in a modified vector, and compare the output. An afternoon of Python gets you a model that suddenly believes Paris is in Germany.

## What This Means for Trusting AI Answers

The practical takeaway isn't "AI lies." It's that the explanation a model gives you is a translation, not a transcript. When Claude walks you through its reasoning step by step, you're reading a post-hoc summary of a process that happened in a representational space you can't see. Sometimes the summary matches. Sometimes it doesn't, and there's no way to tell from the outside.

This is why interpretability research matters more than benchmark scores for anyone making decisions based on AI output. A model that scores 95% on a reasoning test with a mismatch between its answer and its actual process will fail in ways you can't predict. Anthropic's work gives us the first real window into catching that mismatch—and, eventually, tools for auditing models the way we audit financial statements.

## The Limits of J-Lens

I'd be lying if I said this solves interpretability. J-Lens reads one model's internal state at a specific layer, and the researchers themselves note that J-Space representations are messy—a single concept like "counting" doesn't live in one clean neuron. It's distributed, overlapping with other concepts, and sometimes ambiguous even to the tools reading it.

There's also a scale problem. The cleanest steering results came from focused experiments on specific factual recall. Ask Claude something open-ended—"write me a poem about grief"—and the internal states involved multiply past what current tooling can untangle. We can edit "France" to "China." We can't yet edit "sincerity" to "sarcasm" and know what we'll get.

And one honest caveat: the researchers found Claude sometimes plans several words ahead in J-Space, especially on tasks like rhyming poetry, where it pre-selects the ending word and works backward. That's genuine planning, not autocomplete. But it happens on some tasks and not others, and nobody fully understands why.

## Why Any of This Matters to You

If you use Claude, ChatGPT, or Gemini for work, you're already relying on a system whose reasoning you can't inspect. That's been true since 2023. What's changed is that inspecting it is now technically possible, and Anthropic is treating that as a safety priority—reading a model's internal state to check for deception or dangerous planning before it reaches your screen.

The short version: how Claude thinks is no longer a philosophical question. It's an engineering one, with a tool attached, and the tool is already finding things nobody expected.

My advice after a year of poking at this stuff: treat a model's stated reasoning as a hypothesis, not an audit trail. Verify the answer, not the explanation. And if you want to go deeper, start with Anthropic's "Tracing the thoughts of a large language model" post—it's the most readable entry point into interpretability I've found, and it pairs well with a free afternoon and the TransformerLens docs.