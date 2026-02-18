from __future__ import annotations

from data_quality_dedup.cleaning import clean_text, normalize_text
from data_quality_dedup.dedup import deduplicate
from data_quality_dedup.filters import contamination_score, toxicity_score
from data_quality_dedup.models import PipelineResult, Record


def run_pipeline(
    records: list[Record],
    duplicate_similarity: float,
    contamination_threshold: float,
    toxicity_threshold: float,
) -> PipelineResult:
    cleaned: list[Record] = []
    for record in records:
        cleaned.append(
            Record(
                record_id=record.record_id,
                text=clean_text(record.text),
                source=record.source,
                metadata=record.metadata,
            )
        )

    normalized_texts = [normalize_text(record.text) for record in cleaned]
    kept_indexes, duplicate_indexes = deduplicate(normalized_texts, threshold=duplicate_similarity)

    deduped = [cleaned[idx] for idx in kept_indexes]
    removed_duplicates = [cleaned[idx] for idx in duplicate_indexes]

    kept: list[Record] = []
    removed_contaminated: list[Record] = []
    removed_toxic: list[Record] = []

    for record in deduped:
        contaminated = contamination_score(record.text)
        toxic = toxicity_score(record.text)
        if contaminated >= contamination_threshold:
            removed_contaminated.append(record)
        elif toxic >= toxicity_threshold:
            removed_toxic.append(record)
        else:
            kept.append(record)

    return PipelineResult(
        kept=kept,
        removed_duplicates=removed_duplicates,
        removed_contaminated=removed_contaminated,
        removed_toxic=removed_toxic,
    )


def build_report(result: PipelineResult) -> dict[str, object]:
    return {
        "kept": len(result.kept),
        "removed_duplicates": len(result.removed_duplicates),
        "removed_contaminated": len(result.removed_contaminated),
        "removed_toxic": len(result.removed_toxic),
        "kept_records": [record.record_id for record in result.kept],
    }
