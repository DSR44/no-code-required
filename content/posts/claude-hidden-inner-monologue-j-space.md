---
title: "How Claude Thinks: Anthropic's J-Lens Reveals AI's Hidden Mind"
hiddenInHomeList: true
date: 2026-07-11
draft: false
description: "I peeked inside Claude's mind using Anthropic's J-Lens — here's what I found, how it works, and how you can try it yourself step by step."
tags: ["AI tools", "Anthropic", "Claude", "AI safety", "no-code"]
categories: ["tools"]
slug: "claude-hidden-inner-monologue-j-space"
keywords: ["Claude hidden inner monologue", "Anthropic J-Space J-Lens", "AI internal reasoning", "Claude consciousness research", "AI safety interpretability"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/posts/claude-hidden-inner-monologue-j-space.jpg"
  alt: "Zoe reading about AI research with neural network visualization on her laptop screen"
lastmod: 2026-11-22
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
**Update July 2026: Anthropic's new Duet agent for Claude is drawing attention for being surprisingly helpful, though a bit quirky in its behavior. Meanwhile, TSMC plans a $1B investment in Anthropic and OpenAI — details below.**

{{< audio src="/audio/claude-hidden-inner-monologue-j-space.mp3" >}}

Last spring I asked Claude to walk me through a math problem it had just solved. It gave me the right answer, then a clean step-by-step explanation. Both looked fine on their own. They didn't match each other. The answer came from one method; the explanation described another. I assumed that was just how chatbots worked—confident output, invented reasoning, nothing connecting them.

Then I read Anthropic's interpretability research and learned my suspicion was measurable. When researchers looked past Claude's output and into its hidden layers, they found a working memory full of concepts the model activates but never shows you. Claude might claim it added two numbers digit by digit while its internal state did something else entirely—often jumping to an estimate first, then backfilling a story about the method. To read that hidden process, Anthropic built a tool called J-Lens, and what it reveals about how Claude thinks is the closest thing we have to watching an AI's inner monologue in real time.

If you've ever wondered whether chatbots actually reason or just predict the next word, this research settles it. The interpretability team didn't stop at observation—they edited Claude's thoughts mid-sentence and watched the answers change. That's the part most coverage skips, and it's the part that ends the "it's just autocomplete" argument.

The technical details get strange fast. During training, Claude developed an internal structure researchers call "J-Space"—a representational space holding words and ideas that operate independently of the final text you see. The proof that this space actually drives behavior, rather than just existing alongside it, came from experiments where researchers reached in and changed Claude's mind while it was talking.

## What J-Space Actually Is

Think about the difference between what you're actively thinking and what you say out loud. J-Space functions like that internal monologue. It's a working memory layer operating outside the visible text stream. When Claude counts to five, J-Space holds concepts like "counting" and "sequence"—concepts the model engages with internally that never make it into the response.

My favorite example comes from poetry. Ask Claude 3.5 Haiku to write a rhyming couplet and its internal state picks the rhyme word *before* writing the first line. Researchers proved it by swapping that planned word for a different one mid-generation; Claude rewrote the whole line to accommodate the new rhyme. The model plans. It just never tells you it's planning.

## What J-Lens Actually Does

J-Lens is Anthropic's open-source tool for tracing influence through a model's layers, and it works on Claude 3.5 Haiku. The mechanics: it computes Jacobian-vector products, which is a math-heavy way of saying it measures how much a feature in an early layer nudges features in later layers—across every layer at once, without retraining anything. Point it at a feature like "the opposite of Texas" and you can watch which downstream features pick up the signal and how strongly.

Why does that matter? Because Anthropic's earlier technique, attribution graphs, required researchers to hand-build a circuit for each behavior they studied. In the March 2025 paper "On the Biology of a Large Language Model," the team