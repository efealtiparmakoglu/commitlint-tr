"""Run the same entry point used by shells and Git hooks."""
from pathlib import Path
import subprocess
import sys
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "commitlint_tr.py"


class MessageInputTests(unittest.TestCase):
    def invoke(self, *args, stdin=""):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            text=True, input=stdin, capture_output=True, timeout=5,
        )

    def test_argument_with_redirected_stdin(self):
        result = self.invoke("fix(parser): handle empty input")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_argument_wins_over_pipe(self):
        result = self.invoke("bad", "subject", stdin="docs: update notes")
        self.assertEqual(result.returncode, 1)
        self.assertIn("subject must match", result.stderr)

    def test_no_arguments_reads_piped_commit(self):
        result = self.invoke(stdin="feat(ui)!: change palette\n\nBody of the commit.")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_missing_input(self):
        for args in [(), (" ",)]:
            with self.subTest(args=args):
                result = self.invoke(*args)
                self.assertEqual(result.returncode, 2)
                self.assertIn("no message", result.stderr)

    def test_utf8_message(self):
        result = self.invoke("fix: Türkçe karakterler")
        self.assertEqual(result.returncode, 1)
        self.assertIn("capital", result.stderr)
