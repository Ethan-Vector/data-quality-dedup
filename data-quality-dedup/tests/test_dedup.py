import unittest

from data_quality_dedup.dedup import deduplicate, similarity


class TestDedup(unittest.TestCase):
    def test_similarity_identical(self) -> None:
        self.assertEqual(similarity("abc", "abc"), 1.0)

    def test_deduplicate_marks_near_duplicates(self) -> None:
        kept, removed = deduplicate(["hello world", "hello world!", "another"], threshold=0.9)
        self.assertEqual(kept, [0, 2])
        self.assertEqual(removed, [1])


if __name__ == "__main__":
    unittest.main()
