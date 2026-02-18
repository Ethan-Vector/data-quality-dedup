from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Record:
    record_id: str
    text: str
    source: str
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class PipelineResult:
    kept: list[Record]
    removed_duplicates: list[Record]
    removed_contaminated: list[Record]
    removed_toxic: list[Record]
