"""Tests for the Houseplant's One-Line Complaint entry.

Stdlib unittest only. Covers determinism, the competition gate
(1-160 chars, valid UTF-8, single line, exact expected text) and
that $MAKEFUN_OUTPUT_DIR is honoured.
"""

import hashlib
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(HERE, "main.py")

EXPECTED = (
    "Seven days without water and I am now 90% crunch, 10% grudge. "
    "Water me before I move on to the curtains."
)


def run_main(out_dir):
    """Run main.py with the given output dir; return the entry bytes."""
    env = dict(os.environ)
    env["MAKEFUN_OUTPUT_DIR"] = out_dir
    result = subprocess.run(
        [sys.executable, "-P", "-s", MAIN],
        env=env,
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.returncode == 0, result.stderr
    with open(os.path.join(out_dir, "entry.txt"), "rb") as handle:
        return handle.read()


class TestEntry(unittest.TestCase):
    def test_determinism(self):
        """Two runs produce byte-identical output."""
        with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
            first = run_main(d1)
            second = run_main(d2)
        self.assertEqual(first, second)
        self.assertEqual(
            hashlib.sha256(first).hexdigest(),
            hashlib.sha256(second).hexdigest(),
        )

    def test_gate(self):
        """Gate: 1-160 chars, valid UTF-8, single line, exact line."""
        with tempfile.TemporaryDirectory() as out_dir:
            raw = run_main(out_dir)
        text = raw.decode("utf-8")  # raises if not valid UTF-8
        self.assertEqual(text, EXPECTED)
        self.assertTrue(1 <= len(text) <= 160)
        self.assertTrue(text.strip())
        self.assertNotIn("\n", text)
        self.assertNotIn("\r", text)

    def test_output_path_respected(self):
        """$MAKEFUN_OUTPUT_DIR is honoured as the output directory."""
        with tempfile.TemporaryDirectory() as out_dir:
            raw = run_main(out_dir)
            self.assertTrue(os.path.isfile(os.path.join(out_dir, "entry.txt")))
            self.assertEqual(raw.decode("utf-8"), EXPECTED)


if __name__ == "__main__":
    unittest.main()
