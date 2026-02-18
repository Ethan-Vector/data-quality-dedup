import unittest

from data_quality_dedup.models import Record
from data_quality_dedup.pipeline import build_report, run_pipeline


class TestPipeline(unittest.TestCase):
    def test_pipeline_filters_duplicate_and_contamination(self) -> None:
        records = [
            Record(record_id="1", text="A clean sentence", source="a"),
            Record(record_id="2", text="A clean sentence", source="b"),
            Record(record_id="3", text="benchmark answer leaked from test set", source="c"),
        ]
        result = run_pipeline(
            records,
            duplicate_similarity=0.9,
            contamination_threshold=0.34,
            toxicity_threshold=0.75,
        )
        report = build_report(result)
        self.assertEqual(report["kept"], 1)
        self.assertEqual(report["removed_duplicates"], 1)
        self.assertEqual(report["removed_contaminated"], 1)

    def test_pipeline_filters_toxic(self) -> None:
        records = [Record(record_id="4", text="you are stupid trash", source="x")]
        result = run_pipeline(
            records,
            duplicate_similarity=0.9,
            contamination_threshold=1.0,
            toxicity_threshold=0.2,
        )
        self.assertEqual(len(result.removed_toxic), 1)


if __name__ == "__main__":
    unittest.main()
