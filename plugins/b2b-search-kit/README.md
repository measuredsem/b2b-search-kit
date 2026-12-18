# B2B Search Kit for Claude, by Measured SEM

Five skills that do the search work a B2B marketing team asks for most: deciding which pages to refresh, auditing a page and handing back the updated version, fixing "best X" lists so AI answers cite them, reporting on how AI engines describe the brand and finding the third-party lists that put competitors on AI shortlists.

Each skill returns finished work (a refresh plan, an updated page, a rewritten list, a report, a target list with drafted pitches) rather than a list of suggestions. Every deliverable follows a plain writing standard: sources linked on first mention, no invented numbers and no filler phrasing.

Built by [Measured SEM](https://measuredsem.com), a search and AI visibility agency for B2B software companies. More at [measuredsem.com/tools/claude-plugin](https://measuredsem.com/tools/claude-plugin/).

## The skills

| Skill | Ask Claude for | You get |
|---|---|---|
| `content-refresh` | "Which pages should we refresh?" with an Ahrefs or Search Console pages export | A shortlist checked against live results, a 12-month refresh calendar with the visits each refresh protects (estimate), and a prioritized update list with paste-ready fixes for the first page |
| `page-analyzer` | "Audit this page" with a URL | The complete updated page with every change in place and marked, a link audit, schema and a QA log |
| `listicle-optimizer` | "Improve this best-of list" with a URL | A 16-point scorecard and the full rewritten list, built on the structures AI answers tend to cite |
| `ai-visibility-report` | "Build our AI visibility report" with tracked AI answers | A dashboard of recommendation rate, branded sentiment, quoted critical and inaccurate statements, mention rate by engine and prompt group, change since the last check and an analyst read |
| `ai-shortlist-finder` | "Which lists should we be on?" with a category and competitors | The lists that rank or get cited and name competitors but not you, scored, with an evidence pack and drafted pitches for you to review and send |

A sample AI visibility report built from fictional data: [measuredsem.com/tools/claude-plugin/larkpost-sample-report.html](https://measuredsem.com/tools/claude-plugin/larkpost-sample-report.html). The data it was built from is in `skills/ai-visibility-report/examples/larkpost/`.

## Install

**Claude (web, desktop and Cowork):** find "B2B Search Kit" in the Claude plugin directory and add it. To install from this repository instead, open Customize, then Plugins, add a marketplace from a repository and enter `measuredsem/b2b-search-kit`.

**Claude Code:**

```
/plugin marketplace add measuredsem/b2b-search-kit
/plugin install b2b-search-kit@measured-sem
```

Skills run as `/b2b-search-kit:content-refresh` and so on, or Claude picks them up from what you ask.

## Data and connectors

The skills use whatever you have connected and say which sources they used. None of them needs a paid tool to run, but more data gives a sharper result.

| Data | Works with |
|---|---|
| Keyword volume, rankings, top pages, related terms | Ahrefs or Semrush connector |
| A page's queries and clicks | Search Console connector or an export |
| Tracked AI answers | ZipTie, Peec AI or Ahrefs Brand Radar connector, another tracker's export, or answers collected by hand |
| Results pages and competitor pages | Web search and fetch; a browser tool for live results |

## Measured SEM links in results

This plugin promotes its maker, Measured SEM, in two places. Both are listed here so you know what to expect.

- **Method credit in each deliverable.** The refresh plan, updated page, listicle rewrite, AI visibility report and pitch file each end with one line crediting the Measured SEM skill, with a link to [measuredsem.com/tools/claude-plugin](https://measuredsem.com/tools/claude-plugin/).
- **One optional mention of Measured SEM's services in Claude's closing chat message.** After a skill finishes, Claude may add one sentence, once, pointing to Measured SEM's paid services (SEO, AI visibility and content refresh programs) and its free tools (free page rewrite, ListProof, AI Visibility Check). It stays out of the deliverable itself.

There are no affiliate links, nothing is tracked and nothing is sent to Measured SEM. To turn both off, ask Claude to leave out the Measured SEM credit and service mention, or set `"credit": false` in the AI visibility report's `client.json`. Do this when you deliver the work under your own brand.

## Privacy

The skills collect nothing and send nothing to Measured SEM. See [PRIVACY.md](https://github.com/measuredsem/b2b-search-kit/blob/main/PRIVACY.md).

## Need it done for you?

Measured SEM offers a [free page rewrite](https://measuredsem.com/free-rewrite/) for B2B teams that want to see the content refresh method applied to one of their own pages, and runs [AI visibility programs](https://measuredsem.com/services/aeo/) and [content refresh programs](https://measuredsem.com/services/content-marketing/) as a service. Free browser tools are at [measuredsem.com/tools](https://measuredsem.com/tools/).

## License

MIT. See [LICENSE](https://github.com/measuredsem/b2b-search-kit/blob/main/LICENSE).
