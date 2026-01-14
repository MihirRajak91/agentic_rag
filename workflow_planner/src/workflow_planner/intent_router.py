"""Regex + keyword intent routing."""

from __future__ import annotations

import re

INTENT_PATTERNS: dict[str, list[re.Pattern[str]]] = {
    "user_mgmt": [
        re.compile(r"\\buser\\b", re.IGNORECASE),
        re.compile(r"\\baccount\\b", re.IGNORECASE),
        re.compile(r"\\bprofile\\b", re.IGNORECASE),
    ],
    "data_extraction": [
        re.compile(r"\\bextract\\b", re.IGNORECASE),
        re.compile(r"\\bparse\\b", re.IGNORECASE),
        re.compile(r"\\bscrape\\b", re.IGNORECASE),
        re.compile(r"\\bdata\\b", re.IGNORECASE),
    ],
    "loops": [
        re.compile(r"\\bloop\\b", re.IGNORECASE),
        re.compile(r"\\brepeat\\b", re.IGNORECASE),
        re.compile(r"\\bfor each\\b", re.IGNORECASE),
    ],
    "conditions": [
        re.compile(r"\\bif\\b", re.IGNORECASE),
        re.compile(r"\\bcondition\\b", re.IGNORECASE),
        re.compile(r"\\bwhen\\b", re.IGNORECASE),
    ],
    "formula": [
        re.compile(r"\\bformula\\b", re.IGNORECASE),
        re.compile(r"\\bcalculate\\b", re.IGNORECASE),
        re.compile(r"\\bcompute\\b", re.IGNORECASE),
    ],
    "static_dynamic": [
        re.compile(r"\\bstatic\\b", re.IGNORECASE),
        re.compile(r"\\bdynamic\\b", re.IGNORECASE),
        re.compile(r"\\bconfig\\b", re.IGNORECASE),
    ],
    "direct_actions": [
        re.compile(r"\\bdelete\\b", re.IGNORECASE),
        re.compile(r"\\bupdate\\b", re.IGNORECASE),
        re.compile(r"\\bcreate\\b", re.IGNORECASE),
    ],
}


def route_intent(user_request: str) -> set[str]:
    """Return a set of intent flags based on keywords."""
    intents: set[str] = set()
    for intent, patterns in INTENT_PATTERNS.items():
        if any(pattern.search(user_request) for pattern in patterns):
            intents.add(intent)
    return intents
