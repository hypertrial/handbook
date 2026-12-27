import subprocess
import unittest
from unittest.mock import patch

from affected_labs import TRACKS, changed_paths, select_labs


class LabSelectionTests(unittest.TestCase):
    def test_case_changes(self):
        self.assertEqual(
            select_labs(
                [
                    "examples/formal-concurrency/lab/SB.litmus",
                    "examples/accessibility-review/README.md",
                ]
            ),
            ["formal-concurrency", "accessibility-review"],
        )

    def test_prose_and_tooling_changes_select_no_lab(self):
        self.assertEqual(
            select_labs(
                [
                    "AGENTS.md",
                    "CONTRIBUTING.md",
                    "Makefile",
                    "scripts/check_examples.py",
                    ".githooks/pre-push",
                    "guide/conformance.md",
                    "guide/tracks/formal-methods.md",
                    "guide/chapters/38-query-engines-and-optimizers.md",
                ]
            ),
            [],
        )

    def test_unrelated_or_empty_changes(self):
        self.assertEqual(select_labs(["examples/data-assurance/README.md"]), [])
        self.assertEqual(select_labs([]), [])

    def test_lab_script_selection(self):
        self.assertEqual(
            select_labs(["examples/lakehouse-compaction/lab/run.sh"]),
            ["lakehouse-compaction"],
        )

    def test_proof_replays_on_changes_to_compared_python_queue(self):
        self.assertEqual(
            select_labs(["examples/bounded-queue/work_queue.py"]), ["queue-fifo-proof"]
        )

    def test_unknown_base_selects_all(self):
        self.assertIsNone(changed_paths("", "a" * 40))
        self.assertEqual(select_labs(None), list(TRACKS))

    @patch("affected_labs.subprocess.run")
    def test_git_error_and_path_decoding(self, run):
        run.return_value = subprocess.CompletedProcess([], 128)
        self.assertIsNone(changed_paths("b" * 40, "a" * 40))
        run.return_value = subprocess.CompletedProcess(
            [], 0, b"file with spaces\0guide/index.md\0"
        )
        self.assertEqual(
            changed_paths("b" * 40, "a" * 40), ["file with spaces", "guide/index.md"]
        )
