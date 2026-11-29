# Claude Code Marketing System

One command that installs four open-source marketing skill libraries into a Claude Code project, plus four skills of my own: one that decides which library to use, and three that stop it doing something stupid.

I picked one library per job so they don't overlap:

| Job | Source | Skills |
|---|---|---|
| Strategy, copy, CRO, email, ads, growth | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 48 |
| SEO and AI search | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | 25 |
| What people are saying this month | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 1 |
| Last edit for AI writing tics | [petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop) | 1 |

That is 75 upstream skills and about 19,000 characters of skill descriptions for Claude to keep in context. I started with nine libraries and 794 skills; most of them did the same jobs.

## My skills

The libraries are good at writing marketing. They were built mostly for US software companies, and apart from Corey's cold email skills, nothing asks whether what you're about to send will land, or is legal to send in the UK. These three do, for everything that goes out.

| Skill | What it does |
|---|---|
| `uk-check` | Reads a draft, list or page and checks it against PECR, UK GDPR, the DMCC Act and the CAP Code. You get a pass, fail or unknown for each rule, with the evidence and a fix. Corey's prospecting skill covers PECR for cold email; this runs them on every message whichever skill wrote it, and adds fake reviews, drip pricing and ad claims. Links to the ICO, CMA and ASA guidance; rules last checked November 2026. |
| `hand-first` | Runs before any sequence or ad spend. Checks the domain's SPF, DKIM and DMARC, whether the list is legal, and whether 10 to 20 hand-sent messages got a positive reply. If not, the build waits. I wrote it after sending over 500 automated pitches with no replies, having automated before checking deliverability or testing by hand. |
| `draft-loop` | Writes a brief, drafts, then scores the copy on 10 checks: sourced claims, numbers instead of adjectives, active voice, one ask, plain words. It fixes what fails, at most twice, then runs no-ai-slop. Orwell's six rules are built in. |
| `marketing-orchestrator` | Picks one specialist per job and calls the three above at the right points. |

None of them is legal advice. `uk-check` will tell you there's a sole trader on your list; it won't tell you whether your solicitor would agree.

## Install

Needs Git, Python 3 and Claude Code.

```bash
git clone https://github.com/thomasmillercarr/claude-code-marketing-system
python3 claude-code-marketing-system/install.py /path/to/your/project
```

On Windows use `py` instead of `python3`. Leave the path off to install into the current folder.

The installer:

1. Fetches each source at the commit pinned in `sources.json`. Add `--latest` to pull the newest versions instead.
2. Copies each skill folder whole into `.claude/skills/<source>--<folder>/`, with the author's licence alongside it.
3. Adds my four skills, a context file at `.marketing/context.md`, and one import line in your `CLAUDE.md`.
4. Writes `.marketing/SOURCES.md` with the commit, licence and an old-name to new-name table.

Running it again replaces only the skills it installed. Your own skills and your filled-in context file are left alone.

## Use

Open the project in Claude Code and ask:

- `Set up this business in the marketing system`
- `/corey--marketing-plan`
- `What have people said about [topic] in the last 30 days? Turn it into a campaign brief.`
- `/seo--seo-audit https://example.com`
- `/uk-check` on a lead list before you email it
- `/draft-loop` with a rough draft you want tightened

## Trimming or adding

Each entry in `sources.json` takes an `exclude` list of folder paths. Corey's five SEO skills are excluded because claude-seo covers them, and claude-seo's paid-API integrations (DataForSEO, PostHog, Shopify, image generation) are left out. Delete a line from the list to get it back.

The installer refuses any source without a licence file.

## What it won't do

- Set up MCP servers, API keys or connections to ad accounts.
- Publish, send or spend anything. The orchestrator asks first, and `hand-first` can't send at all.
- Rewrite upstream skills. It changes the `name:` line and nothing else.

Some upstream skills run scripts (last30days searches the web and uses any API keys you give it). Read them before you use them. Pinning means you only need to review each version once.

## Licence

My files, including the four skills above, are MIT-licensed (see `LICENSE`). If a UK rule has changed, open an issue or a pull request. The four libraries keep their own licences, all MIT; `NOTICE` lists their authors. None of their code is stored here.

It installs in about a minute, which is less time than I spent working out which of the 794 skills were duplicates.
