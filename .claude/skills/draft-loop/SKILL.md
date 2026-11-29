---
name: draft-loop
description: Brief, draft, check, revise for any marketing copy. Scores the draft against plain-English checks (sources, numbers, active voice, one call to action) and fixes what fails before the user sees it, then runs no-ai-slop. Use for emails, landing pages, ads, posts, case studies and one-pagers, and when asked to "tighten", "check" or "edit" a piece of writing.
---

# Draft loop

Most AI copy fails the same way: adjectives where a number should be, claims with nothing behind them, and a friendly sign-off asking you to "reach out". This skill writes a draft, checks it against a short list, fixes what fails, and only then shows it.

## 1. Brief (before writing)

Get these down in one short block, from `.marketing/context.md` where possible. Ask the user only for gaps that change the copy.

```
Reader:     who, and what they already know
Job:        the one thing the reader should do after reading
Proof:      the facts, numbers and examples you're allowed to use
Voice:      from context.md; quote a line of the user's own writing if there is one
Length:     a number of words, not "short"
```

If there's no proof, say so now. Copy with nothing to back it up gets written as a question or an offer, never as a claim.

## 2. Draft

Write it in the user's voice. Then apply Orwell's six rules from "Politics and the English Language" (1946):

1. Never use a metaphor, simile or other figure of speech you're used to seeing in print.
2. Never use a long word where a short one will do.
3. If it's possible to cut a word out, cut it out.
4. Never use the passive where you can use the active.
5. Never use a foreign phrase, scientific word or jargon word if there's an everyday English equivalent.
6. Break any of these rules sooner than say anything outright barbarous.

On top of those:
- Say what a product does as one chain of steps: "you send the form, it checks the address, then it books the van". Name the mechanism, not a feeling.
- Use a number wherever you'd use an adjective. "Fast" becomes "in 2 hours".
- Include one honest limit: what it doesn't do, or who it's not for. It's the line readers believe.
- Mix short sentences with longer ones. End on a plain line, not a summary of what you just said.

## 3. Check

Score every line of the draft against this table. Show the user the table only if something still fails after revising.

| # | Check | Fails when |
|---|---|---|
| 1 | Claims sourced | A checkable claim isn't in the brief's proof |
| 2 | Numbers | An adjective is doing a number's job ("huge", "fast", "affordable") |
| 3 | Active voice | A passive sentence has an obvious actor |
| 4 | One ask | More than one call to action, or none |
| 5 | Plain words | Uses "leverage", "seamless", "robust", "game-changer", "unlock", "elevate", "streamline", "cutting-edge", "solution", "reach out", "I hope this helps" |
| 6 | No stock phrases | A phrase you'd find on a hundred other sites |
| 7 | Length | More than 10% over the brief |
| 8 | Reader first | First line is about the sender, not the reader's problem |
| 9 | UK English | US spelling, or a dollar sign for a UK audience |
| 10 | Rhythm | Every sentence is roughly the same length, or bullets always come in threes |

Also treat em dashes as a fail: rewrite with a full stop, comma or colon.

## 4. Revise

Fix every fail and score again. Stop after two rounds. If something still fails, it's usually missing proof, so ask the user for it rather than writing around the gap.

## 5. Final pass

Run `noslop--no-ai-slop` on the revised copy if it's installed. Accept its changes only where they fix a real pattern; don't let it flatten a voice that already passed. Then, if the copy is going out to a UK audience, hand it to `uk-check`.

## Output

The final copy, then one line: `Checks: 10/10` or `Checks: 9/10, still missing proof for "<claim>"`.

It makes copy clear and honest. It can't make a weak offer sound like a good one, and it'll tell you when it thinks that's the problem.
