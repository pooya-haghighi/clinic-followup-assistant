"""Keyword alert rules for patient replies (simulated demo).

This is simple, transparent keyword matching so a human can review a
reply sooner. It does not diagnose anything and must never replace a
clinic's own approved protocol: a real clinic defines and approves its
own keyword list. The default keywords below are illustrative examples
for the demo only.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable, Tuple

_LEVELS = ("urgent", "review")

_REPLACEMENTS = {
    "ي": "ی",
    "ك": "ک",
    "ة": "ه",
    "ؤ": "و",
    "إ": "ا",
    "أ": "ا",
    "ٰ": "",
    "‌": " ",  # ZWNJ -> space so "می‌شود" and "می شود" match alike
}


def normalize_fa(text: str) -> str:
    """Normalise Persian/Arabic spelling variants for matching."""
    for source, target in _REPLACEMENTS.items():
        text = text.replace(source, target)
    text = re.sub(r"[ً-ٰٟ]", "", text)  # Arabic diacritics
    return re.sub(r"\s+", " ", text).strip().lower()


@dataclass(frozen=True)
class AlertRule:
    keyword: str
    level: str  # "urgent" or "review"

    def __post_init__(self) -> None:
        if not self.keyword.strip():
            raise ValueError("keyword must not be empty")
        if self.level not in _LEVELS:
            raise ValueError(f"level must be one of {_LEVELS}")


@dataclass(frozen=True)
class AlertMatch:
    keyword: str
    level: str


# Illustrative demo examples only — a real clinic must define and
# approve its own list with its own medical staff.
DEFAULT_RULES: Tuple[AlertRule, ...] = (
    AlertRule("خونریزی شدید", "urgent"),
    AlertRule("تنگی نفس", "urgent"),
    AlertRule("تب بالا", "urgent"),
    AlertRule("درد شدید", "review"),
    AlertRule("تورم زیاد", "review"),
    AlertRule("severe bleeding", "urgent"),
    AlertRule("high fever", "urgent"),
)


def detect_alerts(
    text: str, rules: Iterable[AlertRule] = DEFAULT_RULES
) -> Tuple[AlertMatch, ...]:
    """Return matched rules, urgent first, each keyword at most once."""
    normalized = normalize_fa(text)
    if not normalized:
        return ()
    matches = []
    seen = set()
    for rule in rules:
        keyword = normalize_fa(rule.keyword)
        if keyword and keyword in normalized and keyword not in seen:
            seen.add(keyword)
            matches.append(AlertMatch(keyword=rule.keyword, level=rule.level))
    matches.sort(key=lambda m: _LEVELS.index(m.level))
    return tuple(matches)


def classify_reply(
    text: str, rules: Iterable[AlertRule] = DEFAULT_RULES
) -> str:
    """Classify a reply for human triage: urgent_review / review / routine."""
    matches = detect_alerts(text, rules)
    if any(m.level == "urgent" for m in matches):
        return "urgent_review"
    if matches:
        return "review"
    return "routine"
