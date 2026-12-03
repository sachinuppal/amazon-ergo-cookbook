"""Run after Ergo creates expenses.py. These tests should fail on the starter."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("expenses.py")


class ExpenseAcceptance(unittest.TestCase):
    def run_case(self, csv_text, previous=None):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source, target = root / "input.csv", root / "output.json"
            source.write_text(csv_text, encoding="utf-8")
            if previous is not None:
                target.write_text(previous, encoding="utf-8")
            result = subprocess.run([sys.executable, str(SCRIPT), str(source), "--output", str(target)], capture_output=True, text=True, timeout=20)
            return result, target.read_text() if target.exists() else None

    def test_sample(self):
        result, output = self.run_case(Path(__file__).with_name("transactions.csv").read_text())
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(output), {"transaction_count": 6, "totals_by_category": {"Food": 25, "Travel": 25, "Software": 30}, "total": 80})

    def test_decimal_accumulation(self):
        result, output = self.run_case("date,category,amount\nx,A,0.10\nx,A,0.20\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(output)["total"], 0.3)

    def test_empty_input(self):
        result, output = self.run_case("date,category,amount\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(output), {"transaction_count": 0, "totals_by_category": {}, "total": 0})

    def test_reject_bad_amounts_preserve_output(self):
        for amount in ("bad", "-1", "NaN", "Infinity", ""):
            with self.subTest(amount=amount):
                result, output = self.run_case(f"date,category,amount\nx,A,{amount}\n", previous="keep-me")
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(output, "keep-me")

    def test_reject_missing_headers_and_blank_category(self):
        for content in ("category,amount\nA,1\n", "date,category,amount\nx,,1\n"):
            result, output = self.run_case(content)
            self.assertNotEqual(result.returncode, 0)
            self.assertIsNone(output)


if __name__ == "__main__":
    unittest.main()
