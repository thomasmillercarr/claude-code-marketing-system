---
name: preflight
description: A gate that runs before any automated outreach or paid ads. Checks the sending domain and the contact list, and stops the build if either fails. Use before building a cold email or LinkedIn sequence, an outbound campaign, a lead list for outreach, or spending on ads, and when asked "should I automate this", "set up a sequence" or "launch ads".
---

# Preflight

A sequence sent from a domain that lands in spam gets no replies, however good the copy. Neither does one sent to a list you weren't allowed to contact, and that one can cost you a fine as well.

This skill checks both before any skill builds a sequence, an automation or an ad campaign. If a gate fails, it says which one and what to do, and the build waits. The user can override, but has to say why, and the reason gets logged.

## Gate 1: Will it arrive?

For email:
- Look up the sending domain's SPF, DKIM and DMARC records (`dig TXT example.com`, `dig TXT _dmarc.example.com`; DKIM needs the selector, so ask for it). A missing record is a fail. Then ask how old the domain is and how many emails it sends a day now. Under four weeks old, or jumping from near zero to 40 a day, is a fail: it needs warming first.
- Ask the user to send one plain message from the sending account to a Gmail and an Outlook address they own, and say which folder it landed in. Spam or Promotions is a fail.

For ads:
- Conversion tracking fires on a test conversion, and the landing page loads on a phone in under 3 seconds. Check both rather than taking them on trust.
- A budget cap and a stop date are set before launch, along with the cost per result that would count as worth scaling.

## Gate 2: Can you contact them?

Run `uk-check` section 1 on the list for UK contacts. Anything it fails, or marks Unknown on where the list came from, is a fail here too. For non-UK contacts, say which country's rules apply and that this repo doesn't check them.

## Output

```
Gate 1 Will it arrive?       Pass | Fail | Not checked: <evidence>
Gate 2 Can you contact them? Pass | Fail | Unknown: <evidence>
Decision: Build | Wait, because <one sentence>
```

If the user overrides a failed gate, append to `.marketing/measurement/overrides.md`: date, which gate, their reason in their own words. Then carry on.

## What it won't do

Send anything. It checks, tells you, and logs. It also can't see inbox placement itself; that's your seed test in Gate 1, and it's only as good as the folder you tell it about.

Ten minutes of checks is cheaper than warming a burnt domain back up.
