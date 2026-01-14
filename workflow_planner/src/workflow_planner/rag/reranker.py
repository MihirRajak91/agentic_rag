"""Optional reranker placeholder."""

from __future__ import annotations


def rerank(query: str, docs: list[str]) -> list[str]:
    """Identity rerank for now."""
    return docs
