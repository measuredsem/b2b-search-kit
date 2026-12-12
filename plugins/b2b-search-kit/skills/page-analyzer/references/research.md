# Research (Step 2)

Save intermediate results as small JSON or CSV files in the working folder so later steps and the QA pass can check them.

## 2a. Read the page

Record:

- title tag and meta description, exact text and character counts
- H1, then every H2 and H3 in order
- the opening paragraphs; note when the main asset (table, list, tool) sits below the first screen
- every statistic and date, with the year it refers to; flag anything over 12 months old
- data consistency between body copy, tables and schema
- schema blocks (search the source for `application/ld+json`), verbatim
- misspelled proper nouns
- every body link (anchor, destination, internal or external), saved as `original_links.json`; this feeds the link audit in Step 4
- page type (article, list, product, service, landing page)
- existing charts, tables, calculators or other tools, with whether their data is current
- the key passage (one to three paragraphs) under each H2 and H3, labeled by heading, for scoring in 2h

## 2b. Site branding (only if you will build a chart or tool)

From the live page: font stack, body text color, primary brand color, accent or link color, logo file URL (an `<img>` or inline SVG in the header) and the article column width. Use the logo file itself in any asset, never a text imitation. If a value cannot be read, ask or use a neutral default and say so.

## 2c. The results page

Search the target keyword. Record the top 10 organic titles and URLs, every People Also Ask question, related searches, any featured snippet and any AI Overview with the first passage it cites and that passage's source.

Then give two verdicts and put them at the top of the deliverable:

1. **Format verdict.** For each top 10 result record the page type (guide, list or roundup, product or category page, tool, tracker, template, definition, news, forum thread) and the publisher type (the owner of the data or standard, a vendor in the category, a general publisher, a community). MATCH if the audited page is the kind of page most results are, PARTIAL if it is the right topic in the wrong shape, MISMATCH if the results are dominated by a page type it is not.
2. **Topical fit verdict.** Owner (the site makes, sells or has first-hand data on the subject), adjacent (its customers care, but it does not own the topic) or off-topic.

Also record:

- **Intent and angle.** The dominant intent (informational, commercial investigation, transactional, navigational or mixed with a rough split), the page type and format that rank and the angle the top titles share: a year, an audience, a price point, a proof claim or a scope. Say whether the audited page matches. Matching the angle is the default; counter-positioning needs a stated reason.
- **Length reference.** Word count and H2 count of the top 3 to 5 results.

## 2d. Competitor element table

Pick the five highest-ranking results that serve the same intent (skip news fronts, forums and the client's own pages; use fewer if fewer qualify and say so). For each, record position, page type, word count, H2 list, main asset, unique elements (original data, worked examples, calculators, visuals, a stated method, named experts), how sources are cited, visible updated date, FAQ and schema types. Read pages with WebFetch or a browser tool; if a page blocks both, mark its column "partial".

| Element | Audited page | Comp 1 | Comp 2 | Comp 3 | Comp 4 | Comp 5 | Priority |

Priority: High when four or more competitors have it and the page does not; Medium at two or three; Low at one; Emerging when none has it but the results page or sub-questions show demand. Add one line per competitor naming its angle. Every High row is addressed in the draft or skipped with a reason.

## 2e. Related terms and entities

**Terms.** With the Ahrefs or Semrush connector, pull the terms the top results also rank for and the terms they frequently mention (for Ahrefs, `keywords-explorer-related-terms` and `content-helper-topics`; for Semrush, its related keywords reports). Keep the 15 to 20 most relevant of each, drop brand-only and off-topic terms and mark each covered, partial or missing on the page. These are coverage checks, not density targets: one natural mention in the right section is enough, and a missing term usually signals a missing subtopic.

**Entities.** The named things a page is about: companies, products, people, standards, places and concepts. Extract them from the audited page and the five competitors. If the Google Cloud Natural Language API (v1 `analyzeEntities`, which returns salience) is available to the user, use it; otherwise list entities yourself and label the output "model-extracted, no salience scores". Flag entities three or more competitors name that the page does not (High at four or five, Medium at three), and entities the page mentions in passing that competitors treat as a main subject. Drop competitors' own brands and customers. Add a missing entity only with a real fact about it, never as a name dropped into a sentence.

## 2f. The page's own queries

From Search Console (or Ahrefs or Semrush organic keywords for the URL as a fallback): impressions, clicks, CTR and average position for the last three months, plus every query with an impression (up to 1,000 rows), saved as `page_queries.csv`. Map each query to the section that best answers it (score it against each section's text with `scripts/passage_score.py`; mark it unmapped below roughly 0.30 on the embedding method). Save as `section_query_map.json`. The cut step uses this so a cut never loses a query that brings clicks.

## 2g. Sub-questions

List the questions a searcher, or an AI answer engine breaking the query into parts, would need answered: People Also Ask, related searches, headings the competitors share, follow-up questions the AI Overview raises and the sub-questions you would expect for the query. Write each as a natural question. Keep 8 to 15. Each one either maps to a section of the page or becomes a content gap in Step 3.

## 2h. Passage scoring

Pick the 5 to 8 most important sub-questions. Score the page's best passage for each, and the AI Overview's cited passage where one exists, with:

Use your code tool. Split the page into passages (one per heading section, or per paragraph where sections are long) and compare each to the sub-question:

- **Preferred:** cosine similarity between sentence embeddings, where an embedding library is already available in your environment.
- **Fallback:** cosine similarity between TF-IDF vectors of the question and each passage (lowercased words, English stop words removed), fit on the question, the page's passages and the cited passage together.

Say which method ran. Use scores to compare passages against each other and against the cited passage. They are evidence to record, not pass marks: revise a passage once if it scores weak and the revision also reads better, and never keep rewording to chase a number.

Flag pairs of sections that score very close to each other on the same sub-question: they compete instead of covering different ground.

## 2i. Expert quotes

Find two to four quotes from named, credentialed people that say something specific (a number, a mechanism, a definition, a prediction) about the topic, preferably from the last 18 months. A source clears the bar if they are a named researcher, a senior operator at a relevant company, the author of a widely cited report or book, a senior analyst at a research firm, a regulator or official or a named journalist with a long beat on the topic. Anonymous posts, unnamed insiders, generic agency blogs and competitors' marketing do not clear it.

Capture verbatim text, full name, title and organization, the publication or venue, the date and the direct URL where the quote can be verified. If fewer than two clear the bar after a real search, say so instead of padding.

## 2j. Internal link donors

Pull the site's top 25 to 50 pages by organic traffic (Ahrefs or Semrush top pages; Search Console pages as a fallback). For the ten closest in topic to the audited page, record the keywords each already ranks for, with position. Score each donor's title and description against the audited page's target keyword with `scripts/passage_score.py` and tag it high, medium or low match. High and medium donors feed the link plan in Step 3; low ones are skipped, since forcing links between unrelated pages weakens both.

Save as `link_donors.json`: url, traffic, match, keywords it ranks for.
