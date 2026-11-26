"""Tests for main.py (One-Liner Laughs entry).

The program writes exactly one funny line to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace, a single line.
Run: python3 -m unittest discover -s tests -v
"""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from main import JOKE, MAX_CHARS, OUTPUT_PATH, validate, write_entry


class TestJokeText(unittest.TestCase):
    def test_length_within_limit(self):
        self.assertGreaterEqual(len(JOKE), 1)
        self.assertLessEqual(len(JOKE), MAX_CHARS)
        self.assertEqual(MAX_CHARS, 200)

    def test_single_line(self):
        self.assertNotIn("\n", JOKE)
        self.assertNotIn("\r", JOKE)

    def test_not_only_whitespace(self):
        self.assertTrue(JOKE.strip())

    def test_is_utf8(self):
        JOKE.encode("utf-8")

    def test_has_setup_and_payoff(self):
        # A real one-line joke: a setup, then a twist after the dash.
        self.assertIn("\u2014", JOKE)
        setup, _, payoff = JOKE.partition("\u2014")
        self.assertTrue(setup.strip())
        self.assertTrue(payoff.strip())


class TestValidate(unittest.TestCase):
    def test_valid_line_passes(self):
        self.assertEqual(validate(JOKE), JOKE)

    def test_rejects_empty(self):
        with self.assertRaises(ValueError):
            validate("")

    def test_rejects_whitespace_only(self):
        with self.assertRaises(ValueError):
            validate("   \t  ")

    def test_rejects_over_limit(self):
        with self.assertRaises(ValueError):
            validate("x" * 201)

    def test_accepts_exactly_200_chars(self):
        self.assertEqual(validate("x" * 200), "x" * 200)

    def test_rejects_multiline(self):
        with self.assertRaises(ValueError):
            validate("setup\npayoff")

    def test_rejects_carriage_return(self):
        with self.assertRaises(ValueError):
            validate("setup\rpayoff")

    def test_rejects_non_string(self):
        with self.assertRaises(TypeError):
            validate(None)
        with self.assertRaises(TypeError):
            validate(123)


class TestWriteEntry(unittest.TestCase):
    def test_writes_exact_bytes_to_given_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "entry.txt")
            write_entry(path)
            raw = Path(path).read_bytes()
            self.assertEqual(raw, JOKE.encode("utf-8"))
            self.assertEqual(raw.decode("utf-8"), JOKE)

    def test_output_is_single_line_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "entry.txt")
            write_entry(path)
            text = Path(path).read_text(encoding="utf-8")
            self.assertEqual(text.count("\n"), 0)
            self.assertEqual(len(text), len(JOKE))

    def test_creates_parent_directories(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "dir", "entry.txt")
            write_entry(path)
            self.assertEqual(Path(path).read_text(encoding="utf-8"), JOKE)

    def test_invalid_line_raises_and_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "entry.txt")
            with self.assertRaises(ValueError):
                write_entry(path, "x" * 201)
            self.assertFalse(os.path.exists(path))

    def test_deterministic_across_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = os.path.join(tmp, "first.txt")
            second = os.path.join(tmp, "second.txt")
            write_entry(first)
            write_entry(second)
            self.assertEqual(Path(first).read_bytes(), Path(second).read_bytes())

    def test_default_output_path_constant(self):
        self.assertEqual(OUTPUT_PATH, "/output/entry.txt")


class TestMainScript(unittest.TestCase):
    def test_script_writes_to_env_output_path(self):
        main_py = Path(__file__).resolve().parent.parent / "main.py"
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "entry.txt")
            env = dict(os.environ, ENTRY_OUTPUT=out)
            result = subprocess.run(
                [sys.executable, str(main_py)],
                env=env, capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(Path(out).read_text(encoding="utf-8"), JOKE)

    def test_script_does_not_crash_on_repeated_runs(self):
        main_py = Path(__file__).resolve().parent.parent / "main.py"
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "entry.txt")
            env = dict(os.environ, ENTRY_OUTPUT=out)
            for _ in range(2):
                result = subprocess.run(
                    [sys.executable, str(main_py)],
                    env=env, capture_output=True, text=True, timeout=30,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(Path(out).read_text(encoding="utf-8"), JOKE)


if __name__ == "__main__":
    unittest.main()
