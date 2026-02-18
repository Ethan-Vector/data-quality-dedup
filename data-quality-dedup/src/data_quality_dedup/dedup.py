from __future__ import annotations

from difflib import SequenceMatcher


def similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, a, b).ratio()


def deduplicate(texts: list[str], threshold: float = 0.9) -> tuple[list[int], list[int]]:
    kept: list[int] = []
    removed: list[int] = []

    for idx, candidate in enumerate(texts):
        is_duplicate = False
        for kept_idx in kept:
            if similarity(candidate, texts[kept_idx]) >= threshold:
                is_duplicate = True
                break
        if is_duplicate:
            removed.append(idx)
        else:
            kept.append(idx)

    return kept, removed
