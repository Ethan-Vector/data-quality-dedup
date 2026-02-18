from __future__ import annotations

import re


_WHITESPACE = re.compile(r"\s+")


def clean_text(value: str) -> str:
    text = value.strip()
    text = _WHITESPACE.sub(" ", text)
    return text


def normalize_text(value: str) -> str:
    text = clean_text(value)
    return text.lower()
