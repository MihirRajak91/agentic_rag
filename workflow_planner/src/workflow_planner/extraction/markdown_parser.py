"""Regex-based extraction helpers for markdown blocks."""

from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass
class Section:
    title: str
    body: str


SECTION_RE = re.compile(r"^#+\s+(?P<title>.+)$", re.MULTILINE)


def extract_sections(markdown: str) -> list[Section]:
    """Extract top-level markdown sections by headers."""
    matches = list(SECTION_RE.finditer(markdown))
    if not matches:
        return []

    sections: list[Section] = []
    for idx, match in enumerate(matches):
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(markdown)
        body = markdown[start:end].strip()
        sections.append(Section(title=match.group("title").strip(), body=body))
    return sections
