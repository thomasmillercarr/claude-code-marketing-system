---
name: marketing-orchestrator
description: Routes marketing work to the right installed specialist skill. Use for marketing strategy, research, SEO and AI search, copy, CRO, email, paid, content and campaign work, and for "set up this business in the marketing system".
---

# Marketing orchestrator

Pick the one skill that fits the job. Add a second only when it does something the first can't.

## Before starting
- Read `.marketing/context.md`. If it's empty and the task depends on the business, fill it in with the user first, asking only for what the task needs.
- Upstream skills sometimes name siblings by their original name. Map them with `.marketing/SOURCES.md` and stay within the same source.

## Who does what
| Job | Use |
|---|---|
| What people are saying right now (Reddit, X, YouTube, web) | `last30days--last30days` |
| SEO audits, technical SEO, schema, local, international, AI search (GEO) | `seo--*` |
| Strategy, positioning, offers, copy, CRO, email, ads, launches, growth | `corey--*` |
| Writing or editing any copy | `draft-loop` (it runs `noslop--no-ai-slop` as its last step) |

Run the SEO audit from one source only. Treat social research as signal to check, not proof.

## Gates (these run whatever the specialist)
- Before building any sequence, outbound campaign or ad spend: `hand-first`. If it says wait, wait.
- Before anything goes to a UK audience (email, DM, ad, page, prices, reviews): `uk-check`. A fail gets fixed or flagged to the user before approval is asked for.

## Rules
1. Keep facts, sources, guesses and recommendations apart. Never invent customers, quotes, numbers, rankings or results.
2. Date and link anything you researched.
3. Keep the voice in `context.md`. The editing pass fixes problems; it doesn't flatten style.
4. Draft only. Get explicit approval before publishing, sending, spending, contacting anyone or changing live systems.
5. Every experiment gets a metric, baseline, target, time window and decision rule.
6. Save outputs in `.marketing/research/`, `strategy/`, `production/` or `measurement/` with dated filenames.
