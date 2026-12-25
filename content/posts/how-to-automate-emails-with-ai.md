---
title: "Automate Emails With AI: My 4-Part Client Follow-Up Setup"
date: 2026-12-23
draft: false
description: "How to automate emails with AI without losing your voice: the 4-part setup I use for client follow-ups, the exact prompt, and what I refuse to automate."
tags: ["AI tools", "automation", "no-code"]
categories: ["tools"]
slug: "how-to-automate-emails-with-ai"
keywords: ["how to automate emails with ai", "automate email responses with ai", "use chatgpt to automate emails", "email automation for small business"]
ShowToc: true
TocOpen: false
cover:
  image: "/images/posts/how-to-automate-emails-with-ai.jpg"
  alt: "A laptop on a desk at night with an inbox open beside a notebook of handwritten follow-up notes"
faqs:
  - q: "What I actually automated, and what stays mine"
    a: "The mistake people make is trying to automate the whole email. Then it sounds like a machine, and the client can tell in one sentence, and the trust you were trying to protect is the thing you just spent."
  - q: "What I refuse to automate"
    a: "This list is shorter than the other one, and it matters more:"
  - q: "How I tested it before I trusted it"
    a: "I ran it beside myself for two weeks before I let it touch anything real. Concretely:"
---

{{< audio src="/audio/how-to-automate-emails-with-ai.mp3" >}}

I lost a client once because I forgot to follow up. Not because the work was bad. Because her email landed on a Tuesday when three other things landed on the same Tuesday, and eleven days later she signed with someone who replied in nine hours.

That is the actual problem with email. It is not that writing emails is hard. It is that the follow-up is invisible work — no deadline, no one watching, and it only becomes urgent when it is already too late. So when people ask how to automate emails with AI, the honest answer is: automate the part that can be automated, and protect the part that cannot.

I have run this setup for months now. Here is exactly what I built, the prompt I use, and the things I deliberately left alone.

## What I actually automated, and what stays mine

The mistake people make is trying to automate the whole email. Then it sounds like a machine, and the client can tell in one sentence, and the trust you were trying to protect is the thing you just spent.

So I split it in two.

The machine does the **drafting and the chasing**: turning a rough note into a real reply, and remembering that the follow-up exists at all. I do the **judging and the sending**: reading every draft, changing the parts that are wrong, and pressing send myself.

That split is the whole method. Everything below is just mechanics.

## The four parts every email automation needs

Every working automation I have built has the same four parts, and if you are missing one it will fail quietly. I first wrote this out while building my [first automation](/posts/build-your-first-automation-in-15-minutes/), and it has not changed since.

**1. A trigger.** Something that starts the run: a new email in a label, a form submission, a calendar event ending. The best trigger is a thing that already happens — not a thing you have to remember to do.

**2. An AI step.** The model reads the input and produces the draft. This is where the prompt lives, and the prompt is the part most people get wrong.

**3. An action.** The draft goes somewhere a human will see it — a draft in your mailbox, a row in Notion, a message in Slack. Not the sent folder.

**4. An approval gate.** Someone reads it and presses send. This gate is not a limitation of the tooling. It is the design.

If you are on a no-code stack, you can build all four in an afternoon — I walked through the [client follow-up version here](/posts/automate-client-follow-ups-no-code/), and the same four parts apply to meeting notes with [this one](/posts/turn-meeting-into-follow-ups-automatically/).

## The prompt I use to draft follow-ups

The prompt matters more than the tool. A vague prompt produces a vague email, and a vague email is worse than no email.

Here is the shape I use, and the reason each line is there:

> Write a short follow-up email to {client}.
>
> Context: {what we discussed}. My last message was {date}. They have not replied.
>
> Rules:
> - Four sentences maximum.
> - Open with the specific thing we discussed, not "I hope this finds you well".
> - No apology for following up. No "just checking in".
> - One clear, low-pressure next step.
> - Do not invent any commitment I did not make.

The last line is the one that saves you. Without it, a model will happily write "as agreed, I will deliver this by Friday" — a promise you never made, now in your voice. I wrote about that failure mode in [my automation pipeline](/posts/my-automation-pipeline/), and it is the single most common way this goes wrong.

One more rule: never let the model write the first email in a relationship. Follow-ups are repetition, and repetition is safe to draft. First impressions are not.

## What I refuse to automate

This list is shorter than the other one, and it matters more:

- **Sending.** No unattended send, ever. Not after a month of good drafts.
- **Pricing, scope, and deadlines.** If a number is in the email, I typed it.
- **Apologies and bad news.** Delays, mistakes, refunds. Those get written by hand, every time.
- **The first contact.** New clients get a real email from me, not a drafted one.
- **Anything about a person's feelings.** If a client is upset, a model will pick a tone that sounds reasonable and reads as cold. That is exactly the moment the automation should step back.

Nothing on that list is technical. All of it is judgment, and judgment is the thing you are actually selling.

## How I tested it before I trusted it

I ran it beside myself for two weeks before I let it touch anything real. Concretely:

1. For two weeks, the automation produced drafts and I wrote my own replies in parallel. Then I compared them.
2. I counted the drafts I did not send. At first it was about one in three. When it dropped to roughly one in ten, the prompt was good enough.
3. I watched for confident wrong details — a date, a price, a promise I never made. One of those in two weeks means the prompt needs another line, not a different tool.

That is the whole test. It costs nothing and it tells you whether your setup is real.

If you are also sending email at volume from your own domain, that is a separate problem worth solving properly — I wrote up the [email marketing side here](/posts/resend-email-marketing-without-the-bloat-honest-review/), because deliverability will decide whether any of this works.

## The bottom line

Learn how to automate emails with AI by automating the drafting and the remembering, and keeping the judging and the sending. Four parts: a trigger, an AI step, an action, and an approval gate. Write the prompt so the model cannot invent a commitment. Refuse to automate the five things above.

Do that, and you get the reply speed without sounding like a machine. Skip the approval gate, and you will eventually send something confident and wrong to someone you needed.

If you want the shortcut, I put the tools and one working follow-up automation into a free starter kit — five tools, no code, one automation you can have running tonight.

{{< starter-kit-box >}}
