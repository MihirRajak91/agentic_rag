"""Retrieval entrypoints for prompt building."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from workflow_planner.rag.store_chroma import ChromaStore


def retrieve_from_store(query: str, store: ChromaStore, top_k: int = 5) -> list[str]:
    """Fetch relevant slices for a query from chroma."""
    return store.search(query, top_k=top_k)


def retrieve_rule_modules(intents: set[str], prompts_dir: Path) -> list[str]:
    """Load rule modules matching known intents."""
    rules_dir = prompts_dir / "rules"
    modules: list[str] = []
    for intent in sorted(intents):
        path = rules_dir / f"{intent}.md"
        if path.exists():
            modules.append(path.read_text(encoding="utf-8").strip())
    return modules


def retrieve_catalog_slices(query: str, prompts_dir: Path, limit: int = 6) -> list[str]:
    """Load catalog items that match the query tokens."""
    catalogs_dir = prompts_dir / "catalogs"
    if not catalogs_dir.exists():
        return []

    tokens = {token.lower() for token in query.split() if token.strip()}
    results: list[str] = []
    for catalog_path in catalogs_dir.glob("*.json"):
        catalog_name = catalog_path.stem
        try:
            items = json.loads(catalog_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        if not isinstance(items, list):
            continue
        for item in items:
            if not isinstance(item, dict):
                continue
            if _matches_tokens(tokens, item):
                results.append(f"{catalog_name}: {json.dumps(item, ensure_ascii=True)}")
            if len(results) >= limit:
                return results
    return results


def _matches_tokens(tokens: set[str], item: dict[str, Any]) -> bool:
    if not tokens:
        return True
    for value in item.values():
        if isinstance(value, str) and any(token in value.lower() for token in tokens):
            return True
    return False
