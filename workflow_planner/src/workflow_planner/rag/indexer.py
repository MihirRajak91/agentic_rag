"""Offline index build helpers."""

from __future__ import annotations

import json
from pathlib import Path


def iter_raw_sources(raw_dir: Path) -> list[Path]:
    """Collect raw source files from a directory."""
    if not raw_dir.exists():
        return []
    return [path for path in raw_dir.rglob("*") if path.is_file()]


def collect_prompt_documents(prompts_dir: Path) -> tuple[list[str], list[str], list[dict[str, str]]]:
    """Collect prompt rule modules and catalog entries for indexing."""
    documents: list[str] = []
    ids: list[str] = []
    metadatas: list[dict[str, str]] = []

    rules_dir = prompts_dir / "rules"
    if rules_dir.exists():
        for path in sorted(rules_dir.glob("*.md")):
            content = path.read_text(encoding="utf-8").strip()
            if not content:
                continue
            doc_id = f"rule:{path.stem}"
            documents.append(content)
            ids.append(doc_id)
            metadatas.append({"type": "rule", "name": path.stem})

    catalogs_dir = prompts_dir / "catalogs"
    if catalogs_dir.exists():
        for path in sorted(catalogs_dir.glob("*.json")):
            try:
                items = json.loads(path.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                continue
            if not isinstance(items, list):
                continue
            for item in items:
                if not isinstance(item, dict):
                    continue
                doc_id = f"catalog:{path.stem}:{item.get('id', len(ids))}"
                documents.append(json.dumps(item, ensure_ascii=True))
                ids.append(doc_id)
                metadatas.append({"type": "catalog", "name": path.stem})

    return documents, ids, metadatas
