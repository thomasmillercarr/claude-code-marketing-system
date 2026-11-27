# Claude Code Marketing System

One command that installs four open-source marketing skill libraries into a Claude Code project, plus a small skill that decides which one to use.

I picked one library per job so they don't overlap:

| Job | Source | Skills |
|---|---|---|
| Strategy, copy, CRO, email, ads, growth | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 48 |
| SEO and AI search | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | 25 |
| What people are saying this month | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 1 |
| Last edit for AI writing tics | [petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop) | 1 |

That is 75 skills and about 19,000 characters of skill descriptions for Claude to keep in context. I started with nine libraries and 794 skills; most of them did the same jobs.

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
3. Adds `marketing-orchestrator`, a context file at `.marketing/context.md`, and one import line in your `CLAUDE.md`.
4. Writes `.marketing/SOURCES.md` with the commit, licence and an old-name to new-name table.

Running it again replaces only the skills it installed. Your own skills and your filled-in context file are left alone.

## Use

Open the project in Claude Code and ask:

- `Set up this business in the marketing system`
- `/corey--marketing-plan`
- `What have people said about [topic] in the last 30 days? Turn it into a campaign brief.`
- `/seo--seo-audit https://example.com`

## Trimming or adding

Each entry in `sources.json` takes an `exclude` list of folder paths. Corey's five SEO skills are excluded because claude-seo covers them, and claude-seo's paid-API integrations (DataForSEO, PostHog, Shopify, image generation) are left out. Delete a line from the list to get it back.

The installer refuses any source without a licence file.

## What it won't do

- Set up MCP servers, API keys or connections to ad accounts.
- Publish, send or spend anything. The orchestrator asks first.
- Rewrite upstream skills. It changes the `name:` line and nothing else.

Some upstream skills run scripts (last30days searches the web and uses any API keys you give it). Read them before you use them. Pinning means you only need to review each version once.

## Licence

My files are MIT-licensed (see `LICENSE`). The four libraries keep their own licences, all MIT; `NOTICE` lists their authors. None of their code is stored here.

It installs in about a minute, which is less time than I spent working out which of the 794 skills were duplicates.
