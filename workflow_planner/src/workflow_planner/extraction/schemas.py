"""Optional pydantic schemas for extraction outputs."""

from __future__ import annotations

from pydantic import BaseModel


class ExtractedSection(BaseModel):
    title: str
    body: str
