#!/usr/bin/env python3
"""Tests for the one-bowl high-protein snack entry."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from main import ENTRY  # noqa: E402


class TestEntry(unittest.TestCase):
    def test_one_line_max_180_chars(self):
        self.assertNotIn("\n", ENTRY)
        self.assertLessEqual(len(ENTRY), 180)
        self.assertTrue(ENTRY.strip())

    def test_main_writes_and_prints_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            result = subprocess.run(
                [sys.executable, str(Path(__file__).parent / "main.py")],
                capture_output=True,
                text=True,
                env=env,
                check=True,
            )
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written.strip(), ENTRY)
            self.assertEqual(result.stdout.strip(), ENTRY)
            self.assertEqual(len(written.strip().splitlines()), 1)


if __name__ == "__main__":
    unittest.main()
