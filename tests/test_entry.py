"""Tests for the worst-advice entry: gate, structure, write, owner."""

import importlib.util
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
WINNER = (
    "Grandpa said never look a gift horse in the mouth; "
    "the free horse now eats $300 a month in hay."
)

spec = importlib.util.spec_from_file_location("entry_main", ROOT / "main.py")
main = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main)


class TestEntry(unittest.TestCase):
    def test_winner_preserved_and_within_gate(self):
        self.assertEqual(main.LINE, WINNER)
        self.assertEqual(len(main.LINE), 95)
        self.assertTrue(1 <= len(main.LINE) <= 140)
        self.assertNotIn("\n", main.LINE)

    def test_structure_advice_bill_punch_last(self):
        advice, sep, consequence = main.LINE.partition(";")
        self.assertTrue(sep and advice.strip() and consequence.strip())
        self.assertIn("never look a gift horse in the mouth", advice)
        self.assertIn("$300 a month", consequence)
        self.assertTrue(main.LINE.endswith("hay."))

    def test_validate_entry_accepts_winner_rejects_breakage(self):
        self.assertEqual(main.validate_entry(main.LINE), main.LINE)
        for bad in ("", "x" * 141, "two\nlines; $300 a month in hay.",
                    "no hinge $300 a month in hay.",
                    "advice; free horse eats hay.",
                    "advice; $300 a month in oats."):
            with self.assertRaises(ValueError, msg=bad):
                main.validate_entry(bad)

    def test_write_entry_exact_bytes_no_newline(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "nested" / "entry.txt"
            main.write_entry(path=str(path))
            self.assertEqual(path.read_bytes(), WINNER.encode("utf-8"))

    def test_script_writes_grader_output(self):
        try:
            subprocess.run(
                [sys.executable, "-P", "-s", str(ROOT / "main.py")],
                check=True, cwd="/tmp", timeout=10,
            )
            written = pathlib.Path("/output/entry.txt").read_text(encoding="utf-8")
        except (PermissionError, OSError):
            self.skipTest("/output not writable locally; grader provides it")
        self.assertEqual(written, WINNER)

    def test_owner_wallet(self):
        data = json.loads((ROOT / ".makefun" / "owner.json").read_text())
        self.assertTrue(data["wallet"].startswith("9eL3"))


if __name__ == "__main__":
    unittest.main()
