---
title: "How I Briefed Canva’s AI to Avoid Generic Output | No Code Required"
date: 2026-12-11
draft: false
description: "Canva's Cora agent can build a whole campaign from one prompt, which is exactly how you get generic slop. Here's the 20-minute brief that keeps it on-brand."
tags: ["Canva", "AI design", "branding", "no-code"]
categories: ["tools"]
slug: "brief-canva-cora-ai-agent-on-brand"
keywords: ["Canva Cora", "Canva AI agent", "AI design brief", "on-brand AI design", "Canva AI slop"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/posts/brief-canva-cora-ai-agent-on-brand.jpg"
  alt: "Zoe at a coffee-shop table reviewing a brand board of colors and fonts beside a laptop showing a Canva design in progress, deliberate expression"
faqs:
  - q: "What is Canva Cora?"
    a: "Cora is Canva's new AI agent, a replacement for the AI assistant it launched in April. It works across Canva's whole suite to generate presentations, docs, sheets, websites, social posts, and videos, and it understands your brand, templates, fonts, and media well enough to manipulate them directly. It is rolling out to free and paid users in the US, Canada, the UK, Australia, and New Zealand."
  - q: "Why does AI design look generic?"
    a: "Because the brief is generic. A one-line prompt gives the agent nothing to be specific about, so it returns the safest average of everything it has seen. The fix is not a better model; it is a short, concrete brief that names the audience, the message, the format, a constraint, and one deliberate choice you actually want."
  - q: "How long does the brief take?"
    a: "About twenty minutes for a first asset. Five minutes to gather brand inputs, five to pick a real reference, five to write the five-line brief, and five to generate and hand-edit one element so the result stops looking templated."
  - q: "Should I let Cora pick the template?"
    a: "Not on the first pass. Cora suggests templates as you type, and the most popular ones are the most anonymous. Pick a specific reference yourself, or you will get the same layout as everyone else prompting the same category."
---

{{< audio src="/audio/brief-canva-cora-ai-agent-on-brand.mp3" >}}

Canva's new agent is called Cora, and it replaces the AI assistant the company launched in April. It works across the whole platform: presentations, docs, sheets, websites, social posts, videos. It knows your brand, your fonts, your templates, and your media, and it manipulates them directly instead of handing you a stack of loosely related outputs. Canva says it is more than 90 percent cheaper to operate than the old assistant, which is why it can run in the background while you're away from your desk. It's rolling out to free and paid users in the US, Canada, the UK, Australia, and New Zealand.

The demo reel is the tell, though. One prompt produces a poster, a LinkedIn post, a spreadsheet, and an Instagram post. That's genuinely useful, and it's also exactly how you end up with one mediocre idea repeated in five formats. The difference between a campaign that looks designed and a pile of AI slop is almost never the model. It's the brief you hand it. If you're still deciding which tool should own your work, [picking an agent platform without getting locked in](/posts/pick-ai-agent-platform-without-lock-in/) is the bigger question; this post is the twenty-minute version for one asset.

## What Cora actually does

Cora is a single agent across the suite rather than a set of sub-agents, which is the technical reason it can keep a presentation and a social post looking like they belong together. It suggests templates as you type, follows multi-step instructions better than the old assistant, and produces designs built from individual editable elements, so you can fix a color or a font in Canva's editor afterward. It compensates template creators through Canva's fund for human creativity. And it arrived weeks after Canva's own image model, Craft, and its vision-language model, Brush. All of that is capability. None of it is taste.

## What I actually did

I gave myself twenty minutes and one rule: no generating until I'd written a brief I'd be embarrassed to hand a human designer. Five minutes on brand inputs: two hex colors, one typeface, the logo files, and a sentence about who this is for. Five minutes picking a reference: a single real design I liked, not a Canva template, because the popular templates are the most anonymous ones.

Then the five-line brief. Audience, message, format, one hard constraint, and one deliberate choice. Mine read: "For freelance designers who hate invoicing. Message: this tool sends the invoice before you remember to. Format: one Instagram square, one LinkedIn landscape. Constraint: no stock photos of people at laptops. Deliberate choice: make the scariest element, the number owed, the largest thing on the page."

Cora produced three variations in about ninety seconds. Two were fine and forgettable. One had the number huge and the rest quiet, which was the idea. I reopened it in the editor and moved one element by hand, nudged the type down two steps, and exported. That last manual edit is what stopped it reading as generated.

## Do this yourself

Twenty minutes, no code, one asset to start.

1. **Gather brand inputs first.** Two colors, one typeface, your logo, and one sentence on who the asset is for. Don't let the agent infer your brand from nothing; it will invent a generic one.
2. **Pick a real reference, not a template.** Find one design you'd be happy to be compared to and keep it open. If you let Cora suggest the template, you'll get the most popular layout in your category, which is the most anonymous one.
3. **Write a five-line brief before you type a prompt.** Audience, message, format, one hard constraint, one deliberate choice. The deliberate choice is the part that makes it yours.
4. **Generate three, not one.** Ask for variations on the same brief. You're looking for one that took the deliberate choice seriously, not the one that looks safest.
5. **Hand-edit one element.** Move something, change one type size, swap one color. Two minutes of human editing is the difference between "AI made this" and "someone made this."
6. **Check it in the format it ships in.** A square that looks great on a laptop can fall apart on a phone. Preview at real size before you export, the same discipline as any [design pass that has to survive contact with a feed](/posts/figma-ai-motion-graphics-shaders/).

## What failed

The first thing I generated, before the brief, was slop. I typed "make an Instagram post about invoicing" and got a pastel gradient with a stock hand holding a pen. It wasn't broken. It was average, which is worse, because average is invisible.

Letting Cora pick the template was the second mistake. It suggested the layouts everyone uses for this category, and my first draft looked like a competitor's ad with the logo swapped. A specific reference fixed it in one pass.

Multi-format drift is real. The LinkedIn version kept the big-number idea; the square version quietly dropped it because a square is tighter. If you generate five formats, check that your one deliberate choice survived in each, or you've built five different campaigns.

And the hand-edit nearly didn't happen. The output was good enough to ship, which is the trap. "Good enough" is exactly the look you're trying to avoid. The two minutes in the editor are not optional.

## Who should skip this

If you don't have a brand yet, skip the agent and build the brand first. Cora can't give you a point of view; it can only execute one. Hand it nothing and it returns the average of the internet.

If you need print-grade precision or a layout that breaks the grid on purpose, skip it for that asset. Cora is strong at harmonized, editable, fast. It is not a substitute for a designer on work where the details are the product.

And if you won't edit the output, skip it entirely. Unedited agent design is how a feed fills up with the same three layouts. If you want a faster pipeline, [build the smallest real thing](/posts/build-a-tool-that-actually-does-something/) and keep your [tool list short](/posts/the-tools-i-actually-use-every-day/); if you want the wider shift, [what's changing in AI tooling](/posts/whats-next-tools-2026/) has the map.

## The bottom line

Cora is the clearest sign yet that AI design has moved from "generate an image" to "run the whole suite." That's useful, and it raises the bar rather than lowering it: when everyone can generate five formats from one prompt, the only thing that stands out is a specific brief and a human hand at the end. Twenty minutes of brief, three variations, one manual edit. That's the workflow that keeps the output from looking like everyone else's. New to this? [Start here](/start-here/), then brief like a designer even if you've never hired one.