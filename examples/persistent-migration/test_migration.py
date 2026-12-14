from contextlib import closing
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from migration import LATER, backfill, backup, initialize, snapshot


EXPECTED = [
    ("e1", "j1", "submitted", 1),
    ("e2", "j1", "completed", 2),
    ("e3", "j2", "submitted", 3),
]
EXPECTED_STATES = {"j1": "completed", "j2": "submitted"}


class PersistentMigrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)
        self.database = self.directory / "live.sqlite"
        initialize(self.database)

    def assert_backup_point(self, path):
        rows, states = snapshot(path)
        self.assertEqual(rows, EXPECTED)
        self.assertEqual(states, EXPECTED_STATES)

    def test_interruption_replay_and_backup_restore(self):
        with closing(sqlite3.connect(self.database)) as db, db:
            db.execute(
                "INSERT INTO target SELECT * FROM source WHERE event_id = ?", ("e1",)
            )
        child = subprocess.run(
            [
                sys.executable,
                str(Path(__file__).with_name("migration.py")),
                "interrupt",
                str(self.database),
            ],
            capture_output=True,
            timeout=10,
        )
        self.assertEqual(child.returncode, 23, child.stderr)
        rows, states = snapshot(self.database)
        self.assertEqual(rows, EXPECTED[:1])
        self.assertEqual(states, {"j1": "submitted"})
        backfill(self.database)
        self.assert_backup_point(self.database)
        backfill(self.database)
        self.assert_backup_point(self.database)

        backup_path = self.directory / "backup.sqlite"
        backup(self.database, backup_path)
        with closing(sqlite3.connect(self.database)) as db, db:
            db.execute("INSERT INTO target VALUES (?, ?, ?, ?)", LATER)
        live_rows, live_states = snapshot(self.database)
        self.assertEqual(live_rows, [*EXPECTED, LATER])
        self.assertEqual(live_states, {**EXPECTED_STATES, "j3": "submitted"})
        restored = self.directory / "restored.sqlite"
        backup(backup_path, restored)
        self.assert_backup_point(restored)
        self.assertNotIn("e4", [row[0] for row in snapshot(restored)[0]])

    def test_equal_count_substitution_fails_restore_oracle(self):
        backfill(self.database)
        backup_path = self.directory / "backup.sqlite"
        backup(self.database, backup_path)
        restored = self.directory / "restored.sqlite"
        backup(backup_path, restored)
        with closing(sqlite3.connect(restored)) as db, db:
            db.execute(
                "UPDATE target SET event_id = ? WHERE event_id = ?", ("e9", "e1")
            )
        rows, states = snapshot(restored)
        self.assertEqual(len(rows), len(EXPECTED))
        self.assertEqual(states, EXPECTED_STATES)
        with self.assertRaises(AssertionError):
            self.assert_backup_point(restored)


if __name__ == "__main__":
    unittest.main()
