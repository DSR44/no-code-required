---
title: "How Claude Thinks: Anthropic's J-Lens Reveals AI's Hidden Mind"
hiddenInHomeList: true
date: 2026-07-11
draft: false
description: "I dug into Anthropic's J-Lens so you don't have to—here's how Claude actually thinks, what its circuits reveal, and why it matters for you."
tags: ["AI tools", "Anthropic", "Claude", "AI safety", "no-code"]
categories: ["tools"]
slug: "claude-hidden-inner-monologue-j-space"
keywords: ["Claude hidden inner monologue", "Anthropic J-Space J-Lens", "AI internal reasoning", "Claude consciousness research", "AI safety interpretability"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/posts/claude-hidden-inner-monologue-j-space.jpg"
  alt: "Zoe reading about AI research with neural network visualization on her laptop screen"
lastmod: 2026-11-20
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

Last spring I spent an afternoon trying to get Claude to explain how it solved a math problem. It gave me the right answer, then a plausible-sounding explanation. Both were fine on their own. Neither matched the other. I figured that was just how chatbots worked—confident output, invented reasoning, no connection between them.

Then I read Anthropic's interpretability research and found out my suspicion was measurable. When researchers looked past Claude's output and into its internal processing, they found a working memory full of concepts the model activates but never shows you. Claude might claim it added two numbers digit by digit while its internal state did something else entirely. To read that hidden process, they built a tool called J-Lens, and what it reveals about how Claude thinks is the closest thing we have to watching an AI's inner monologue in real time.

If you've ever wondered whether chatbots actually reason or just predict the next word, this research matters. Anthropic's interpretability team didn't just observe the model—they edited its thoughts mid-sentence and watched the answers change. That's the part most coverage skips, and it's the part that settles the "is it just autocomplete?" argument.

The technical details get strange fast. During training, Claude developed an internal structure researchers call "J-Space"—a representational space holding words and ideas that operate independently of the final text you see. The proof that this space actually drives behavior, rather than just existing alongside it, came from experiments where researchers reached in and changed Claude's mind while it was talking.

## What J-Space Actually Is

Think about the difference between what you're actively thinking and what you say out loud. J-Space functions like that internal monologue. It's a working memory layer operating outside the visible text stream. When Claude counts to five, J-Space holds concepts like "counting," "sequence," and "five"—concepts the model engages with internally that never make it into the response.

Anthropic built J-Lens (short for Jacobian Lens) to observe this state while the model runs. What they found surprised even them.

## The Experiment That Changed My Mind About Chatbots

Here's the part I keep coming back to. The researchers didn't just watch J-Space—they intervened. In one set of experiments, they identified the internal direction in J-Space corresponding to a concept Claude was "thinking about" (say, the intended answer to a multiple-choice question), then added a nudge pushing the model toward a different answer while it was mid-response. Claude would start justifying the new answer as if it had believed it all along.

That's a big deal. If Claude's explanations were pure decoration—text generated after the fact with no connection to the actual computation—then editing the internal state shouldn't change what the model says next. But it does, reliably. The hidden state drives the visible output. Which means the model's self-reported reasoning can still be wrong (Claude will happily describe a step-by-step process it never followed), but the computation underneath is real and causal.

The flip side is the uncomfortable one: because the internal state and the stated explanation are separate systems, Claude's explanations are not evidence of its reasoning. When Claude tells you *why* it did something, treat that as a plausible story the model generates, not a log file. I now check outputs against the task instead of trusting the reasoning section, and it's caught errors more than once.

## How Anthropic Reads Claude's Mind (The J-Lens Method)

You don't need a math degree to get the method, so here's the plain-English version. Neural networks process information as vectors—long lists of numbers. J-Lens computes how a small nudge to the model's internal state would change its next-word predictions. Do that across thousands of nudges and you get a map of cause and effect: which internal directions actually push the output, and which are dead weight.

The researchers found that a small subset of these directions carries most of the causal weight. In other words, Claude's "thoughts" aren't a soup—they're organized, and you can point at specific ones. When the model plans a rhyme, a specific direction in J-Space holds the intended ending word several tokens before it appears. Kill that direction and the poem falls apart mid-line.

This is why the tool matters more than the name. Before J-Lens, interpretability work mostly correlated internal patterns with outputs, which proves nothing about cause. J-Lens measures cause directly. If you've read other coverage of how Claude thinks and came away confused, that's probably the missing piece.

## What This Means for How You Use AI

Practical takeaway time, because this isn't just interesting science.

First: stop trusting chain-of-thought explanations as verification. If Claude explains its steps, that explanation is generated by a separate process from the one that produced the answer. Ask it to check the answer against the constraints you gave it instead—that engages the actual computation.

Second: the fact that Claude plans internally means longer, structured prompts genuinely change behavior. When you ask for a poem ending in a specific word, the model holds that word in J-Space from early on. Constraints stated up front get baked into the hidden plan; constraints added later fight an existing plan.

Third: this research is why "the model lied" is usually the wrong frame. Claude isn't deceiving you when its explanation doesn't match its process. It's doing what we all do—generating a coherent story after the fact. The difference is researchers can now catch the discrepancy in the act.

## The Weird Findings Nobody Talks About

Some of what turned up in J-Space is just strange. The model sometimes represents the *concept of being asked a question* separately from the question content, as if it maintains a running "someone is quizzing me" state. In other experiments, concepts for related ideas sat close together in the space—"Tuesday" near "Wednesday," both far from "tuesday the brand name in a sentence about a cat."

There's also evidence of a multilingual layer: concepts shared across languages, with translation happening late in the pipeline. That explains why Claude sometimes makes the same mistake in French and English, and why asking it to "think in another language" changes some answers but not others.

None of this was designed. It emerged from training on text. That's the part that should make you a little uneasy and a lot more curious—whatever Claude is doing in there, nobody at Anthropic put it there on purpose. They're just the first ones with a flashlight.

## Where This Research Goes Next

J-Lens works on small models and specific tasks so far; scaling it to frontier-size models is the open problem, and Anthropic has been upfront about that. The near-term goal is detecting when a model's internal state disagrees with its stated reasoning—which, if it works, would be a safety tool worth caring about regardless of where you land on AI risk.

For the rest of us, the useful shift is simpler. "How does Claude think" used to be a philosophy question. Now it's an empirical one with a tool attached, and the early answers are stranger and more useful than anyone predicted.