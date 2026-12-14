from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from check_examples import check_case


class RequiredCaseTests(unittest.TestCase):
    def test_missing_and_empty_suite_hold_then_pass_after_recovery(self):
        with TemporaryDirectory() as temporary:
            path = Path(temporary)
            self.assertEqual(check_case(path), "not run")
            suite = path / "test_fixture.py"
            suite.write_text("# Empty suite\n", encoding="utf-8")
            self.assertEqual(check_case(path), "inconclusive")
            suite.write_text(
                "import unittest\nclass Tests(unittest.TestCase):\n    def test_check(self):\n        self.assertTrue(True)\n",
                encoding="utf-8",
            )
            self.assertEqual(check_case(path), "pass")

    def test_timeout_fails_closed(self):
        with TemporaryDirectory() as temporary:
            path = Path(temporary)
            (path / "test_fixture.py").touch()
            with patch(
                "check_examples.subprocess.run",
                side_effect=subprocess.TimeoutExpired("test", 60),
            ):
                self.assertEqual(check_case(path), "inconclusive")
