# Refresh audit: what to change on the chosen page

Work through these checks for the page picked in Phase 4. Each one either produces a row in the "What to update" table or is recorded as fine. Every change you recommend gets written out in full in the paste-ready section; "consider adding X" is not a deliverable.

Data: use whatever is connected. The Ahrefs or Semrush connector for keywords and competitor pages, a Search Console export or connector for the page's queries, WebSearch and WebFetch for the results page and competitor pages, a browser tool for live results and pages that will not fetch. Say in the plan which sources you used and which checks were thinner without data.

## 1. Read the page

Record the title tag and meta description with character counts, the H1, every H2 and H3 in order, the opening paragraphs, every statistic with the year it refers to, visible published and updated dates, schema types (search the source for `application/ld+json`), every link in the body (anchor and destination) and any charts, tables or tools already on the page.

## 2. Read the results page

Search the target keyword. Record the top 10 organic results, People Also Ask questions, related searches and any AI Overview (and which pages it cites).

- **Format match.** For each top result, note the page type (guide, list, comparison, product page, tool, template, forum thread). Say whether the audited page is the same kind of page as most of what ranks: match, partial or mismatch. A mismatch is the first thing to fix, or a reason to target a different keyword. Tell the user before going further.
- **Intent and angle.** Note the dominant intent and the angle the top titles share: a year, an audience, a price point, a proof claim ("tested", "with examples") or a scope. The new title and opening follow that angle unless there is a stated reason not to.
- **Length reference.** Word counts of the top 3 to 5 results. Depth comes from coverage and original material, not length; Google's [guidance on helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) says it has no preferred word count.

## 3. What the winners have that this page lacks

Read the top three to five same-intent results. Build a short table: element (original data, worked example, comparison table, calculator, visible method, named author, FAQ, updated date) by page. An element four or more competitors have and this page lacks is P1 or P2. An element nobody has but the results page shows demand for is an opportunity to stand out; name one thing this page can offer that no competitor does.

## 4. Stale and wrong facts (usually P1)

For every statistic, date and factual claim:

- Flag figures more than 12 months old and find the current figure from the primary source. Write it as FIND / REPLACE WITH with the new source linked.
- Fix numbers that disagree between body, tables and schema.
- Fix misspelled names of companies, people and products.
- Replace time-relative phrasing that ages ("last year", "recently") with dates.
- Add the period to every figure.

## 5. The opening (usually P1)

The first paragraph should answer the question behind the target keyword in its first one or two sentences, then support it with the best available number: the site's own data first, a current third-party figure second, none if nothing is directly relevant. Flag openings that start with a question, a vague claim or a long preamble, and openings that push the page's main table, list or tool below the first screen. Write two or three replacement openings and recommend one.

## 6. Title and meta (usually P1)

Three title options at 60 characters or fewer, keyword near the front, matching the dominant angle. Two meta descriptions at 150 to 160 characters. Verify the counts with code, not by eye.

## 7. Missing sub-questions (P2)

List the questions a searcher or an AI answer engine would break the topic into: People Also Ask, related searches, headings the winners share and the sub-questions you would expect for the query. For each one the page does not answer, draft the section: exact heading, where it goes (quote the last sentence of the section before it), and the full text, 100 to 250 words, direct answer in the first sentence. If Search Console data is available, list the page's queries that have impressions but no section that answers them.

Passages that answer a sub-question cleanly in their first sentence are easier for search systems and AI answers to lift. You can score a passage against its question with a quick TF-IDF or embedding cosine check in your code tool as a rough check; treat the number as a diagnostic, never a target.

## 8. What to cut (P2)

A refresh that only adds makes the page longer and less focused. Flag sections that answer a different query (and belong on another page), repeat another section, compete with another URL on the same site, are generic background nobody searched for or push the main asset down. For each: REMOVE, MOVE (to a named URL, leaving a one-line summary and a link) or TRIM (give the trimmed text). Before cutting a section, check the page's Search Console queries: do not remove the only answer to a query that brings clicks; trim it or carry the answer elsewhere.

## 9. Internal links (P2)

- **Into the page:** find three to six pages on the same site that already get traffic and cover a related topic (from Ahrefs top pages, Search Console or a `site:` search). For each, pick a paragraph where a link reads naturally and an anchor that describes this page, preferably a phrase the linking page already ranks for. Write it as an edit on the other page.
- **Out of the page:** two to five links to related pages on the same site where the text genuinely points to them.
- Keep every existing body link unless there is a reason to drop it (dead, off-topic). List any link the rewrite moves or drops.
- No "click here" anchors, no exact-match anchor repeated across many pages, no more than two internal links in one paragraph.

## 10. Trust and dates (P2 or P3)

- A named author with a short bio and a link to their profile, where the page lacks one.
- A visible "Last updated" date that matches schema `dateModified`. Move it forward only when the refresh changes facts, data or sections, never to make an unchanged page look new.
- Sources linked for every claim that needs one.

## 11. Schema (P3)

Recommend only types the page qualifies for (usually Article with author and dates, plus ItemList for lists, HowTo-style content as plain structure). Provide valid JSON-LD with real values. FAQ content still helps People Also Ask and AI follow-up questions, but Google stopped showing FAQ rich results in 2026, per its [FAQPage documentation](https://developers.google.com/search/docs/appearance/structured-data/faqpage), so never present FAQPage markup as a rich-result win.

## 12. Assets (P3, sometimes P2)

If the results page rewards a table, calculator or chart and this page has none, recommend the asset and describe exactly what it shows and where its data comes from. Build it only if the user asks.

## Priorities

- **P1, this week:** anything wrong (facts, dates, names), the opening, title and meta, a format mismatch.
- **P2, this month:** missing sub-questions, cuts, internal links, author and dates.
- **P3, when there is time:** schema, assets, polish.

Effort: S (under an hour), M (a few hours), L (a day or more).
