---
name: uk-check
description: Checks UK marketing against PECR, UK GDPR, the DMCC Act and the CAP Code before it goes out. Use before sending any email or SMS campaign, cold outreach, ad, landing page, pricing page or anything quoting reviews or testimonials to a UK audience, and when asked "is this legal in the UK", "can I email these people" or "PECR".
---

# UK check

The libraries this sits next to were written mostly for US software companies. Corey's prospecting skill has a good PECR reference, but only the prospecting and cold email skills read it. Nothing checks an ad, a pricing page or a testimonial against UK law.

This skill is the one check everything passes through before it goes out. It reads a draft, a lead list or a page, checks it against the rules below, and returns a table of what passes, what doesn't and what it couldn't tell. It isn't legal advice. It never says something is "compliant"; the most it says is "nothing failed these checks".

## How to run it

1. Work out what you've been given: outbound messages, a lead list, an ad, a page, or a mix.
2. Run only the sections that apply.
3. Where a rule depends on something you can't see (company type, how a list was collected, whether a reviewer is real), mark it **Unknown** and say what would settle it. Don't guess.
4. Return the table, then the fixes, most serious first. Keep the user's draft as it is unless they ask for a rewrite.

| Check | Result | Evidence | Fix |
|---|---|---|---|
| e.g. Recipient type | Fail | 14 of 60 leads are sole traders (Companies House: no company number) | Remove them or get consent first |

## 1. Email, SMS and DM marketing (PECR)

"Electronic mail" covers email, texts, WhatsApp, in-app messages and direct messages on social media, LinkedIn included. Cold DMs follow the same rules as cold email.

- **Who's receiving it.** Limited companies, LLPs, Scottish partnerships and public bodies are corporate subscribers: you can email them without consent. Sole traders and ordinary partnerships count as individuals: you need consent, or the soft opt-in (they bought something similar from you and were given a chance to opt out). Check company type on Companies House. No company number means treat them as an individual. Registered charities now have a soft opt-in of their own for supporters; check the ICO's conditions before relying on it.
- **Every message, whoever gets it.** Say who it's from and give a working way to opt out. An unsubscribe that goes nowhere is a fail.
- **Named addresses.** `jane@firm.co.uk` is personal data even at a company, so UK GDPR applies on top of PECR: a legitimate interests reason for contacting her, privacy information at first contact (who you are, where you got her details, how to object), and a suppression list so an objection sticks. `info@` is lower risk.
- **Bought or scraped lists.** Ask where the list came from. If nobody can say, mark Unknown and say so plainly.
- **Tracking pixels and link tracking** fall under the cookie rules. Flag them; don't block on them.
- **Phone.** Live sales calls must be screened against TPS (individuals) and CTPS (companies) first.
- **Why it matters.** Since 5 February 2026 the ICO can fine up to £17.5m or 4% of global turnover under PECR, up from £500,000.

## 2. Reviews, testimonials and endorsements (DMCC Act)

In force since 6 April 2025, and banned outright whatever the effect on buyers. Fake reviews are out, including staff or family posing as customers, and so is commissioning them. A review given for a reward has to say so. Showing reviews in a misleading way, such as hiding the bad ones or passing off a hand-picked set as typical, is banned too.

For each testimonial, ask whether it's a real, identifiable customer and whether they got anything for it. If the draft invents a quote or a customer, that's a fail, not a style note.

## 3. Prices (DMCC Act)

- Prices shown to consumers include every unavoidable fee. A booking fee added at checkout is drip pricing and is banned.
- Consumer prices include VAT. B2B prices can be ex VAT if the page says so next to the figure, and "from £X" needs a real option at £X.

## 4. Ad and page claims (CAP Code, enforced by the ASA)

- Any claim a reader could check ("cuts admin by 10 hours a week", "London's top-rated", "No.1") needs evidence you hold **before** it's published. Ask for it. No evidence means the claim goes or gets softened to something true.
- Comparisons with a competitor have to be fair and checkable.
- "Free" means free, apart from the unavoidable cost of responding or delivery.
- Paid or gifted posts by influencers or affiliates say so up front ("Ad").
- Urgency has to be real. A countdown that resets is a fail.

## Out of scope: refer these out

Financial products (FCA financial promotion rules), medicines and health claims, gambling, alcohol, marketing aimed at under-18s, and political ads all have their own rules. Say the draft touches one of these and stop; don't half-check it.

## Sources (check for changes before relying on any line above)

- ICO, business-to-business marketing: https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/business-to-business-marketing/
- ICO, electronic mail marketing: https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-direct-marketing-using-electronic-mail/
- ICO, Data (Use and Access) Act 2025: https://ico.org.uk/about-the-ico/what-we-do/legislation-we-cover/data-use-and-access-act-2025/
- CMA, fake reviews guidance (CMA208): https://www.gov.uk/government/publications/fake-reviews-cma208
- CMA, unfair commercial practices guidance (CMA207): https://www.gov.uk/government/publications/unfair-commercial-practices-cma207
- ASA, CAP Code: https://www.asa.org.uk/codes-and-rulings/advertising-codes/non-broadcast-code.html

Rules last checked: November 2026. If a source page says something different, the source wins; tell the user and suggest they open an issue on this repo.

It can tell you a sole trader is on your list. It can't tell you whether your lawyer would agree.
