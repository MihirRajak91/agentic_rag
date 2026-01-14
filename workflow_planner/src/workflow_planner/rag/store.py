"""Vector store wrapper placeholder."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class VectorStore:
    """Minimal in-memory store stub."""
    documents: list[str]

    def search(self, query: str, top_k: int = 5) -> list[str]:
        # TODO: replace with embeddings + vector search.
        return self.documents[:top_k]
