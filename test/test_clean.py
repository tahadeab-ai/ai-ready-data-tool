import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from shutil import copyfile


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import clean


class SyntheticCsvCliTests(unittest.TestCase):
    def run_cli(self, script, *args):
        return subprocess.run(
            [sys.executable, str(script), *args],
            cwd=script.parent,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_bundled_fixture(self):
        result = self.run_cli(ROOT / "clean.py")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "Validated synthetic CSV: 3 rows, 3 columns.\n")
        self.assertEqual(result.stderr, "")

    def test_rejects_external_input_argument(self):
        result = self.run_cli(ROOT / "clean.py", "external.csv")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")

    def test_invalid_synthetic_fixtures(self):
        cases = [
            (b"", "non-empty column names"),
            (b"Name,!!!\na,b\n", "non-empty column names"),
            (b"Demo Name,demo_name\na,b\n", "unique after normalization"),
            (b"Demo,Units\nDO_NOT_PRINT\n", "line 2"),
            (b'Demo,Units\n"DO_NOT_PRINT,3\n', "well-formed bundled CSV"),
            (b"Demo,Units\n\xff,3\n", "expected UTF-8 CSV"),
        ]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            script = root / "clean.py"
            copyfile(ROOT / "clean.py", script)
            fixture = root / "fixtures" / "synthetic_sales.csv"
            fixture.parent.mkdir()
            for contents, message in cases:
                with self.subTest(message=message):
                    fixture.write_bytes(contents)
                    result = self.run_cli(script)
                    self.assertEqual(result.returncode, 1)
                    self.assertEqual(result.stdout, "")
                    self.assertIn(message, result.stderr)
                    self.assertNotIn("DO_NOT_PRINT", result.stderr)
            self.assertEqual({path.name for path in root.iterdir()}, {"clean.py", "fixtures"})

    def test_rejects_oversized_csv_file(self):
        with tempfile.TemporaryDirectory() as directory:
            csv_path = Path(directory) / "large.csv"
            csv_path.write_text("a,b\n1,2\n3,4\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "exceeds maximum allowed size"):
                clean.read_rows(csv_path, max_file_size_bytes=5)

    def test_rejects_excessive_row_count(self):
        with tempfile.TemporaryDirectory() as directory:
            csv_path = Path(directory) / "many_rows.csv"
            csv_path.write_text("a,b\n1,2\n3,4\n5,6\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "exceeds maximum allowed row count"):
                clean.read_rows(csv_path, max_rows=2)
