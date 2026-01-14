"""Chromadb wrapper (no langchain)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import chromadb


@dataclass
class ChromaStore:
    """Minimal chroma wrapper for persistence + retrieval."""

    collection: chromadb.Collection

    @classmethod
    def from_dir(cls, index_dir: Path, collection_name: str) -> "ChromaStore":
        client = chromadb.PersistentClient(path=str(index_dir))
        collection = client.get_or_create_collection(collection_name)
        return cls(collection=collection)

    def add(self, ids: list[str], documents: list[str], metadatas: list[dict[str, str]]) -> None:
        if not documents:
            return
        self.collection.add(ids=ids, documents=documents, metadatas=metadatas)

    def search(self, query: str, top_k: int = 5) -> list[str]:
        results = self.collection.query(query_texts=[query], n_results=top_k)
        documents = results.get("documents", [[]])
        return [doc for doc in documents[0] if doc]

    def has_documents(self) -> bool:
        return self.collection.count() > 0
