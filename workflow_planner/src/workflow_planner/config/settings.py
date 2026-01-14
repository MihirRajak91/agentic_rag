"""App settings loaded from env."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Settings:
    openai_api_key: str
    openai_model: str
    rag_index_dir: Path
    rag_raw_dir: Path
    rag_collection: str


def load_settings() -> Settings:
    """Load settings with simple defaults."""
    return Settings(
        openai_api_key=os.getenv("OPENAI_API_KEY", ""),
        openai_model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        rag_index_dir=Path(os.getenv("RAG_INDEX_DIR", "data/rag/index")),
        rag_raw_dir=Path(os.getenv("RAG_RAW_DIR", "data/rag/raw")),
        rag_collection=os.getenv("RAG_COLLECTION", "workflow-planner"),
    )
