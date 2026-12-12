# Classification method and report layout

The same rules on every answer, every engine and every check. If a rule changes, reclassify the earlier checks with it.

## Brand tier (one per answer)

Ranked high to low. Pick the highest that applies.

| Tier | Rank | The answer... |
|---|---|---|
| Top pick | 4 | favors the brand over the alternatives: "the best option", "I'd go with", first and singled out, or the only recommendation |
| Recommended | 3 | features the brand as a main option worth considering, with a reason, among a short list of real suggestions |
| Listed | 2 | includes the brand in a list of several options without singling it out |
| Mentioned | 1 | names the brand in passing: as an example, a comparison point, a source or a warning |
| Not named | 0 | does not name the brand, its products or former names |

Order in a list alone does not make a top pick. A list headed "the best options are" with the brand first and described at more length than the others can be. When in doubt between two tiers, take the lower one and be consistent.

## Status

`Answered` when the engine returned an answer; `Failed` when the run errored; `No answer` when the engine showed no AI answer (common for Google AI Overviews). Only answered rows count toward rates. Report failures separately.

## Favored brand

The brand the answer favors most, by the same test as top pick: any brand, the client's or a competitor's. Empty when the answer favors none. This feeds "Which brand AI picks".

## Sentiment (only when the brand is named)

| Sentiment | The answer's description of the brand is... |
|---|---|
| Positive | favorable on balance; no meaningful criticism |
| Neutral | factual, no judgment |
| Mixed | favorable and critical points both carry weight |
| Negative | unfavorable on balance |

Branded sentiment is read on the Branded group only.

## Statements (sentence level)

For every sentence that names the brand, record a statement with its framing:

| Framing | Example of the kind of sentence |
|---|---|
| Critical | names a weakness, complaint or risk ("users report slow support") |
| Inaccurate | states something false about the brand; verify against the brand's own site before tagging |
| Qualifying | hedges a claim or adds a condition ("good for small teams, but limited at scale") |
| Narrow positioning | frames the brand more narrowly than it sells ("mainly a reporting tool" for a full platform) |
| Positive | a favorable description |
| Neutral | a plain fact |

Critical, inaccurate, qualifying and narrow positioning are "flagged". Quote the sentence verbatim from the answer; never paraphrase a flagged line. Add a short note where useful ("pricing changed in March; the answer cites the old page").

## Prompt groups

- **All prompts**: everything.
- **Branded** and **Unbranded**: prompts that name the brand or its products, and the rest.
- **Topic groups**: the user's or tracker's groups (for example Pricing, Alternatives, Use case: finance teams, Problem-stage questions).

## Measures

For a check, an engine scope (all engines or one) and a group:

- answers = answered rows
- recommendation rate = (top pick + recommended) ÷ answers
- top-pick rate = top pick ÷ answers
- mention rate = (answers − not named) ÷ answers
- prompt coverage = prompts named at least once ÷ prompts in the group
- positive share = positive ÷ answers with a sentiment (Branded group for the headline)
- flagged statements = critical + inaccurate + qualifying + narrow positioning
- change = this check minus the previous check, in percentage points

## Report layout

1. **Header**: brand, check date and number, tracked prompts, engines that answered, and a one-line takeaway built from the data ("AI named Larkpost in 58 of 96 answers and made it the top pick in 9. It does best on Alternatives prompts and is not named in any Pricing answer.").
2. **The four measures** as tiles, each with its definition and change since the last check.
3. **Recommendations**: the tier ladder as one stacked bar across all answers, the same split by prompt group, and which brands AI picks (favored brand counts, client in color).
4. **Sentiment by prompt group**: the branded read first, then every group.
5. **Critical, qualifying and inaccurate language**: each flagged line quoted with engine and prompt, then up to eight positive descriptions.
6. **Visibility**: mention rate by engine and by group, with prompt coverage.
7. **Week over week**: one small line per headline measure.
8. **Prompt by prompt**: every prompt with each engine's tier, the best result and the brand AI favored most. Searchable and sortable.
9. **Analyst read**: three to five findings with evidence and a possible action each.
10. **Method**: data source, engines, dates, that one run per prompt is a sample, and the credit line.

## Build notes for the HTML page

- One file with inline CSS and plain JavaScript only: no external scripts, fonts or images, so it can be published, shared or saved as is.
- Embed the computed numbers and the rows as a JSON object in the page, and render every chart and table from it, so the numbers on screen always match the data.
- Light and dark modes, following the reader's system setting.
- One color per tier, consistent everywhere: Top pick and Recommended in greens, Listed in blue, Mentioned in amber, Not named in gray. Flagged framings in red or amber, never green.
- Engine chips or a selector to switch between all engines and each engine; the measures, ladders and tables follow the selection.
- The prompt-by-prompt table is searchable and sortable.
- Check the finished page in a browser or screenshot, in both modes, and confirm the headline numbers match the data files.
- End with the method section and the credit line, unless `client.json` sets `"credit": false`.

