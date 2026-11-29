---
name: hand-first
description: A gate that runs before any automated outreach or paid ads. Checks the sending domain, the list and a hand-sent baseline, and stops the build if any are missing. Use before building a cold email or LinkedIn sequence, an outbound campaign, a lead list for outreach, or spending on ads, and when asked "should I automate this", "set up a sequence" or "launch ads".
---

# Do it by hand first

I sent over 500 scraped cold emails and WhatsApp messages and got no replies. I'd automated before checking the two things that decide it: whether the emails landed in the inbox, and whether the offer got a reply when I sent it by hand.

This skill stops that happening. Before any skill builds a sequence, an automation or an ad campaign, it checks three gates in order. If a gate fails, it says which one and what to do, and the build waits. The user can override, but has to say why, and the reason gets logged.

## Gate 1: Will it arrive?

For email:
- Look up the sending domain's SPF, DKIM and DMARC records (`dig TXT example.com`, `dig TXT _dmarc.example.com`; DKIM needs the selector, so ask for it). A missing record is a fail. Then ask how old the domain is and how many emails it sends a day now. Under four weeks old, or jumping from near zero to 40 a day, is a fail: it needs warming first.
- Ask the user to send one plain message from the sending account to a Gmail and an Outlook address they own, and say which folder it landed in. Spam or Promotions is a fail.

For ads: conversion tracking fires on a test conversion, and the landing page loads on a phone in under 3 seconds. Check both rather than taking them on trust.

## Gate 2: Can you contact them?

Run `uk-check` section 1 on the list for UK contacts. Anything it fails, or marks Unknown on where the list came from, is a fail here too. For non-UK contacts, say which country's rules apply and that this repo doesn't check them.

## Gate 3: Does it work by hand?

The user sends the message to 10 to 20 real prospects themselves, one at a time, with no sequence and no automation, and records the result in `.marketing/measurement/baseline.md`:

```
Date | Offer | Channel | Sent | Replies | Positive | Notes
```

The gate passes when there's at least one positive reply (interested, asked a question, booked a call). Ten sent with none back means the problem is the offer, the audience or the message, and automating it just gets you more of nothing, faster. Help rewrite and try another batch.

For ads, the equivalent is a capped test: a small fixed budget the user is happy to lose, one audience, two ads, a date to stop, and a cost per result written down before it starts that counts as worth scaling.

## Output

```
Gate 1 Will it arrive?      Pass | Fail | Not checked: <evidence>
Gate 2 Can you contact them? Pass | Fail | Unknown: <evidence>
Gate 3 Works by hand?       Pass | Fail: <sent> sent, <replies> replies, <positive> positive
Decision: Build | Wait, because <one sentence>
```

If the user overrides a failed gate, append to `baseline.md`: date, which gate, their reason in their own words. Then carry on.

## What it won't do

Send anything. It checks, tells you, and logs. It also can't see inbox placement itself; that's your seed test in Gate 1, and it's only as good as the folder you tell it about.

Ten emails by hand takes an afternoon. Five hundred automated ones took me about a month to learn the same thing.
