"""Offline index build command placeholder."""

from __future__ import annotations

from pathlib import Path

from workflow_planner.rag.indexer import iter_raw_sources


def main() -> None:
    raw_dir = Path("data/rag/raw")
    sources = iter_raw_sources(raw_dir)
    print(f"Found {len(sources)} raw sources in {raw_dir}")


if __name__ == "__main__":
    main()
