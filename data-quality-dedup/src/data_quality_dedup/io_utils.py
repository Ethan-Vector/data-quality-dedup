from __future__ import annotations

import json
from pathlib import Path

from data_quality_dedup.models import Record


REQUIRED_FIELDS = {"id", "text", "source"}


def load_records(path: Path) -> list[Record]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        msg = "Input data must be a JSON array"
        raise ValueError(msg)

    records: list[Record] = []
    for idx, row in enumerate(payload):
        if not isinstance(row, dict):
            raise ValueError(f"Row {idx} is not an object")
        missing = REQUIRED_FIELDS - set(row.keys())
        if missing:
            raise ValueError(f"Row {idx} missing required fields: {sorted(missing)}")
        records.append(
            Record(
                record_id=str(row["id"]),
                text=str(row["text"]),
                source=str(row["source"]),
                metadata={k: v for k, v in row.items() if k not in REQUIRED_FIELDS},
            )
        )
    return records


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
