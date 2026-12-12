# The winning-list scorecard (16 criteria)

Rate the page on each criterion: **Y** = present and solid, **~** = partial/weak, **N** = missing.
Lever codes: **E** = Authority/E-E-A-T · **F** = Formatting · **D** = Disclosure · **A** = Association ·
**X** = Extraction (the 7-frameworks layer, see `frameworks.md`).

| # | Lever | Criterion | What "good" looks like | Schema field |
|---|-------|-----------|------------------------|--------------|
| 1 | E | Named author, credentials & first-hand depth | Real byline with a title/credential and a short bio; plus specific, first-hand detail (real features, numbers, named tradeoffs) over generic filler. Anonymous, generic pages read as content-farm AI slop to raters and AI. | `author` (Person) |
| 2 | E | Published + last-updated dates | Both dates visible, consistent everywhere on the page and recent for a year-stamped query. Conflicting dates are a freshness/quality red flag. | `datePublished`, `dateModified` |
| 3 | F | TL;DR / "our pick" box up top | A short, scannable recommendation block in the first screenful: "Best overall: X. Best free: Y. Best for [use case]: Z." This is the exact passage AI Overviews quote. | none |
| 4 | D | Honest framing & disclosure | If the publisher ranks its own product: disclose it, **don't** force-rank yourself #1, and **don't** fake an "objective test." Use honest framing ("we built X for [who]; if it's not your fit, here are alternatives"). A disguised "we're #1" piece increasingly gets cited but not recommended. | none |
| 5 | E | "How we evaluated" methodology | A short section naming the dimensions scored, the inputs used (docs, pricing pages, third-party benchmarks, reviews) and when it was last reviewed. Proves the ranking isn't arbitrary. | none |
| 6 | F | "What to look for" buyer criteria | A section teaching the reader how to choose. It captures the research-stage query and feeds AI follow-up questions. | none |
| 7 | F | At-a-glance + full comparison table | A scannable summary table near the top and/or a full feature matrix. The single most-cited element in AI answers. Use real values, not just checkmarks. | none |
| 8 | F | Consistent per-tool template | Every entry follows the same shape: type/category, pricing, "best for", standout features, pros/cons, link to the vendor. Consistency makes the page machine-parseable. | none |
| 9 | F | FAQ block | 5–12 real buyer questions with concise answers. Wins People-Also-Ask and AI follow-ups. | `FAQPage` (optional) |
| 10 | A | Primary-source citations + links out | Links to authoritative sources (standards bodies, market research, independent benchmarks) and to each vendor's own site, not only inward to the publisher's own /compare funnels. | none |
| 11 | A | Honest, balanced competitor treatment | Every rival gets at least one genuine strength stated as plainly as the publisher's own. Lopsided pros/cons (many pros for self, harsh cons for rivals) reads promotional and erodes trust. | none |
| 12 | F | Semantic headings + ItemList schema | Real H2/H3 tags (not bold text), a clean outline and structured data marking the ranked items. Machine-readable structure aids retrieval and extraction. | `Article`, `ItemList` |
| 13 | X | Framework fit & extractable superlatives | The page deliberately implements a coherent stack of the 7 citation-winning frameworks (`frameworks.md`): number + year in the title, ranking criteria stated upfront and one qualified winner per use case ("best free option", "best for beginners"). Superlatives with qualifiers are what models quote. | none |
| 14 | X | Stat-anchored items | Every list item carries at least one specific, sourced number (price, benchmark, percentage, user count). LLMs cite concrete figures they can repeat; a vague item is an invisible item. | none |
| 15 | X | Direct answer in the first 60 words | The page's opening and each major section's opening paragraph state the answer inside the first 60 words, then support it. Fast answers are what retrieval systems surface. | none |
| 16 | X | Definitional lead paragraph | A crisp 2–3 sentence category definition near the top that stands alone (subject, what it is, what it is for). Models grab this near-verbatim as the answer, with the list as support. Score `N` if the page opens with throat-clearing. | none |

## How to use the scorecard

1. Score all 16. Quote the page as evidence for each `~` and `N`.
2. Group the gaps by lever. In practice the cheapest, highest-impact wins cluster in **Authority** (1, 2, 5),
   **Disclosure** (4), and the **TL;DR box** (3), these are usually missing even on otherwise strong pages.
3. Convert each gap into a tailored paste block from `templates.md`.
4. If auditing several pages, render the scores into one matrix (criteria as rows, pages as columns) so the
   pattern of shared gaps is obvious at a glance, that matrix is the spine of any multi-page report.

## Beyond the page: citation vs recommendation

This scorecard measures how well the page is **built**, which is what earns a **citation** in AI answers. It
does **not** measure whether the brand gets **recommended**; that tracks off-page authority (referring domains,
third-party mentions, brand mentions across AI surfaces), which no on-page audit can see or fix. Self-ranked
listicles from lower-authority brands are often cited but left out of the recommendation, which ends up
boosting the competitors they list. Always tell the user: fix
the page to win citations, invest in off-page authority to win recommendations, and don't force-rank the brand
#1, which is the part that backfires.

## Common, high-value defects to watch for

- **Self-ranked #1 with no disclosure**: the most frequent and most damaging miss.
- **Force-ranking yourself #1 / fake "objective test"**: increasingly cited but *not* recommended; reframe honestly even when disclosed.
- **Generic AI-slop filler over specific detail**: vague "best-of" filler is exactly what gets demoted; reward real, first-hand depth.
- **No author and no dates**: zero E-E-A-T; trivial to fix.
- **No TL;DR box**: leaves the most quotable real estate on the table.
- **Promised-but-absent data**: e.g. a meta description promising "pricing covered" when no prices appear.
  An intent gap that hurts both rankings and trust.
- **Conflicting dates or counts**: "31 tools" in the H1 but "22 reviewed" in the widget; a 2026 title over
  2025 body data. Reconcile to one source of truth.
- **Inward-only linking**: every vendor name links to the publisher's own comparison pages, none to the
  vendors. Add outbound links; it raises the page's "association" quality.
- **Intent mismatch**: an essay ranking for a query that wants a list (e.g. "best python X tools" with no
  list of tools). The fix is structural: convert it into a real ranked list. See the templates file.
- **No framework at all**: the page is a list in name only: no number in the title, no qualified winners,
  no stats, no table, no definition. Classify against `frameworks.md` and rewrite to a deliberate stack.
- **Buried answers**: sections that spend their first paragraph on context before saying anything
  quotable. Invert every one: answer first, support after.
