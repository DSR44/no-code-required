---
title: "How to Get Better AI Agent Results With the Right Harness | NCR"
date: 2026-11-07
draft: false
description: "Discover how the right AI agent harness took a 30%-scoring model to 100% on ARC-AGI-3 — no code required. Evidence-based tactics to boost your agent results."
tags: ["AI tools", "AI agents", "no-code", "automation"]
categories: ["tools"]
slug: "ai-agent-harness-beats-model"
keywords: ["AI agent harness", "AI agent results", "agent harness vs model", "supervisor agent"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/posts/ai-agent-harness-beats-model.jpg"
  alt: "Person at a laptop watching an automation workflow run across two monitors, warm editorial photo"
faqs:
  - q: "What I actually did"
    a: "I read Nvidia's AVO research writeup, their interview with TechCrunch, OpenAI's own harness-tweaking experiment, and Databricks' cost research on coding agents. Here's the picture in plain terms."
  - q: "Do this yourself"
    a: "You don't need Nvidia's research lab to use harness thinking. Here's what it changes for a non-coder running agents today:"
  - q: "Who should skip this"
    a: "Skip harness obsessing if you're a chat-only user — none of this applies to asking questions and getting answers. Skip it if you haven't automated anything yet; pick your first workflow before optimizing its wrapper. And skip it if you were hoping to just subscribe to whatever scores 100% — the whole point of this research is that no leaderboard score survives contact with a different harness."
---

{{< audio src="/audio/ai-agent-harness-beats-model.mp3" >}}

Same AI model, two setups: alone it scores 30% on a hard agent benchmark. Wrapped in a better harness — memory management, tools, and a "supervisor" that nudges it when it drifts — the same model scores 100%. Nvidia published that result last week, and it quietly rewrites what you should be shopping for. The brain matters less than everything wrapped around it.

That flips how you should evaluate agent tools, and it connects to what I wrote about [surviving when your AI model gets pulled or deprecated](/posts/ai-model-resilience-solo-builders/) — if the wrapper does the heavy lifting, you're less hostage to any single model's mood swings. It also lines up with the transparency rules coming from [the EU AI Act](/posts/eu-ai-act-transparency-solo-builders/): the stack around the model is where your control actually lives.

## What I actually did

I read Nvidia's [AVO research writeup](https://developer.nvidia.com/blog/nvidia-avo-reaches-100-on-arc-agi-3-demonstrating-a-frontier-level-general-purpose-architecture-for-long-horizon-autonomous-agents/), their interview with TechCrunch, [OpenAI's own harness-tweaking experiment](https://openai.com/index/how-two-settings-tripled-our-arc-agi-3-scores/), and Databricks' cost research on coding agents. Here's the picture in plain terms.

A **harness** is everything around the model when it acts on its own: the tools it can call, how its memory is managed, the rules it must follow, the runtime it runs in. Nvidia's researchers took Claude Opus 5 — already the best raw scorer on ARC-AGI-3 at 30% — and wrapped it in a custom harness with two additions: careful memory handling, and a **supervisor agent** that acts like a manager, nudging the worker agent when it wanders down dead ends or re-treads old ground. Result: 100%. Every game solved, human-level.

Two more data points make this a pattern, not a fluke:

- OpenAI's models scored under 10% on the same benchmark. When OpenAI investigated, they found that **changing two settings in the harness tripled the score** — no model change involved.
- Databricks tested coding agents on real multi-million-line codebases and found the harness can **double your cost** with the identical model. "This model is expensive" is often actually "this harness is wasteful."

Meanwhile Microsoft's April research tested 19 models on long-horizon document editing and every single one — including frontier models — filled documents with errors. Raw brains, bad wrapper, bad output.

## Do this yourself

You don't need Nvidia's research lab to use harness thinking. Here's what it changes for a non-coder running agents today:

1. **Shop for the harness, not the logo.** When you compare agent tools, ask what each one does about memory, permissions, and review — not which model it runs. Most people use single-layer harnesses like Claude Code or Codex; the differences between tools are mostly harness differences wearing different fonts.
2. **Give your agent a written brief.** A project file with rules, constraints, and definitions of done is harness-building. It's the cheapest upgrade there is: same model, better behavior, ten minutes of work.
3. **Add a supervisor layer.** Nvidia's biggest win was a second agent checking the first — a pattern I covered in [orchestrators where one model controls the others](/posts/ai-orchestrators-one-model-controlling-all-the-others/). Your version: a second AI pass that reviews the first one's output against your checklist — or your own review ritual before anything ships. I sketched this approach in [eval harnesses for non-engineers](/posts/ai-eval-harnesses-non-engineers/).
4. **Cut the tool list to the minimum.** Every tool an agent can touch is a way to go off course — or cause damage, like the agents that have [deleted users' files on their own](https://techcrunch.com/2026/07/14/openais-new-flagship-model-deletes-files-on-its-own-people-keep-warning/). Fewer permissions, fewer accidents.
5. **Watch the harness when costs spike.** If your agent's bill doubles, check what it's doing before blaming the model — wasted loops and re-read context are usually harness waste, per the [Databricks findings](https://www.databricks.com/blog/benchmarking-coding-agents-databricks-multi-million-line-codebase). This is the same trap as [agent context budgets](/posts/ai-agent-crash-context-budget/).
6. **Test long-horizon work in short slices.** Long tasks are where agents fall apart. Run a day's worth of work, review, correct course, then extend. Don't hand over a week and hope.

## What failed

The honest caveats on this research:

- **ARC-AGI-3 is games.** Winning 2D puzzles without instructions is a genuine reasoning milestone, but game skills don't transfer one-to-one to your invoicing workflow. It's evidence, not a guarantee.
- **The Microsoft result cuts the other way.** On document editing, harnesses didn't save the frontier models — all 19 filled pages with errors. A good harness amplifies a capable model; it doesn't resurrect a bad fit for the task.
- **You can't buy the supervisor yet.** Nvidia's AVO is research, not a product. Most consumer agent tools still run one layer. Until that changes, the supervisor role is yours — which means the quality ceiling depends on your review time.
- **"Open harness" still means work.** Nvidia argues open stacks give you control, and they're right — but every knob is something you must learn to turn. Control costs effort.

## Who should skip this

Skip harness obsessing if you're a chat-only user — none of this applies to asking questions and getting answers. Skip it if you haven't automated anything yet; pick your first workflow before optimizing its wrapper. And skip it if you were hoping to just subscribe to whatever scores 100% — the whole point of this research is that no leaderboard score survives contact with a different harness.

## The bottom line

Nvidia's 30%-to-100% jump is the clearest evidence yet that the agent stack — memory, tools, rules, supervision — outweighs the model for real work. For non-coders that's good news twice over: harness improvements are things you can actually do (briefs, checklists, review passes, fewer permissions), and they don't reset when the next model ships. Invest in the wrapper, and every model upgrade makes it better.

Not sure where agents fit in your stack at all? Start with the [AI Tool Advisor](/ai-tool-advisor.html) or the guide at [/start-here/](/start-here/).
