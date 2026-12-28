"""Tests for sync_standards.py against a local file:// release directory."""

from __future__ import annotations

import contextlib
import http.client
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import sync_standards
from handbook_fixture import INDEX, index_bytes, make_repo
from handbook_lib import load_repository, sha256_hex

COMMIT = "c" * 40


class SyncStandardsTests(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.scratch = Path(temp.name)
        self.feed = self.scratch / "feed"
        self.root = self.scratch / "repo"
        self.root.mkdir()

    @property
    def base_url(self) -> str:
        return self.feed.as_uri()

    def publish(self, data: bytes | None = None, tag: str = "v1.0.0") -> bytes:
        payload = index_bytes() if data is None else data
        release = self.feed / tag
        release.mkdir(parents=True, exist_ok=True)
        (release / "standards.json").write_bytes(payload)
        return payload

    def test_writes_index_and_lock_that_validate(self) -> None:
        make_repo(self.root)
        payload = self.publish()
        sync_standards.sync(self.root, "v1.0.0", COMMIT, self.base_url)
        self.assertEqual((self.root / "upstream" / "standards.json").read_bytes(), payload)
        lock_text = (self.root / "upstream" / "standards.lock").read_text(encoding="utf-8")
        self.assertTrue(lock_text.endswith("\n"))
        self.assertEqual(
            json.loads(lock_text),
            {
                "repository": "hypertrial/standards",
                "tag": "v1.0.0",
                "commit": COMMIT,
                "sha256": sha256_hex(payload),
            },
        )
        self.assertEqual(load_repository(self.root).problems, ())

    def test_leaves_no_temporary_files(self) -> None:
        make_repo(self.root)
        self.publish()
        sync_standards.sync(self.root, "v1.0.0", COMMIT, self.base_url)
        self.assertEqual(
            sorted(path.name for path in (self.root / "upstream").iterdir()),
            ["standards.json", "standards.lock"],
        )

    def test_rejects_index_whose_version_differs_from_tag(self) -> None:
        self.publish(index_bytes({**INDEX, "version": "2.0.0"}))
        with self.assertRaisesRegex(sync_standards.SyncError, "does not match tag v1.0.0"):
            sync_standards.sync(self.root, "v1.0.0", COMMIT, self.base_url)
        self.assertFalse((self.root / "upstream").exists())

    def test_rejects_malformed_tag(self) -> None:
        self.publish()
        with self.assertRaisesRegex(sync_standards.SyncError, "tag must look like vX.Y.Z"):
            sync_standards.sync(self.root, "1.0.0", COMMIT, self.base_url)

    def test_rejects_malformed_commit(self) -> None:
        self.publish()
        for commit in ("main", "c" * 39, "C" * 40):
            with self.subTest(commit):
                with self.assertRaisesRegex(
                    sync_standards.SyncError, "commit must be 40 or 64 lowercase hex digits"
                ):
                    sync_standards.sync(self.root, "v1.0.0", commit, self.base_url)

    def test_rejects_invalid_json(self) -> None:
        self.publish(b"{not json")
        with self.assertRaisesRegex(sync_standards.SyncError, "not valid UTF-8 JSON"):
            sync_standards.sync(self.root, "v1.0.0", COMMIT, self.base_url)
        self.assertFalse((self.root / "upstream").exists())

    def test_reports_missing_release(self) -> None:
        self.publish()
        with self.assertRaisesRegex(sync_standards.SyncError, "cannot download"):
            sync_standards.sync(self.root, "v9.9.9", COMMIT, self.base_url)

    def test_http_client_errors_are_reported_not_raised(self) -> None:
        with mock.patch(
            "urllib.request.urlopen", side_effect=http.client.HTTPException("server hung up")
        ):
            with self.assertRaisesRegex(sync_standards.SyncError, "cannot download"):
                sync_standards.sync(self.root, "v1.0.0", COMMIT, self.base_url)

    def test_oversized_index_is_refused(self) -> None:
        self.publish()
        with mock.patch.object(sync_standards, "MAX_INDEX_BYTES", 100):
            with self.assertRaisesRegex(sync_standards.SyncError, "larger than 100 bytes"):
                sync_standards.sync(self.root, "v1.0.0", COMMIT, self.base_url)
        self.assertFalse((self.root / "upstream").exists())

    def test_failed_write_keeps_the_previous_pin(self) -> None:
        make_repo(self.root)
        before = (self.root / "upstream" / "standards.json").read_bytes()
        self.publish()
        with mock.patch("os.replace", side_effect=OSError("disk full")):
            with self.assertRaisesRegex(sync_standards.SyncError, "cannot write"):
                sync_standards.sync(self.root, "v1.0.0", COMMIT, self.base_url)
        self.assertEqual((self.root / "upstream" / "standards.json").read_bytes(), before)
        self.assertEqual(
            sorted(path.name for path in (self.root / "upstream").iterdir()),
            ["standards.json", "standards.lock"],
        )

    def test_cli_succeeds_and_reports_the_tag_and_commit(self) -> None:
        self.publish()
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            status = sync_standards.main(
                [
                    "--tag",
                    "v1.0.0",
                    "--commit",
                    COMMIT,
                    "--root",
                    str(self.root),
                    "--base-url",
                    self.base_url,
                ]
            )
        self.assertEqual(status, 0)
        self.assertEqual(stdout.getvalue(), f"synced upstream/ to v1.0.0 at {COMMIT}\n")

    def test_cli_failure_exits_one_and_writes_nothing(self) -> None:
        self.publish()
        stderr = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(stderr):
            status = sync_standards.main(
                [
                    "--tag",
                    "v9.9.9",
                    "--commit",
                    COMMIT,
                    "--root",
                    str(self.root),
                    "--base-url",
                    self.base_url,
                ]
            )
        self.assertEqual(status, 1)
        self.assertTrue(stderr.getvalue().startswith("sync-standards: cannot download"))
        self.assertFalse((self.root / "upstream").exists())


if __name__ == "__main__":
    unittest.main()
