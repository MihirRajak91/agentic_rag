"""Prompt assembly utilities."""

from __future__ import annotations

from pathlib import Path

from workflow_planner.config.settings import load_settings
from workflow_planner.rag.retriever import (
    retrieve_catalog_slices,
    retrieve_from_store,
    retrieve_rule_modules,
)
from workflow_planner.rag.store_chroma import ChromaStore

PROMPTS_DIR = Path(__file__).resolve().parent / "prompts"


def _read_text(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8").strip()


def build_prompt(user_request: str, intents: set[str]) -> str:
    """Assemble prompt from core modules, retrieved rules, and catalogs."""
    parts: list[str] = []

    parts.append(_read_text(PROMPTS_DIR / "backstory.md"))
    parts.append(_read_text(PROMPTS_DIR / "core" / "identity.md"))
    parts.append(_read_text(PROMPTS_DIR / "core" / "planner_policy.md"))
    parts.append(_read_text(PROMPTS_DIR / "core" / "output_contract.md"))

    settings = load_settings()
    retrieved: list[str] = []
    store = ChromaStore.from_dir(settings.rag_index_dir, settings.rag_collection)
    if store.has_documents():
        retrieved = retrieve_from_store(user_request, store, top_k=6)
    if retrieved:
        parts.append("Retrieved context:\n" + "\n\n".join(retrieved))
    else:
        parts.extend(retrieve_rule_modules(intents, PROMPTS_DIR))
        parts.extend(retrieve_catalog_slices(user_request, PROMPTS_DIR))

    if intents:
        parts.append("Intent flags: " + ", ".join(sorted(intents)))
    parts.append("User request:\n" + user_request)

    return "\n\n".join([part for part in parts if part])
