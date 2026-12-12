# Deliverables (Step 4) and QA (Step 5)

## Shared core (both formats)

- The complete article, top to bottom, ready to publish: new opening in place, every fact fix applied, every gap section and FAQ inserted where specified, every REMOVE, MOVE and TRIM applied, passage rewrites swapped in, quotes placed with lead-ins and follow-ons, outbound internal links live and markers for any asset (`[EMBED: chart, filename]`).
- Evidence beside each new or rewritten passage: the query or signal it answers and its score, character counts for titles and metas.
- Every hyperlink live.
- The link audit (below).
- The final schema JSON-LD.
- Off-page edits: inbound link instructions for other pages and CMS notes for any asset.
- The QA log.
- At the top: the format verdict, topical fit verdict and the "only result that..." sentence.

### Link audit

Using `original_links.json`, give every original body link a status: **Kept** (same anchor and destination), **Moved** (same destination, new location; say where), **Re-anchored** (same destination, better anchor; old and new) or **Dropped** (with a reason: dead, off-topic, superseded). A link with no status is a failure: restore it. Table: # | original anchor | destination | internal or external | status | new location. State the counts ("23 links: 19 kept, 3 moved, 1 re-anchored, 0 dropped").

## Format A: labeled rewrite

Header: the client's name, "Rewritten article: [topic]", and one sentence saying this is the complete article as it should read, with every block labeled.

Label legend, one line each:

- `NEW`: not on the live page; paste it in whole.
- `REPLACED`: delete the old block, paste the new one. Show `OLD:` and `NEW:`.
- `EDITED`: mostly kept; only the noted sentence, figure or link changes. Add an italic note naming the exact change.
- `UNCHANGED`: ships as is; shown so the article reads end to end.
- `ASSET`: a chart, embed or blockquote goes here, with full placement notes.
- `REMOVED`: deleted from the live page; outgoing text shown so it can be found.
- `MOVED`: leaving for another URL; shows the destination and the linked summary that replaces it.

Sections:

1. **Page head:** title, meta, H1 and byline as OLD and NEW pairs with character counts, plus a slug recommendation (usually keep it).
2. **The article, end to end:** every block in order with its label and an italic evidence line under each changed block.
3. **Internal link audit:** counts, the link audit table, a "links at risk if pasted carelessly" table for REPLACED blocks that held links, the new links table and the inbound edits for other pages.
4. **Ship order:** a numbered order of operations for one editing session: facts and metadata first, structural inserts next, schema after the content it references is live.

## Format B: clean draft with markers

Header: final title and meta with counts, URL and target keyword.

Body: the complete updated article as one read, marked at the level each change happened:

- `[NEW SECTION]` on inserted headings, with the score note
- `[NEW]` before inserted paragraphs, FAQ pairs and quotes
- `[UPDATED]` before rewritten sentences inside an otherwise kept paragraph
- `[NEW FACT]` before a swapped figure inside a kept sentence
- `[REMOVED: heading]` or `[MOVED TO: URL]` where a section left

Anything unmarked is the original text. In a .docx, also shade marked passages.

Appendix A: changes outside the page (inbound link edits, asset hosting and CMS steps). Appendix B: change log, cut and move table, competitor element table, outline and link audit. Appendix C: QA log.

## Charts and tools

**Chart.** If the page has no chart or data graphic and has data worth showing, build one PNG in the site's colors and fonts from 2b, with the real logo file, the source in the footer and a caption. If the page already has a current, relevant chart, keep it and note any fixes. One chart per page unless the user asks.

**Interactive tool.** Build one only when the results page includes tools, calculators, trackers or sortable tables, or when the reader's task is something they would do rather than read (calculate, compare across criteria, filter a long list, look something up, self-assess). Skip it when the query is answered by reading, or when the page already has a tool. When in doubt, skip. If built:

- one self-contained HTML file, styles and script inline, the site's colors, fonts and logo
- every external number linked to its source; internally computed outputs labeled as such
- mobile-friendly, labeled controls, keyboard accessible, no browser storage
- a height reporter so it sizes inside an iframe:

```javascript
function reportHeight(){var h=Math.max(document.documentElement.scrollHeight,document.body.scrollHeight);if(window.parent!==window){window.parent.postMessage({type:'embed-height',height:h},'*');}}
window.addEventListener('load',reportHeight);window.addEventListener('resize',function(){setTimeout(reportHeight,60);});
```

- a second file with the CMS paste snippet: an iframe pointing at a placeholder hosted URL and a listener that resizes it on the message above, with comments on how to host and paste it
- set layout-critical styles inline in the markup, since some page builders strip styles added by script

## QA checklist

Open the saved deliverable and check each row with your own eyes. Write the measured value next to each row in the QA log ("Titles: 3 options, 58/57/55 chars. PASS."). Fix every failure and re-run before presenting.

1. Inputs: URL, keyword and format recorded; assumptions noted.
2. Page read: title, meta, headings, opening, stats with years, schema, typos, `original_links.json`.
3. Results page: both verdicts at the top of the deliverable; user asked when MISMATCH or off-topic (or noted as unattended); intent, angle and length reference recorded.
4. Competitor table: up to five same-intent results, priority on every row, every High row addressed or skipped with a reason.
5. Terms and entities: coverage marked; method named; skip stated if no method was available.
6. Page queries: mapped to sections, or the absence of query data stated.
7. Sub-questions: listed; each mapped to a section or turned into a gap.
8. Titles at 60 characters or fewer and metas at 150 to 160, counted in code.
9. Fact fixes: each flagged figure replaced with a linked source; every figure names its period; updated date checked.
10. Opening: answers the question in the first paragraph; statistic follows the order in 3d or the reason for none is recorded.
11. Gaps: each one drafted in full with location and evidence; any asset built or its skip explained.
12. Differentiation sentence in the draft (say where); method section present or skip noted.
13. Cut and move table present (or "nothing to cut" with word counts); no section that brings clicks removed outright.
14. Depth check and outline present; FAQ 5 to 8 questions, answers 40 to 60 words (state shortest and longest).
15. Schema valid with real values; FAQPage labeled optional if included.
16. Passage rewrites delivered with locations and before and after scores.
17. Quotes placed with lead-in, follow-on and source, or the shortfall stated.
18. Link plan: both tables and edit instructions; caps respected.
19. Link audit: every original link has a status; counts stated.
20. Writing rules: the check in `references/writing-rules.md` finds no em dashes, banned phrases or serial commas in the deliverable text; pattern hits read and handled.
