"""Optional rank-bm25 wrapper."""

from __future__ import annotations

from rank_bm25 import BM25Okapi


def rank(query: str, docs: list[str], top_k: int = 5) -> list[str]:
    """Return the top-k docs for a query using BM25."""
    if not docs:
        return []
    corpus = [doc.split() for doc in docs]
    bm25 = BM25Okapi(corpus)
    scores = bm25.get_scores(query.split())
    ranked = sorted(zip(docs, scores), key=lambda item: item[1], reverse=True)
    return [doc for doc, _score in ranked[:top_k]]
