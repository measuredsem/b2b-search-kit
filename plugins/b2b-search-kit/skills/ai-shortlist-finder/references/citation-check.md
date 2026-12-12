# Finding the pages Google and AI engines cite

Run the sources in this order and merge results by URL. Check each tool's schema before calling it.

## 1. Google results and AI Overview sources

With the Ahrefs connector: `serp-overview` per query (country `us` unless told otherwise), `top_positions` 20, selecting position, url, title, type and domain rating. Rows whose type includes `ai_overview_sitelink` are pages cited in the AI Overview (they all show position 1); rows typed `organic` are the blue links, and `discussion` rows are forum threads worth logging separately. The tool returns JSON only. Traffic and referring-domain columns cost extra API units per row, so add them only for the shortlist. Call Ahrefs' `doc` tool first for the schema. The Semrush connector's SERP tools work the same way.

Without a connector: WebSearch per query, and a browser tool on `https://www.google.com/search?q=<query>&hl=en&gl=us` for the AI Overview and its sources.

## 2. AI answer sources from a tracker

- **Ahrefs Brand Radar:** the cited pages tools with the engines wanted as `data_source`, the brand and three to five competitors, filtered to questions containing the category term. Custom prompts need a Brand Radar report id; Ahrefs' own prompt index costs units per row.
- **ZipTie:** find the project, then the competitor citation and sources tools for URLs cited where competitors appear.
- **Peec AI:** its sources or citations tools for the project and period.

## 3. Live check, logged out

For the 15 to 25 highest-value queries, with a browser tool:

- ChatGPT: `https://chatgpt.com/?hints=search&q=<query>` while logged out; read the sources the answer cites.
- Google AI Overview: `https://www.google.com/search?q=<query>&hl=en&gl=us`.

One run per query is a sample, not a measurement; say so in the output. Never sign in on the user's behalf and never solve a CAPTCHA. If a page asks for either, skip that check and note it.

## 4. Title searches

To find lists outside the top 20 (WebSearch, or a browser tool when operators must be exact):

- `intitle:best "<category>"`, `allintitle: best <category> for <audience>`
- `intitle:alternatives "<competitor>"`, `"<competitor> vs"`, `intitle:top "<category>"`
- `site:<publisher> intitle:best OR intitle:top` to pull every list from a publisher that appears more than once

## Recording a source

For every URL keep: query, the engines that cited it or the position it ranked, page type (listicle, comparison, review platform, directory, community thread, video, social post, news, vendor page, other), brands named, whether the brand is named, domain rating and estimated traffic if available, last updated date if shown and the date you checked.
