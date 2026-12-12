# Data files

All files are JSON, in one folder. Run the checks at the end of this file before building the report.

## client.json

```json
{
  "client": "Larkpost",
  "brands": ["Larkpost", "Larkpost Inbox"],
  "competitors": ["Mailwren", "Postharbor", "Sendloft"],
  "prepared_by": "Your company",
  "data_source": "ZipTie, weekly checks",
  "next_check": "2026-12-14",
  "credit": true
}
```

`brands` lists every name that counts as the client (products, former names). `credit` false removes the method credit line. `prepared_by` appears in the footer.

## groups.json

```json
[
  {"group": "All prompts", "kind": "All", "order": 0},
  {"group": "Branded", "kind": "Branded", "order": 1},
  {"group": "Unbranded", "kind": "Branded", "order": 2},
  {"group": "Alternatives", "kind": "Topic", "order": 3}
]
```

## answers.json

One row per prompt, engine and check:

```json
{
  "check_no": 7, "check_date": "2026-12-07",
  "prompt_id": "p12", "prompt": "best email tool for small sales teams",
  "group": "Alternatives", "branded": "Unbranded",
  "engine": "ChatGPT", "status": "Answered",
  "tier": "Recommended", "tier_rank": 3,
  "sentiment": "Positive",
  "favored": "Mailwren", "favored_is_client": false
}
```

- `status`: Answered, Failed or No answer.
- `tier` and `tier_rank`: Top pick 4, Recommended 3, Listed 2, Mentioned 1, Not named 0. Empty for rows that were not answered.
- `sentiment`: Positive, Neutral, Mixed or Negative when the brand is named; empty otherwise.
- `favored`: the brand the answer favors, empty if none. `favored_is_client` is true when it is one of `brands`.
- Engine names: ChatGPT, Gemini, Google AI Overviews, Google AI Mode, Perplexity, Copilot, Bing AI Overview, or whatever the source calls them, used consistently.

## statements.json

```json
{
  "check_no": 7, "engine": "Perplexity", "prompt": "is larkpost good for agencies",
  "brand": "Larkpost", "framing": "Qualifying",
  "text": "Larkpost works well for small teams, though agencies may find its client permissions limited.",
  "note": "Client permissions shipped in October; the answer cites a 2025 review."
}
```

`framing`: Critical, Inaccurate, Qualifying, Narrow positioning, Positive or Neutral. `text` is verbatim from the answer.

## notes.json

```json
{
  "headline": "Optional one-line takeaway to replace the generated one",
  "findings": [
    {"title": "Pricing answers skip Larkpost", "evidence": "0 of 16 pricing answers name it; Mailwren is favored in 11.", "action": "A public pricing page with plan comparisons could give engines something to cite."}
  ]
}
```

## Checks before building

- `client.json` has `client` and `brands`.
- `groups.json` includes `{"group": "All prompts", "kind": "All", "order": 0}`.
- Every answer has `check_no`, `check_date`, `prompt_id`, `prompt`, `engine` and `status`, and `status` is Answered, Failed or No answer.
- Every answered row has a `tier` from the method's tier table and a `tier_rank` that matches it (Not named 0 through Top pick 4), a `sentiment` that is blank or Positive, Neutral, Mixed or Negative, and no sentiment when the tier is Not named.
- Every answer's `group` exists in `groups.json`.
- Every statement has text and a `framing` from the method's framing table.

