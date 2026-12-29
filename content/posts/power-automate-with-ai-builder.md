---
title: "How to Use Power Automate With AI Builder Without Code"
date: 2026-12-28
draft: false
description: "How to use Power Automate with AI Builder without code: drop a prebuilt model into a flow to read and route documents, no scripts required at all."
tags: ["AI Builder", "Power Automate", "no-code", "automation", "Microsoft"]
categories: ["tools"]
slug: "power-automate-with-ai-builder"
keywords: ["power automate with ai builder", "ai builder prebuilt models power automate", "power automate ai builder no code"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/posts/power-automate-with-ai-builder.jpg"
  alt: "Zoe at a laptop adding an AI Builder document step to a Power Automate flow"
faqs:
  - q: "What's actually happening"
    a: "AI Builder is where Microsoft keeps the models. Two kinds matter here."
  - q: "What I actually did"
    a: "The target was invoices. A shared mailbox collects supplier PDFs. A person used to open each one, find the invoice number, date and total, and type them into a tracking list."
  - q: "Do this yourself"
    a: "1. Check your AI Builder access before you build. AI Builder runs on credits seeded with most Microsoft 365 and Power Platform plans; heavy document volume can exhaust them. Find the allowance in the admin center first, or you'll build a flow that stops mid-month."
  - q: "What failed"
    a: "Scanned and photographed documents. The prebuilt model reads text; it does not perform miracles on a 200 DPI photo of a page under a desk lamp. My accuracy fell off a cliff the moment the input stopped being a digital PDF. The fix was a text-recognition step first, and even then the bad scans stayed bad."
  - q: "Who should skip this"
    a: "Skip it if a rule already works. If your invoices arrive from three suppliers you can name, a subject-line filter and a rename step will beat a model on cost and reliability. AI Builder earns its credits on documents you can't pattern-match."
---

{{< audio src="/audio/power-automate-with-ai-builder.mp3" >}}

For a week I kept scrolling Power Automate's action list looking for the step that reads an invoice. It isn't listed next to the email and file actions. It lives under **AI Builder**, a separate model layer in the Microsoft Power Platform that plugs into a flow like any other step. Once I found it, a job I was doing by hand — opening PDFs and typing numbers into a spreadsheet — took an afternoon to hand over.

This is the sibling to my [Power Automate with an AI agent](/posts/power-automate-with-ai-agent/) piece. An agent *decides*; AI Builder *reads, extracts and predicts*. If your flow needs to pull a total off a receipt, that's this one.

## What's actually happening

AI Builder is where Microsoft keeps the models. Two kinds matter here.

**Prebuilt models** work immediately, no training. The useful ones for a small business are document processing (invoices, receipts, IDs, business cards), text recognition, sentiment analysis, category classification, language detection and a prompt model that runs a GPT-style instruction. You add one to a flow as an action: *Extract information from documents*, *Analyze positive or negative sentiment*, *Create text with GPT using a prompt*.

**Custom models** you train on your own examples: a document processor for a supplier whose invoice layout nobody has seen before, or a category classifier that sorts your support mail into your own buckets. Training is the same visual process as the rest of Power Platform — upload samples, label fields, publish.

The key point a non-developer needs: you are not building a model from scratch, and you are not writing code. You are picking a model that already exists or teaching one with examples, then inserting it as a step. What comes back is structured data your flow can branch on, which is the same shape you'd get from any other action. It sits in the same family as the [tool-calling idea behind agents](/posts/ai-agents-explained-what-tool-calling-actually-means/), minus the autonomy.

## What I actually did

The target was invoices. A shared mailbox collects supplier PDFs. A person used to open each one, find the invoice number, date and total, and type them into a tracking list.

I rebuilt that as a flow. The trigger is a message arriving in the shared mailbox. The next step is AI Builder's document processing model, pointed at the attachment. It returns the fields: invoice number, date, total, supplier. The step after that writes them into a SharePoint-style list, and a final branch flags anything the model scored low.

The first version worked on clean, text-based PDFs. It fell over on scans and on a supplier who sends photos of paper. More on that below.

I kept it deliberately small. One model, one flow, one list. If you're new to flows at all, start with [your first automation in 15 minutes](/posts/build-your-first-automation-in-15-minutes/) and come back — AI Builder assumes you already know how to add and test a step. And if you're weighing which automation platform to live in, the earlier [Zapier vs Make comparison](/posts/forget-zapier-vs-make-what-actually-matters-2026/) covers the non-Microsoft side.

## Do this yourself

**1. Check your AI Builder access before you build.** AI Builder runs on credits seeded with most Microsoft 365 and Power Platform plans; heavy document volume can exhaust them. Find the allowance in the admin center first, or you'll build a flow that stops mid-month.

**2. Start with a prebuilt model, not a custom one.** Pick *document processing* for invoices and receipts. It is trained by Microsoft and needs nothing from you. Save the custom-training rabbit hole for a document layout the prebuilt model genuinely can't read.

**3. Build the flow around the model.** Trigger first — email arrives, or file lands in a folder. Put the model step in the middle. Put the write-to-list step last. Test the trigger and the write step before you ever point the model at real files, so you're never debugging three things at once.

**4. Test on your worst documents, not your best.** Feed it the crumpled scan, the photo taken at an angle, the supplier who puts the total in a footer. A model that reads a clean PDF is not evidence of anything; the messy one is the test.

**5. Read the confidence score and route on it.** AI Builder returns a confidence value per field. Set a threshold, send anything under it to a human queue, and let the clean ones pass. Skipping this step is how bad numbers get into your books silently.

**6. Log what it extracted.** Write the raw output somewhere you can look back at it. When a total is wrong, you want the exact document that fooled it, not a memory. I keep my own running record the same way I [keep an agent where I can still see what it did](/posts/delegate-to-ai-agent-without-losing-control/).

{{< starter-kit-box >}}

## What failed

**Scanned and photographed documents.** The prebuilt model reads text; it does not perform miracles on a 200 DPI photo of a page under a desk lamp. My accuracy fell off a cliff the moment the input stopped being a digital PDF. The fix was a text-recognition step first, and even then the bad scans stayed bad.

**Field confusion between similar layouts.** Two suppliers used near-identical invoice templates, and the model read one supplier's purchase-order number as the invoice number. Prebuilt models are right often enough to trust on volume, wrong often enough that a confidence threshold is not optional.

**Credit surprise.** Document processing is the thirsty model. A busy inbox can eat the monthly allowance faster than you'd think, and the failure mode is a flow that simply stops. Check usage the same week you go live, not the month after.

**The confidence field everyone ignores.** My first flow threw the score away and wrote everything into the list. It looked fine. It was wrong about one in twenty rows, and nobody would have caught it until a payment mismatched. The lesson is the same one that runs through [having a plan for the day an agent misfires](/posts/ai-incident-response-plan-no-code/): wire the human check before you wire the volume.

## Who should skip this

Skip it if a rule already works. If your invoices arrive from three suppliers you can name, a subject-line filter and a rename step will beat a model on cost and reliability. AI Builder earns its credits on documents you can't pattern-match.

Skip it if every input is a photo of paper and nothing else. Fix the capture — a phone-scanner app that outputs clean PDFs — before you spend credits asking a model to read a blur.

Skip it if you don't own the license or the credits. AI Builder is a paid surface, and the free-tier ceiling is low. Confirm the numbers before the flow becomes load-bearing.

And skip the urge to build a custom model on day one. The prebuilt ones cover most of what a small business actually receives. Train custom when you've proved the prebuilt one can't, and not before. If you want the wider picture of how Microsoft is packaging all this, the [Copilot pricing question](/posts/20-million-people-pay-microsoft-copilot-should-you/) is worth the read first.

## The bottom line

AI Builder is the model layer inside Power Automate: prebuilt models you drop in, custom ones you train with examples, both handed back to your flow as structured fields. No code, but not no thinking — you still have to pick the right model, test it on your worst documents, and route the low-confidence results to a person. Do that and a flow that reads and files your paperwork is an afternoon's work, and it grows from the same [set of automations](/posts/stop-doing-things-manually-5-ai-workflows/) you already run.

Ready to go from zero? [Start here](/start-here/).
