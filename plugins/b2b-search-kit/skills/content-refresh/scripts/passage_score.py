#!/usr/bin/env python3
"""Rough relevance score between a question and one or more passages.

Usage:
    python3 passage_score.py --query "how much does a virtual data room cost" \
        --passage "Section A text" --passage "Section B text" [--competitor "cited text"]
    python3 passage_score.py --query "..." --file passages.json   # {"Heading": "text", ...}
    python3 passage_score.py --query "..." --file page.md          # split by heading or paragraph

Uses a sentence-embedding model (sentence-transformers, all-MiniLM-L6-v2) when it
is installed and the model can be downloaded. Otherwise it falls back to TF-IDF
cosine similarity, which only measures shared vocabulary. The output says which
method ran. Treat scores as a diagnostic for comparing passages against each
other, never as a target: a passage that answers the question clearly and reads
well ships whatever its number.
"""
import argparse
import json
import math
import re
import sys
from collections import Counter


def embed_scores(query, passages):
    try:
        from sentence_transformers import SentenceTransformer
        import numpy as np
        model = SentenceTransformer("all-MiniLM-L6-v2")
        vecs = model.encode([query] + passages)
        q = vecs[0]
        return [float(np.dot(q, v) / (np.linalg.norm(q) * np.linalg.norm(v))) for v in vecs[1:]], "embeddings (all-MiniLM-L6-v2)"
    except Exception:
        return None, None


def tokens(t):
    return [w for w in re.findall(r"[a-z0-9]+", t.lower()) if len(w) > 2]


def tfidf_scores(query, passages):
    docs = [tokens(query)] + [tokens(p) for p in passages]
    n = len(docs)
    df = Counter(w for d in docs for w in set(d))
    idf = {w: math.log((1 + n) / (1 + c)) + 1 for w, c in df.items()}

    def vec(d):
        c = Counter(d)
        return {w: (1 + math.log(k)) * idf[w] for w, k in c.items()}

    def cos(a, b):
        dot = sum(a[w] * b.get(w, 0) for w in a)
        na = math.sqrt(sum(x * x for x in a.values()))
        nb = math.sqrt(sum(x * x for x in b.values()))
        return dot / (na * nb) if na and nb else 0.0

    q = vec(docs[0])
    return [cos(q, vec(d)) for d in docs[1:]], "TF-IDF word overlap (fallback; rough)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--query", required=True)
    ap.add_argument("--passage", action="append", default=[])
    ap.add_argument("--file")
    ap.add_argument("--competitor")
    ap.add_argument("--no-embed", action="store_true")
    a = ap.parse_args()
    labels, texts = [], []
    if a.file:
        raw = open(a.file, encoding="utf-8", errors="replace").read()
        try:
            items = json.loads(raw).items()
        except ValueError:
            # plain text or markdown: one passage per heading block, else per paragraph
            blocks = re.split(r"\n(?=#{1,6} )", raw) if re.search(r"^#{1,6} ", raw, re.M) else re.split(r"\n\s*\n|\n", raw)
            items = []
            for b in blocks:
                b = b.strip()
                if len(b.split()) >= 8:
                    first = b.splitlines()[0].lstrip("# ").strip()
                    items.append((first[:60], b))
        for k, v in items:
            labels.append(k)
            texts.append(v)
    for i, p in enumerate(a.passage, 1):
        labels.append(f"passage {i}")
        texts.append(p)
    if a.competitor:
        labels.append("competitor citation")
        texts.append(a.competitor)
    if not texts:
        sys.exit("Give at least one --passage or --file.")
    scores, method = (None, None) if a.no_embed else embed_scores(a.query, texts)
    if scores is None:
        scores, method = tfidf_scores(a.query, texts)
    print(f"# method: {method}")
    print(f"# query: {a.query}")
    ranked = sorted(zip(labels, scores), key=lambda x: -x[1])
    for lab, s in ranked[:25]:
        print(f"{s:6.3f}  {lab}")
    if len(ranked) > 25:
        print(f"# {len(ranked) - 25} lower-scoring passages not shown")
    print("# compare passages with each other; do not chase a number")


if __name__ == "__main__":
    main()
