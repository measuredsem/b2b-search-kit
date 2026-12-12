# How refresh candidates are scored

Do this with your code tool, not by eye: an export can hold thousands of rows. The method below gives every page a composite score. The weights encode the order of priorities: position band first, then intent, then demand, with smaller bonuses for lost traffic and traffic value, and a heavy penalty for pages that are not content.

## Reading the export

- **Encoding and delimiter.** Ahrefs CSV exports are often UTF-16 and tab-separated; Search Console exports are UTF-8 and comma-separated. Try UTF-16, then UTF-8 with and without a byte-order mark, then Latin-1, and use tabs when the header line has more tabs than commas.
- **Column mapping.** Match header names case-insensitively, first match wins:

| Field | Header names to look for |
|---|---|
| url | url, page, top pages, address, original url, landing page |
| traffic | current traffic, sum_traffic, traffic, clicks, organic traffic, url clicks, sessions |
| position | current top keyword: position, top_keyword_best_position, position, avg. position, average position, current position, rank |
| volume | current top keyword: volume, top_keyword_volume, volume, search volume, vol |
| value | current traffic value, traffic value, value |
| previous traffic | previous traffic, sum_traffic_prev, prev traffic, previous clicks |
| top keyword | current top keyword, top_keyword, top keyword, keyword, query |

- **Numbers.** Strip commas, dollar and percent signs; treat blanks, "-" and "n/a" as 0.
- **Ahrefs connector data.** When the traffic column is `sum_traffic` (the Ahrefs API or connector), `value` is in US cents: divide it by 100.
- **Language folders.** Skip URLs whose path starts with a two-letter language folder such as `/de/` or `/pt-br/` unless the user wants them.
- **Traffic period.** Ahrefs traffic is monthly. Search Console clicks usually cover three months, so divide by 3 for monthly traffic unless the export says otherwise.

## The score

```
score = band weight × 100 + intent weight × 20 + min(demand, 5000) ÷ 100
        + 10 if rebounding + min(traffic value, 2000) ÷ 200
        − 1000 if the page is not content
```

- **Demand** is the top keyword's volume when the export has it, otherwise current traffic.
- **Rebounding** means previous traffic is above 0 and current traffic is below it.
- **Not content:** the homepage, and any path starting with /pricing, /about, /about-us, /contact, /login, /signin, /sign-in, /signup, /sign-up, /affiliate, /terms, /privacy, /cart, /checkout, /account, /app, /careers, /jobs or /legal.

Band weights: striking 3, near 2, top 1, deep 1, unranked 0.

## Position bands

| Band | Positions | Meaning | Priority |
|---|---|---|---|
| striking | 5–15 | page one or just below; the best upside from a refresh | take first |
| near | 16–30 | page two or three; a bigger climb | first fallback |
| deep | 31+ | buried; speculative | second fallback |
| top | 1–4 | already strong; less to gain | usually skip |

Pages at 1 to 4 are scored down on purpose. They can still need a refresh to hold their place, and the calendar handles that through traffic at stake.

## Intent tiers

| Tier | Examples | Why |
|---|---|---|
| comparison, alternative | "x vs y", "x alternatives" | bottom of the funnel; the reader is choosing |
| review, commercial | "x review", "best x", pricing | high commercial intent |
| how-to, informational | "how to x", "what is x" | feeds the funnel when on-topic |
| other | everything else | often off-topic; check by hand |

Intent is read from the URL and the top keyword together, checking the tiers in this order and taking the first match:

- **comparison** (weight 3): "vs" between hyphens or slashes, "comparison", "compare"
- **alternative** (3): "alternative", "alternatives", "switch"
- **review** (2): "review", "hands-on", "tested"
- **commercial** (2): "best-", "top-" followed by a number, "pricing", "cost", "cheap", "free-trial"
- **how-to** (1): "how-to", "how-do", "step-by-step", "guide", "tutorial", "checklist"
- **informational** (1): "what-is", "what-are", "why-", "tips", "techniques", "strategy", "examples", "ideas"
- **other** (0): no match

It is a first pass. Correct it by hand where the slug misleads.

## Demand

Keyword search volume when the export has it, otherwise current traffic, capped so one very large page cannot dominate.

## Rebound

A flat bonus when current traffic is below the previous period. A page that ranked before, on-topic, often comes back fastest.

## The refresh calendar

The calendar orders every content page with traffic or a top-30 rank by **traffic at stake**:

```
stake = monthly traffic × yearly decline × intent weight × striking bonus
```

- Intent weight: 1.5 for comparison and alternative pages, 1.25 for review and commercial, 1 otherwise.
- Striking bonus: 1.2 for positions 5 to 15.
- Yearly decline: a page already losing traffic uses its own rate (capped at 60%). Everything else uses the site's overall drop versus the prior period, or 20% a year when the export has no prior period. The site's drop is (previous total − current total) ÷ previous total, held between 5% and 60%. The user can set the rate instead.

Only content pages with traffic or a position of 30 or better go on the calendar. Sort them by stake (ties by score), keep the top 60 and give each month the next five, starting next month, unless the user wants a different pace. **Visits protected** assumes a page keeps losing traffic at its yearly rate until it is refreshed and that the refresh holds it level:

```
visits protected = monthly traffic × (decline ÷ 12) × (12 − k) × (13 − k) ÷ 2
```

where k is the month of the refresh (1 to 12). A page refreshed in month one keeps almost a full year of decline; the same page in month twelve keeps almost none. It is a sizing guide for ordering work. It is not a forecast and it counts no gains a refresh may add on top.
