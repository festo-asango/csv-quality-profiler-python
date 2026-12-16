import tempfile
import unittest
from pathlib import Path

from csv_profiler.cli import profile


def write_csv(directory: str, text: str) -> str:
    path = Path(directory) / "data.csv"
    path.write_text(text, encoding="utf-8")
    return str(path)


class ProfileTests(unittest.TestCase):
    def test_counts_missing_and_numeric(self):
        with tempfile.TemporaryDirectory() as d:
            got = profile(write_csv(d, "name,value\na,2\nb,\n"))
        self.assertEqual(got["rows"], 2)
        self.assertEqual(got["missing"]["value"], 1)
        self.assertEqual(got["numeric"]["value"]["max"], 2.0)

    def test_detects_duplicate_rows(self):
        with tempfile.TemporaryDirectory() as d:
            got = profile(write_csv(d, "a,b\n1,x\n1,x\n2,y\n"))
        self.assertEqual(got["duplicate_rows"], 1)

    def test_mixed_column_is_not_numeric(self):
        with tempfile.TemporaryDirectory() as d:
            got = profile(write_csv(d, "id\n1\nabc\n"))
        self.assertNotIn("id", got["numeric"])

    def test_short_and_long_rows_do_not_crash(self):
        with tempfile.TemporaryDirectory() as d:
            got = profile(write_csv(d, "a,b\n1\n2,3,4\n"))
        self.assertEqual(got["rows"], 2)
        self.assertEqual(got["missing"]["b"], 1)

    def test_empty_file_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                profile(write_csv(d, ""))


if __name__ == "__main__":
    unittest.main()
