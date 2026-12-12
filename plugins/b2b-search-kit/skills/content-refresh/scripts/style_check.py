#!/usr/bin/env python3
"""Check a text deliverable against references/writing-rules.md.

Usage: python3 style_check.py <file> [<file> ...]

FIX lines are rule breaks to fix. REVIEW lines are candidates to read by hand:
rewrite them only if they match a pattern in writing-rules.md.
Works on .md, .html, .txt and .json. For a .docx, check the text you wrote
into it (for example the markdown or JSON you built it from).
"""
import re
import sys

BANNED = [
    'delve', 'navigate the', 'leverage', 'robust', 'comprehensive', 'seamless',
    'holistic', 'transformative', 'tapestry', 'realm', 'ever-evolving',
    'cutting-edge', 'game-chang', "it's worth noting", 'in today', 'in an era',
    'in conclusion', 'that said,', 'importantly,', 'moreover,', 'furthermore,',
    'indeed,', 'crucially,', 'best-in-class', 'state-of-the-art', 'world-class',
]

STRUCTURAL = [
    ('participle tail', r',\s(making|ensuring|allowing|enabling|helping|highlighting|underscoring|reflecting|showcasing)\s'),
    ('contrast reframe', r"\b(isn't|is not|aren't|wasn't|it's not|not just|not only)\b[^.?!\n]{0,60}[,;.]\s*(it's|it is|they're|but|rather)\b"),
    ('not because', r'\bnot because\b'),
    ('colon reveal', r"(?im)(?:^|[.!?]\s+)(?:the|here's the|one|that's the)\s+(result|catch|fix|answer|kicker|truth|thing|reason|secret|takeaway|point|problem|upshot)\s?:"),
    ('self-answered question', r'(?m)(?:^|[.!]\s)[A-Z][^?\n]{0,40}\?\s+[A-Z][^.?!\n]{0,60}\.'),
    ('pseudo-cleft', r'\b[Ww]hat (makes|sets|matters|really matters|separates)\b[^.?!\n]{0,60}\bis\b'),
    ('significance inflation', r'\b(pivotal|testament to|plays a (key|crucial|vital|pivotal) role|marks a (shift|turning point)|underscores)\b'),
    ('copula avoidance', r'\b(serves as|stands as|boasts|features a|represents a)\b'),
    ('vague attribution', r'(?i)\b(experts (say|agree|note)|studies (show|suggest)|research (shows|suggests)|many (believe|say)|users love|it is widely (known|believed))\b'),
    ('hedge stack', r'\b(could|may|might) (potentially|possibly)\b'),
    ('false range', r"\bfrom [a-z]+(?: [a-z]+)? to [a-z]+(?: [a-z]+)?, |\bwhether you're\b"),
    ('announcement', r"(?i)\b(here's (what|how|why|the)|let's (dive|break|take|look|explore)|in this (guide|article|post)|read on|below,? we)\b"),
    ('stock closer', r'(?i)\b(the bottom line|in short,|final thoughts|key takeaway|the choice is yours|only time will tell)\b'),
    ('CTA question', r'(?i)\bready to [^?\n]{1,60}\?'),
    ('bold-label bullet', r'(?m)^\s*(?:[-*]|\d+\.)\s+\*\*[^*\n]{1,40}:?\*\*:?\s'),
    ('bold mid-sentence', r'[a-z,] \*\*[^*\n]{2,40}\*\* [a-z]'),
    ('weak link text', r'(?i)\[(click here|here|this (article|post|page|link)|read more|learn more)\]'),
    ('unquantified claim', r'(?i)\b(significantly|dramatically|drastically|vastly) (more|less|faster|better|higher|lower|improve[sd]?|reduce[sd]?)\b'),
    ('exclamation', r'(?<![<!])!(?=\s|$)'),
    ('emoji', '[\U0001F300-\U0001FAFF☀-➿]'),
]


def strip_markup(text):
    text = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', text)
    text = re.sub(r'<[^>]+>', ' ', text)
    return text


def check(path):
    raw = open(path, encoding='utf-8', errors='replace').read()
    text = strip_markup(raw) if path.lower().endswith(('.html', '.htm')) else raw
    fixes, reviews = [], []
    if '—' in text:
        fixes.append(f'em dash ({text.count(chr(0x2014))})')
    if '--' in re.sub(r'(?m)^\s*-{3,}\s*$', '', text) and not path.lower().endswith(('.json', '.html', '.htm')):
        reviews.append('double hyphen: check it is not used as a dash')
    n = len(re.findall(r'\w, (and|or) \w', text))
    if n:
        reviews.append(f'possible serial comma (", and" / ", or"): {n}, check each list')
    low = text.lower()
    for term in BANNED:
        k = low.count(term)
        if k:
            fixes.append(f'banned phrase "{term}" ({k})')
    for label, pat in STRUCTURAL:
        for m in re.finditer(pat, text):
            s, e = max(0, m.start() - 40), min(len(text), m.end() + 40)
            reviews.append(f'[{label}] ...{text[s:e].strip()}...'.replace('\n', ' '))
    sents = [x.strip() for x in re.split(r'(?<=[.!?])\s+', text) if x.strip()]
    for i in range(len(sents) - 2):
        w = [s.split()[0].lower() for s in sents[i:i + 3] if s.split()]
        if len(w) == 3 and len(set(w)) == 1 and w[0] not in ('the', 'a', 'an', '|', '-', '*'):
            reviews.append(f'[anaphora] three sentences open with "{w[0]}": {sents[i][:60]}...')
    print(f'== {path}')
    for f in fixes:
        print(f'  FIX: {f}')
    for r in reviews:
        print(f'  REVIEW: {r}')
    if not fixes and not reviews:
        print('  CLEAN')
    return len(fixes)


if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
        sys.exit(__doc__)
    total = sum(check(p) for p in sys.argv[1:])
    sys.exit(1 if total else 0)
