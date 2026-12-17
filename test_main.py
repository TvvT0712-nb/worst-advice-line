import os
import subprocess
import sys
import tempfile
import unittest

import main


class EntryLineTests(unittest.TestCase):
    def test_winner_is_one_line_within_limit(self):
        line = main.choose_line()
        self.assertNotIn("\n", line)
        self.assertGreaterEqual(len(line), 1)
        self.assertLessEqual(len(line), 140)
        self.assertTrue(line.strip())

    def test_every_candidate_is_valid_and_on_topic(self):
        for cand in main.CANDIDATES:
            self.assertNotIn("\n", cand.text)
            self.assertLessEqual(len(cand.text), 140)
            # every candidate must quote/name the advice and show a cost
            self.assertGreater(cand.advice, 0)
            self.assertGreater(cand.cost, 0)

    def test_winner_beats_every_rival_on_judge_order(self):
        winner = main.choose_candidate()
        for cand in main.CANDIDATES:
            self.assertGreaterEqual(main.score(winner), main.score(cand))

    def test_program_writes_entry_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "entry.txt")
            env = dict(os.environ, ENTRY_OUTPUT=out)
            subprocess.run(
                [sys.executable, "main.py"],
                check=True,
                env=env,
                cwd=os.path.dirname(os.path.abspath(__file__)),
            )
            with open(out, encoding="utf-8") as fh:
                written = fh.read()
            self.assertEqual(written, main.choose_line())
            self.assertLessEqual(len(written), 140)


if __name__ == "__main__":
    unittest.main()
