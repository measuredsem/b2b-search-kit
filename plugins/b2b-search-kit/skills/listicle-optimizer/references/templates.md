# Paste-ready blocks

These are starting points. **Tailor every one to the actual page**, real names, real ranking order,
real categories, real pricing where public. Replace every `[bracket]`. If a value genuinely isn't
available, leave a clearly-marked gap (e.g. `[fill from vendor pricing page]`) rather than inventing it.

Contents: 1) Author + dates · 2) Honest framing + disclosure · 3) TL;DR / our-pick box · 4) Methodology ·
5) "What to look for" · 6) Per-tool template · 7) FAQ · 8) JSON-LD schema · 9) Essay → ranked-list scaffold.

---

## 1. Author + dates (place directly under the H1)

```
By [Author Name], [Title / credential, e.g. Head of Security Research] at [Publisher]
Published: [DD Month YYYY]  ·  Last updated: [DD Month YYYY]  ·  [N] min read
Reviewed for accuracy by [the team / named reviewer].
```

Make the dates a single source of truth, the same published/updated dates must appear in any
widget, byline, and schema. Remove conflicting timestamps.

---

## 2. Honest framing + disclosure (replaces a "we're #1" intro)

Use when the publisher's own product is in the list. The goal is **not** a forced "we ranked everything and we
won". That increasingly gets cited but not recommended, and boosts the rivals you list. Disclose, drop any
fake objectivity, and frame honestly. Two variants:

**Honest-framing intro (preferred):**
```
We're [Publisher], and we make one of the [tools] listed here. We haven't tested every
option. Instead we lay out what matters when choosing, who each tool is for, and where
ours fits (and where it doesn't). If [Publisher] isn't the right fit, [Competitor A] and
[Competitor B] are strong alternatives.
```

**Short disclosure note (if you keep a near-objective tone):**
```
Transparency note: [Publisher] publishes this guide and is one of the [tools] ranked in it.
We link to each vendor's own site so you can verify, and we say where a competitor is the
better fit. We haven't independently tested every option.
```

---

## 3. TL;DR / "our pick" box (first thing under the intro)

The most-quoted block in AI Overviews. Keep it short and scannable.

```
The short version ([year]):
• Best overall / [primary category]: [Tool] ([one-line why]). [Disclosure ref if self-ranked.]
• Best [secondary category, e.g. free / open-source]: [Tool].
• Best for [specific use case or buyer]: [Tool].
• Cheapest entry point: [Tool].
Full [N]-tool comparison below.
```

---

## 4. "How we evaluated" methodology (short section above the comparison table)

```
How we evaluated. We compared [N] [tools] across [K] dimensions: [dimension 1], [dimension 2],
[dimension 3], [dimension 4], [dimension 5], and pricing transparency. Inputs: vendor
documentation, current public pricing, [independent benchmarks, e.g. name them], and
[verified reviews]. Last reviewed [Month YYYY]; we re-check this guide [cadence].
```

---

## 5. "What to look for" buyer criteria (if missing)

A short section, one short paragraph or bullet per criterion, teaching the reader how to choose.
Mirror the dimensions named in the methodology so the page is internally consistent. End each
criterion by explaining *why it matters for the buyer's decision*, not just what it is.

---

## 6. Consistent per-tool template (apply to every entry)

```
### [Rank]. [Tool name]
Type: [category]  ·  Pricing: [public price / "Custom"]  ·  Best for: [one buyer/use case]
Link: [vendor's own site]

[2–3 sentence neutral overview.]

Standout features: [3–5 bullets]
Pros: [2–4 honest pros]
Cons: [at least one real con, including for the publisher's own product]
```

Rebalance any lopsided entries: if the publisher's own tool has many pros and one flattering con
while rivals get harsh cons, even it out. Each rival needs at least one genuine, plainly-stated strength.

---

## 7. FAQ block (5–12 real buyer questions)

Use questions a buyer actually types. Keep answers to 40–60 words, direct answer first and neutral in tone. `FAQPage` markup
(block 8) is optional. Good seeds:

```
- What's the difference between [category] and [adjacent category]?
- How much do [tools] cost?
- Which [tool] is best for [common use case]?
- Is [free/open-source option] good enough for production?
- How do I evaluate [tools] before buying?
- [Two or three more drawn from the page's actual subject.]
```

---

## 8. JSON-LD schema (add to `<head>`; validate in Google's Rich Results Test)

Ship the Article and ItemList blocks. The FAQPage block is optional: Google no longer shows FAQ rich
results, so include it only if the publisher wants it, and never present it as a ranking or click win. Fill brackets from the page; don't invent values.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "[Page H1]",
  "datePublished": "[YYYY-MM-DD]",
  "dateModified": "[YYYY-MM-DD]",
  "author": { "@type": "Person", "name": "[Author]", "jobTitle": "[Title]" },
  "publisher": { "@type": "Organization", "name": "[Publisher]",
    "logo": { "@type": "ImageObject", "url": "[logo URL]" } }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    { "@type": "Question", "name": "[Q1]",
      "acceptedAnswer": { "@type": "Answer", "text": "[A1]" } }
    /* one object per FAQ */
  ]
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "ItemList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "[Tool 1]", "url": "[vendor URL]" }
    /* one per ranked tool, in order */
  ]
}
</script>
```

---

## 9. Essay → ranked-list scaffold

When a page ranks for a "best/top [X]" query but is actually a narrative essay with no list, the highest-value
fix is structural: lead with a real ranked list, then keep the essay as a closing "why this is hard / what to
watch for" section. Each entry should follow the per-tool template (block 6). Skeleton:

```
Best [X] ([year])
1. [Tool]: [one-line best-for + key fact]. [access note: free tier, trial or demo]
2. [Tool]: …
…
N. [Publisher's own tool]: [best-for] (disclosure: see note above).
```

Then add: a comparison table across the entries, outbound links to each tool and the schema from block 8.
Verify every factual claim (versions, capabilities, prices) before publishing.

Finally, remember the page is only half the job: it can earn a **citation**, but getting **recommended** in AI
answers depends on off-page authority (referring domains, third-party mentions). Pair every listicle upgrade
with a plan to earn real mentions and links, and don't force-rank the brand #1.
