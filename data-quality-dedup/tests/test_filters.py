import unittest

from data_quality_dedup.filters import contamination_score, toxicity_score


class TestFilters(unittest.TestCase):
    def test_contamination_detects_patterns(self) -> None:
        score = contamination_score("This includes benchmark answer from test set")
        self.assertGreater(score, 0.0)

    def test_toxicity_handles_clean_text(self) -> None:
        self.assertEqual(toxicity_score("polite and useful content"), 0.0)

    def test_toxicity_detects_toxic_words(self) -> None:
        self.assertGreater(toxicity_score("you are stupid"), 0.0)


if __name__ == "__main__":
    unittest.main()
