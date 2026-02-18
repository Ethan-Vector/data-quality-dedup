import json
import tempfile
import unittest
from pathlib import Path

from data_quality_dedup.io_utils import load_records


class TestIoUtils(unittest.TestCase):
    def test_load_records_rejects_non_array(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "bad.json"
            f.write_text(json.dumps({"id": "1"}), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_records(f)

    def test_load_records_requires_fields(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "bad2.json"
            f.write_text(json.dumps([{"id": "1", "text": "ok"}]), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_records(f)


if __name__ == "__main__":
    unittest.main()
