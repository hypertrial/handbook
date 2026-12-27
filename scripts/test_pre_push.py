import os
from pathlib import Path
import stat
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from affected_labs import TRACKS
from pre_push import PushChecks, check_revision, install_hook, plan_updates


FIRST = "a" * 40
SECOND = "b" * 40
ZERO = "0" * 40


class PushGateTests(unittest.TestCase):
    @patch("pre_push.commit_id", side_effect=lambda ref: ref)
    @patch("pre_push.changed_paths")
    def test_affected_scopes_merge_for_each_revision(self, paths, commits):
        paths.side_effect = [
            ["examples/sql-optimizer-rewrite/lab/run.sh"],
            None,
            ["examples/sql-optimizer-rewrite/lab/run.sh"],
        ]
        updates = plan_updates(
            [
                f"first {FIRST} refs/heads/topic {SECOND}",
                f"second {SECOND} refs/heads/new {ZERO}",
                f"first {FIRST} refs/heads/main {SECOND}",
            ]
        )
        self.assertEqual(list(updates), [FIRST, SECOND])
        self.assertEqual(
            updates[FIRST], PushChecks(release=True, labs={"sql-optimizer-rewrite"})
        )
        self.assertEqual(updates[SECOND], PushChecks(labs=set(TRACKS)))
        self.assertEqual(commits.call_count, 3)

    @patch("pre_push.commit_id", return_value=FIRST)
    @patch(
        "pre_push.changed_paths",
        return_value=["examples/lakehouse-compaction/report.md"],
    )
    def test_only_affected_lab_runs_for_a_branch(self, paths, commit):
        updates = plan_updates([f"topic {FIRST} refs/heads/topic {SECOND}"])
        self.assertEqual(updates, {FIRST: PushChecks(labs={"lakehouse-compaction"})})
        paths.assert_called_once_with(SECOND, FIRST)

    @patch("pre_push.commit_id", return_value=FIRST)
    @patch("pre_push.changed_paths", return_value=[])
    def test_tags_run_every_lab_on_the_peeled_commit_and_deletions_have_no_gate(
        self, paths, commit
    ):
        updates = plan_updates(
            [
                f"(delete) {ZERO} refs/heads/removed {FIRST}",
                f"refs/tags/v1 {SECOND} refs/tags/v1 {FIRST}",
            ]
        )
        self.assertEqual(updates, {FIRST: PushChecks(release=True, labs=set(TRACKS))})
        paths.assert_not_called()
        commit.assert_called_once_with(SECOND)

    def test_installation_is_idempotent_and_preserves_existing_hook(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / ".githooks/pre-push"
            target = root / "gitdir/hooks/pre-push"
            source.parent.mkdir()
            source.write_text("#!/bin/sh\n", encoding="utf-8")
            with patch(
                "pre_push.git",
                side_effect=lambda *args: str(
                    target if "hooks/pre-push" in args else root / "gitdir"
                ),
            ):
                install_hook(root)
                install_hook(root)
                self.assertEqual(target.read_bytes(), source.read_bytes())
                self.assertTrue(target.stat().st_mode & stat.S_IXUSR)
                target.write_text("existing hook\n", encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "existing pre-push hook"):
                    install_hook(root)
                self.assertEqual(target.read_text(encoding="utf-8"), "existing hook\n")

    def test_failed_install_leaves_no_partial_hook(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / ".githooks/pre-push"
            target = root / "gitdir/hooks/pre-push"
            source.parent.mkdir()
            source.write_text("#!/bin/sh\n", encoding="utf-8")
            with (
                patch(
                    "pre_push.git",
                    side_effect=lambda *args: str(
                        target if "hooks/pre-push" in args else root / "gitdir"
                    ),
                ),
                patch("pre_push.Path.chmod", side_effect=PermissionError),
            ):
                with self.assertRaises(PermissionError):
                    install_hook(root)
            self.assertFalse(target.exists())

    def test_checks_use_the_outgoing_commit_and_correct_lab_interpreter(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)

            def git(*args):
                return subprocess.check_output(
                    [
                        "git",
                        "-c",
                        "user.name=Push Gate Test",
                        "-c",
                        "user.email=push-test@example.invalid",
                        "-c",
                        "commit.gpgsign=false",
                        "-C",
                        str(root),
                        *args,
                    ],
                    text=True,
                ).strip()

            git("init", "-q")
            marker = root / "marker.txt"
            marker.write_text("outgoing", encoding="utf-8")
            git("add", "marker.txt")
            git("commit", "-qm", "Outgoing snapshot")
            revision = git("rev-parse", "HEAD")
            marker.write_text("different head", encoding="utf-8")
            git("commit", "-qam", "Different head")
            marker.write_text("dirty worktree", encoding="utf-8")
            observed = []

            def run(command, cwd, env):
                self.assertFalse({"GIT_DIR", "PYTHONPATH", "PYTHONHOME"} & env.keys())
                if command[0] == "git":
                    subprocess.run(command, cwd=cwd, env=env, check=True)
                else:
                    self.assertEqual(
                        (cwd / "marker.txt").read_text(encoding="utf-8"), "outgoing"
                    )
                    observed.append((cwd.name, command))

            with (
                patch.dict(
                    os.environ,
                    {
                        "GIT_DIR": "wrong",
                        "PYTHONPATH": "dirty-imports",
                        "PYTHONHOME": "wrong",
                    },
                ),
                patch("pre_push.git", return_value="GIT_DIR\nGIT_WORK_TREE"),
                patch("pre_push.run", side_effect=run),
                patch("pre_push.check_release_package") as package,
            ):
                check_revision(
                    root,
                    revision,
                    PushChecks(labs={"sql-optimizer-rewrite"}),
                    {12: "python3.12", 13: "python3.13"},
                )
            self.assertIn(
                (
                    "python3-12",
                    ["make", "verify", "VERIFY_SCOPE=lab", "LAB=sql-optimizer-rewrite"],
                ),
                observed,
            )
            self.assertEqual(
                sum(command[:2] == ["make", "ci"] for _, command in observed), 2
            )
            package.assert_called_once()
            self.assertEqual(package.call_args.args[3], revision)
            self.assertEqual(marker.read_text(encoding="utf-8"), "dirty worktree")


if __name__ == "__main__":
    unittest.main()
