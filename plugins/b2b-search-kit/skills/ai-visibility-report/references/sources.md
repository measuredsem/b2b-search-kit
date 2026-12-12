# Pulling AI answers

Check each tool's schema before calling it, and page through every result. Save raw answers to a file as they arrive.

## ZipTie connector

1. `whoami`, then `list_projects` to find the project.
2. `list_tags` for the Branded tag and topic tags; `list_prompts` (with `tag_ids` or `exclude_tag_ids`) for the prompt set and each prompt's tags.
3. `list_check_cycles` for check numbers and dates.
4. `list_check_answers` with `check_no` for the latest check and again for the previous one (or `latest=true`). It pages by cursor: pass `next_cursor` back until it is null. Each item carries every engine's full answer text, brand and citation flags, sentiment and the brands named. Use `_save_result_to_file` and process the files with code.
5. Engines with `failed` true become `status: "Failed"`; engines with no row become `No answer`.
6. A page of 25 items can pass 1 MB because each carries up to seven full answers, so save to a file and parse it with code rather than reading it.

A starting map from ZipTie's fields to the tiers, which you then confirm against the answer text: the client is `favored_brand` (Top pick); in `brands` with `prominence` primary (Recommended); in `brands` otherwise, near the top of `order_of_mention` (Listed) or further down (Mentioned); absent from `brands` (Not named). Each brand's `details` carry short summaries with a sentiment; they point you to the sentences worth reading, but `statements.json` needs the verbatim sentence from `response_text`.

ZipTie's own mention and sentiment flags are a useful cross-check, but classify tiers and statements yourself from the answer text with `method.md`, so the report reads the same whatever the source.

## Peec AI connector

Use its prompts, chats or responses tools for the period, filtered to the project, and read the full response text for each prompt and model. Map its model names to engine names once and keep them.

## Ahrefs Brand Radar connector

`brand-radar-ai-responses-entities` with `data_source` set to the engines wanted (for example `["chatgpt", "perplexity", "google_ai_overviews", "google_ai_mode"]`), `brands` and `competitors` filled in, and a `report_id` when the user has a Brand Radar report with custom prompts (Ahrefs' own prompt index costs API units per row). Call Ahrefs' `doc` tool first for the input schema. Brand Radar samples prompts rather than tracking a fixed set on a schedule, so say so in the method section and treat week-over-week change with extra care.

## Another tracker's export

Any CSV or JSON with prompt, engine, date and full answer text works. Map columns once and note the source.

## By hand

When there is no tracker: run each prompt once per engine, logged out, in a fresh session, and save the full answer and date. With a browser tool, use for example `https://chatgpt.com/?hints=search&q=<prompt>` and `https://www.google.com/search?q=<prompt>&hl=en&gl=us`. Never sign in on someone's behalf and never solve a CAPTCHA; skip that check and note it. One run per prompt is a sample, so a by-hand report is a snapshot, not a trend line, until it has a few checks behind it.
