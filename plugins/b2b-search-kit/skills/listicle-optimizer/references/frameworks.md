# The 7 listicle frameworks that win AI Overview and LLM citations

These are the listicle shapes that get pulled into AI Overviews and LLM citations most
frequently. Every audit classifies the page against them; every rewrite targets a deliberate
stack of them. The common thread: LLMs cite pages that hand them something extractable, a
superlative with a qualifier, a concrete number, a table row, a definitional paragraph, and
skip pages that make them work for it.

## The frameworks

**1. The Definitive Ranked List.**
"The 7 Best X for Y in 2026", number in the title, clear ranking criteria stated upfront, and
one winner per use case ("best for beginners", "best free option", "best overall"). LLMs love
extractable superlatives with qualifiers, and Google does too. A list where every item is just
"great" gives a model nothing to quote; "best free option for teams under 10" is a ready-made
answer.

**2. The Stat-Anchored List.**
Every item is paired with at least one specific number: a price, a benchmark result, a
percentage, a user count. LLMs cite content that gives them concrete figures to repeat. Vague
lists get skipped. (Numbers must be real and sourced, see the honesty rules; a fabricated
stat is worse than no stat.)

**3. The Comparison Table Listicle.**
The list items plus an actual table with consistent columns (price, key feature, best for).
Structured data is the easiest thing for a model to parse and reproduce, the table is
routinely the single most-cited element on the page. Real values in the cells, not just
checkmarks.

**4. The Question-Header List.**
Each item framed as the exact question people ask ("Is [tool] worth $[price] a month?"). Matches
query intent directly, so retrieval systems surface it. Best when the query cluster around the
topic is question-shaped (check PAA and fan-out queries); clumsy when forced onto a simple
"best X" head term.

**5. The Criteria-First List.**
Opens with "How we evaluated", the dimensions scored, the inputs used, when it was last
reviewed. Methodology signals trustworthiness, and LLMs preferentially cite sources that
explain their reasoning. (This is also scorecard criterion 5; here it is a structural opening
move, not just a trust box.)

**6. The Contrarian Cut-Down.**
"10 Popular X That Aren't Worth It (And 3 That Are)". Negative claims are rare and specific,
so they are disproportionately quotable. Use when the brand can defend the negatives with
evidence; every cut needs a stated, factual reason or it reads as a hit piece.

**7. The Definition + List Hybrid.**
Lead with a crisp 2–3 sentence definition of the category before listing. Models often grab
that definitional paragraph near-verbatim as the answer, with the list as support. The
definition must stand alone: subject, what it is, what it is for, no throat-clearing before
it.

## The rules that matter more than the format

Whichever frameworks the page uses, these four structural rules apply. LLMs cite pages that
have fast answers and clean structures, like Google, they want to crawl as little as
possible while getting the answer they think will satisfy the user.

1. **Direct answer in the first 60 words** of the page and of each major section's opening
   paragraph. State the answer, then support it.
2. **Consistent H2/H3 structure per item.** Every entry follows the same heading pattern and
   the same internal field order. Inconsistent structure breaks machine parsing.
3. **A dated "last updated" line**, visible near the top, consistent with the schema's
   `dateModified` and with any year in the title.
4. **An FAQ block** with real buyer questions and short, direct answers. `FAQPage` markup is
   optional: Google no longer shows FAQ rich results, so the value is in the questions themselves
   (People Also Ask and AI follow-ups), not the markup.

## Classifying and choosing the target stack

1. **Identify what the page is now.** Which of the 7 frameworks does it already use, even
   partially? Quote the evidence (title shape, table presence, header style, opening block).
2. **Identify what wins the query.** Check the pages ranking for the target query and any AI
   Overview: which frameworks do the winners stack?
3. **Pick the target stack.** Most winning pages combine 2–4 compatible frameworks. Natural
   stacks:
   - Ranked List + Comparison Table + Criteria-First + Definition Hybrid, the default for
     "best [category]" queries.
   - Question-Header + Stat-Anchored + FAQ: for question-shaped query clusters and
     "is X worth it" intent.
   - Contrarian Cut-Down + Stat-Anchored + Criteria-First: for saturated categories where
     every competitor runs the same ranked list.
   Stat-anchoring (framework 2) and the four structural rules are not optional garnish, they
   apply to every stack.
4. **Rewrite to the stack.** The default deliverable is the full rewritten listicle with the
   target stack implemented end to end, not a list of suggestions (see SKILL.md workflow
   step 4).
