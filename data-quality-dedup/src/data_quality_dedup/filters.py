from __future__ import annotations

import re

_CONTAMINATION_PATTERNS = [
    re.compile(r"\btest set\b", re.IGNORECASE),
    re.compile(r"\bleaderboard\b", re.IGNORECASE),
    re.compile(r"\bbenchmark answer\b", re.IGNORECASE),
]

_TOXIC_WORDS = {"idiot", "stupid", "hate", "trash", "garbage"}


def contamination_score(text: str) -> float:
    hits = sum(1 for pattern in _CONTAMINATION_PATTERNS if pattern.search(text))
    return min(1.0, hits / len(_CONTAMINATION_PATTERNS))


def toxicity_score(text: str) -> float:
    tokens = re.findall(r"[a-zA-Z]+", text.lower())
    if not tokens:
        return 0.0
    toxic_hits = sum(1 for token in tokens if token in _TOXIC_WORDS)
    return min(1.0, toxic_hits / len(tokens))
