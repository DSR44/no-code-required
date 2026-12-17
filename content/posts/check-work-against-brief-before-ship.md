---
title: "How to Check Your Work Against the Brief Before You Ship | NCR"
date: 2026-12-17
draft: false
description: "Flow Engineering raised $750M to make AI align CAD drawings with requirements. Here's the 20-minute spec-alignment check for your own non-CAD work."
tags: ["AI tools", "workflow", "quality", "no-code"]
categories: ["tools"]
slug: "check-work-against-brief-before-ship"
keywords: ["spec drift", "check work against brief", "AI QA workflow", "requirements alignment", "review with AI"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/posts/check-work-against-brief-before-ship.jpg"
  alt: "Zoe at a coffee-shop table comparing a printed brief with a finished draft, marking mismatches with a pen, focused expression"
faqs:
  - q: "What does Flow Engineering do?"
    a: "Flow Engineering sells AI tools for hardware design. Its agents automatically align CAD drawings with product requirements, simulation results, and testing. It raised a $50 million Series B at a $750 million valuation, and its customers include Anduril, Rivian, Joby Aviation, and General Motors."
  - q: "What is spec drift?"
    a: "Spec drift is when what you built quietly stops matching what was asked for. It happens on hardware and it happens on documents, websites, and tools: you change one part, forget to update another, and the deliverable no longer matches the brief it was supposed to satisfy."
  - q: "How do I check my work against the brief?"
    a: "Paste the original brief and your finished output into a chat tool and ask it to flag every mismatch, missing requirement, and extra thing you added. Then fix the real ones and re-run the check, because each fix can create a new drift."
  - q: "Do I need special software for this?"
    a: "No. A chat assistant is enough. The value is not the tool; it is having a written brief and running an explicit comparison against it before you ship, instead of trusting your memory of what you meant to do."
---

{{< audio src="/audio/check-work-against-brief-before-ship.mp3" >}}

Flow Engineering raised $50 million this week at a $750 million valuation for a specific kind of tedium: keeping a hardware design aligned with its own requirements. Its AI agents line up CAD drawings with product specs, simulation results, and test data automatically. Anduril, Rivian, Joby, and General Motors are customers. The pitch is "make hardware iteration as fast as software," and the underlying problem is one you already have, even if you've never touched a CAD file: the expensive part of any change isn't making it. It's making sure the change still matches what was asked for, everywhere it matters.

That's spec drift, and it's the quiet reason a project you finished doesn't do what the brief promised. Hardware firms pay millions to close that loop. You can run the same alignment check in twenty minutes with [the AI tools you already have](/posts/whats-next-tools-2026/), and it's the highest-value review most non-coders never do. If you've read my piece on [why AI outputs converge into sameness](/posts/ai-groupthink-startup-solution-solo-builders-2026/), this is the flip side: not making your work more distinct, just making sure it's still yours.

## What Flow is actually selling

Strip it down and Flow is an alignment machine. You have a set of requirements, a design, a pile of test results, and a goal. The agent's job is to find where those things disagree. That's it. It's unglamorous, and it's worth a nine-figure valuation because misalignment is where hardware projects bleed time and money. The same misalignment is what makes your website launch with a missing page, or your proposal contradict itself two sections apart.

## What I actually did

I had a one-page project brief and a finished draft that I was about to send. Instead of re-reading it and trusting my memory, I pasted both into a chat and asked a single question: list every place the draft doesn't satisfy the brief, every requirement the brief lists that the draft ignores, and everything the draft adds that the brief never asked for.

It found four things. Two were real: a requirement I'd dropped when I restructured, and a claim in the draft the brief didn't support. One was a judgment call I decided to keep. And one was noise, a "missing" element that was actually covered by a different section. I fixed the two real ones, re-ran the check to confirm nothing new broke, and sent it. The whole thing took less time than the coffee I drank doing it.

## Do this yourself

Twenty minutes, a chat tool, no code.

1. **Have a written brief.** The check is only as good as the thing you compare against. If your brief lives in your head, write it down first: what this deliverable must do, must include, and must not do.
2. **Paste both, side by side.** Brief and finished output in the same message. Ask for three lists: unmet requirements, missing elements, and unrequested additions.
3. **Separate signal from noise.** The model will flag things that are fine. Your job is to judge each one, not to fix everything it names.
4. **Fix the real ones.** A dropped requirement or an unsupported claim is a real defect. A stylistic suggestion is not.
5. **Re-run after fixing.** Every fix can introduce a new mismatch, which is the whole reason hardware firms automate this. Check again, quickly.
6. **Keep the brief with the output.** Store them together so the next person, or future you, can run the same check. The same discipline as [building a tool that actually does the job](/posts/build-a-tool-that-actually-does-something/) instead of one that merely looks finished.

## What failed

A vague brief makes the check useless. My first attempt compared the draft against a brief that said "make it clear and useful," and the model returned a page of platitudes. The check only works when the brief has specific, checkable requirements.

The model rubber-stamped my draft once. I asked "is this good?" and got a cheerful yes. I had to ask "list the mismatches" to get anything useful. The framing of the question decides the answer, which is true of every AI review.

Fixing one thing created another. When I moved a section to satisfy a requirement, I left a dangling reference two paragraphs later. The re-run caught it. Without the re-run, I'd have shipped a new drift while fixing the old one.

And I nearly treated the check as a substitute for thinking. The model flagged an "addition" that was actually the best part of the draft. It doesn't know your intent; it knows your words. You still have to judge, which is the same reason [delegating to an agent without losing control](/posts/delegate-to-ai-agent-without-losing-control/) means keeping the decision, not just the task.

## Who should skip this

If the deliverable is trivial — a two-line reply, a quick note — skip it. The overhead only pays off when the work is complex enough to drift.

If you have no written brief, skip the check and write one first. Comparing your output to a memory is how you end up arguing with yourself.

And if you won't fix what it finds, skip it entirely. A mismatch you've seen and ignored is worse than one you never looked for, because now you know.

## The bottom line

Flow's raise is a reminder that the hardest part of any project isn't the making. It's keeping the thing you made aligned with the thing you meant. Hardware companies now automate that alignment; you can do it manually in twenty minutes with a brief, a chat window, and one well-worded question. Run it before you ship, not after the client finds the gap. New to building this way? [Start here](/start-here/), and keep the [tools you actually use](/posts/the-tools-i-actually-use-every-day/) simple enough to review.