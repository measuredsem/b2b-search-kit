# How refresh candidates are scored

`scripts/refresh_score.py` gives every page a composite score. The weights encode the order of priorities: position band first, then intent, then demand, with smaller bonuses for lost traffic and traffic value, and a heavy penalty for pages that are not content.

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

Intent is read from the URL and the top keyword, so it is a first pass. Correct it by hand where the slug misleads.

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
- Yearly decline: a page already losing traffic uses its own rate (capped at 60%). Everything else uses the site's overall drop versus the prior period, or 20% a year when the export has no prior period. The user can set it with `--decline`.

Each month takes the next batch of pages (`--per-month`, default 5). **Visits protected** assumes a page keeps losing traffic at its yearly rate until it is refreshed and that the refresh holds it level:

```
visits protected = monthly traffic × (decline ÷ 12) × (12 − k) × (13 − k) ÷ 2
```

where k is the month of the refresh (1 to 12). A page refreshed in month one keeps almost a full year of decline; the same page in month twelve keeps almost none. It is a sizing guide for ordering work. It is not a forecast and it counts no gains a refresh may add on top.
