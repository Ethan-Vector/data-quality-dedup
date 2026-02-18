import unittest

from data_quality_dedup.cleaning import clean_text, normalize_text


class TestCleaning(unittest.TestCase):
    def test_clean_text_compacts_spaces(self) -> None:
        self.assertEqual(clean_text("  hello    world  "), "hello world")

    def test_normalize_text_lowercases(self) -> None:
        self.assertEqual(normalize_text(" HeLLo "), "hello")


if __name__ == "__main__":
    unittest.main()
