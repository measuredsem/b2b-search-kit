# Analysis (Step 3)

Every string this step produces reaches the reader, so `writing-rules.md` applies to all of it.

## 3a. Title tag

Three options, each at 60 characters or fewer, keyword near the front, a year when the content is date-sensitive, different from the competitor titles recorded in 2c and matching the dominant angle unless you state a reason. Give each a one-line rationale citing the data.

## 3b. Meta description

Two or three options at 150 to 160 characters, keyword included naturally, matching the intent, with a value statement or plain next step.

Verify every count in code:

```bash
python3 -c "
for t in ['Title 1', 'Title 2', 'Title 3']: print(len(t), 'OK' if len(t) <= 60 else 'TOO LONG', t)
for m in ['Meta 1', 'Meta 2']: print(len(m), 'OK' if 150 <= len(m) <= 160 else 'CHECK', m)
"
```

## 3c. Facts, dates and stale copy

Aim for 10 to 20 specific fixes on a typical page. For every statistic, date and claim:

1. Flag figures referring to a year more than 12 months back and find the current figure.
2. Fix disagreements between body, tables and schema.
3. Fix misspelled companies, people and products.
4. Flag examples that have aged badly (companies that failed or were acquired, discontinued products) and suggest replacements.
5. Replace time-relative phrasing ("40 years since", "this year") with dates.
6. Name the period next to every figure.
7. Check the visible "Last updated" line: present, matching schema `dateModified`, and moved forward only when this update changes substance.

Format each fix:

```
FIND: [exact text on the page]
REPLACE WITH: [exact new text, source linked]
Why: [one sentence]
```

## 3d. The opening

Check whether the opening runs longer than three sentences before the main asset, pushes the table or list below the first screen, leads with a statistic that will date quickly or opens with a question or a vague claim.

**Answer first.** Within the first one or two sentences, give the direct answer, definition or headline finding the searcher came for. A reader who stops after the first paragraph should have the answer.

**Best available statistic,** in this order:
1. The site's own data (its surveys, benchmarks, product data, published research), linked to the page on the site where it is published. Search the site before looking elsewhere, and ask the user if nothing turns up.
2. A current figure from a named primary source, linked.
3. No statistic, when none is directly relevant. A clear answer beats an unrelated number, and never reuse a lead statistic that already opens another page on the same site.

Write two or three candidate openings. Score the current opening and each candidate against the keyword phrased as a question, using the passage scoring method in `references/research.md` (2h), and pick the candidate that answers best and reads naturally. Record the before and after scores as evidence only.

## 3e. Content gaps

Compare the page with People Also Ask, related searches, competitor elements (High and Medium rows from 2d), missing terms and entities (2e), unmapped queries (2f) and sub-questions (2g). Add up to 10 sections; there is no minimum. For each:

1. Exact H2 or H3 text.
2. Evidence: the exact question, query, competitor URL or sub-question.
3. Format: paragraph, FAQ pair, numbered steps, definition, table.
4. Location: after which section, quoting that section's last sentence.
5. The drafted content itself, ready to paste: 100 to 250 words for a paragraph, direct answer in the first sentence, at least one specific number, name or date where the topic allows, sources linked.
6. Its score against the sub-question it targets (evidence only).

If a gap calls for a table, calculator, calendar or chart, describe the asset and decide whether to build it with the tests in `deliverables.md`.

## 3f. Differentiation and method

Write one sentence completing "This page is the only result that ...", drawn from Emerging rows and from what only the site has: its data, product experience, named practitioners, original analysis. If the page has nothing like that today, pick one element that can be built in this run (a worked example, an original comparison column, a decision table) and build it. Place it where readers see it early.

For pages whose main asset is built from data (a list, ranking, comparison, calculator, benchmark), draft a 60 to 120 word "How this [list] is built" section: what qualifies, the sources actually used, the scoring basis, how often it is re-checked, the date of the last check and who maintains it.

## 3g. Cut and move

Required on every run. Compare the page's word count, after the additions, with the top 3 to 5 results. If it would exceed roughly 1.5 times the longest, cut or move content to get back under that, or state why this page needs the length.

Flag any section that answers a different query and belongs on another page, repeats another section, competes with another URL on the same site, is background nobody searched for, is out of date and not worth refreshing or pushes the main asset down. Assign each one action:

- **REMOVE**, with a one-sentence reason.
- **MOVE** to a named URL, leaving a one- or two-sentence linked summary (write it).
- **TRIM**, with the trimmed text.

Protect what ranks: using `section_query_map.json`, never remove outright a section that best answers a top-10 query, any query with clicks or queries adding up to 1% or more of the page's impressions. Trim it, carry its answer into a surviving section (write the sentence), or move it to a URL that will take those queries.

Deliver a table: section, action, destination, queries mapped (count, clicks, impressions), where those queries are answered now, reason, words removed. "Nothing to cut" is a valid result with the word counts that justify it.

## 3h. Depth check and outline

| Check | Pass when |
|---|---|
| Sub-question coverage | Every high-priority sub-question and matching People Also Ask question has a passage that answers it |
| Terms and entities | Every high term and entity gap is covered, or skipped with a reason |
| Something new | At least one element no competitor has is in the draft |
| Length | Between the shortest of the top results and the 1.5x ceiling, or the exception is justified |

Then the final outline:

| # | Heading (exact) | Status (kept, new, renamed, moved, removed) | Question it answers | Entities and terms placed here |

Order follows the reader: the answer and main asset first, then sub-questions in the order a reader asks them, then method, FAQ and author. One heading per sub-question. The FAQ holds 5 to 8 questions the body does not already answer under its own heading, each answer 40 to 60 words with the direct answer first.

## 3i. Schema

Only types the page qualifies for. Complete, valid JSON-LD with real values from the page, `@context` of `https://schema.org`, no missing required fields. Google stopped showing FAQ rich results in 2026, per its [FAQPage documentation](https://developers.google.com/search/docs/appearance/structured-data/faqpage): FAQPage markup is optional, labeled "optional, no Google rich result", and never sold as a ranking or click win. Do not tell clients to remove existing FAQ markup just for this. Correct existing schema that carries wrong data.

## 3j. Passage rewrites

For each scored sub-question where the page's best passage is weak or loses to the cited competitor passage, write a replacement of 60 to 150 words: a first sentence that answers the sub-question directly in its own words, then specific claims with a number, name or date in most sentences, sources linked. Score it once, record before and after, and give the exact location (replace the passage starting "[first 8 to 10 words]", or add under a new heading after a named section). Flag sections that overlap heavily with each other.

## 3k. Quote placement

For each quote from 2i: the blockquote HTML with a linked attribution, the exact location (quote the sentence it follows), a one-sentence lead-in and a one-sentence follow-on that ties it to the page's argument. Place quotes where they support a claim, not in every section.

```html
<blockquote>
  "[Exact quote.]"
  <cite><a href="[source URL]">[Full name], [title], [organization], [publication], [Month Year]</a></cite>
</blockquote>
```

## 3l. Internal link plan

From `link_donors.json`:

**Links out of the audited page (2 to 5).** To high or medium donors the text can genuinely point to ("for the full method, see..."). Prefer pages that rank in the top 10 for terms related to the audited page's secondary topics.

**Links into the audited page (3 to 6).** From high-traffic, high or medium match donors with a paragraph where the link reads naturally.

**Anchors,** strongest first: a phrase the donor already ranks for that also describes the target; a secondary keyword of the target that reads naturally; an entity or descriptive phrase matching the target's main topic. No "click here", no exact-match anchor repeated across donors, no more than two links to the same target from the audited page, no more than three from one donor.

Deliver two tables (out and in) with anchor, target or donor, the first 8 to 10 words of the paragraph, and why, then one edit instruction per row:

```
EDIT (on https://example.com/blog/donor):
FIND: paragraph beginning "[first 8 to 10 words]"
INSIDE it, link the phrase "[exact phrase]" to [target URL]
Why: [one sentence]
```

If the phrase is not already in the paragraph, write the sentence to add.
