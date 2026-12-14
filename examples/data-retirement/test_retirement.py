from contextlib import closing
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import unittest

from retirement import initialize, read_projection, retire


EXPECTED_REMAINING = [
    ("e2", "subject-a", "retained"),
    ("e3", "subject-b", "unrelated"),
]
EXPECTED_ORIGINAL = [("e1", "subject-a", "ordinary"), *EXPECTED_REMAINING]


class RetirementTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "retirement.sqlite"
        initialize(self.path)

    def assert_stored_state(self, active, expected):
        with closing(sqlite3.connect(self.path)) as db:
            for table in ("primary_records", "projection"):
                rows = db.execute(
                    f"SELECT id, subject, value FROM {table} ORDER BY id"
                ).fetchall()
                self.assertEqual(rows, expected)
            self.assertEqual(
                db.execute("SELECT consumer, active FROM access").fetchall(),
                [("queue-export", active)],
            )
            self.assertEqual(
                db.execute("SELECT id, reason FROM retention").fetchall(),
                [("e2", "illustrative retention exception")],
            )

    def assert_retirement(self):
        with self.assertRaises(PermissionError):
            read_projection(self.path, "queue-export")
        self.assert_stored_state(0, EXPECTED_REMAINING)

    def test_retire_deletes_both_stores_and_revokes_access(self):
        self.assertEqual(len(read_projection(self.path, "queue-export")), 3)
        retire(self.path, "queue-export", "subject-a")
        self.assert_retirement()

    def test_control_that_leaves_projection_is_detected(self):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute(
                "UPDATE access SET active = 0 WHERE consumer = ?", ("queue-export",)
            )
            db.execute("DELETE FROM primary_records WHERE id = ?", ("e1",))
        with self.assertRaises(AssertionError):
            self.assert_retirement()

    def test_projection_failure_rolls_back_revocation_and_primary_delete(self):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("""CREATE TRIGGER fail_projection BEFORE DELETE ON projection
                          BEGIN SELECT RAISE(ABORT, 'projection unavailable'); END""")
        with self.assertRaisesRegex(sqlite3.IntegrityError, "projection unavailable"):
            retire(self.path, "queue-export", "subject-a")
        self.assertEqual(read_projection(self.path, "queue-export"), EXPECTED_ORIGINAL)
        self.assert_stored_state(1, EXPECTED_ORIGINAL)

    def test_rollback_oracle_rejects_same_count_substitution(self):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute(
                "UPDATE primary_records SET value = ? WHERE id = ?",
                ("replacement", "e1"),
            )
        with self.assertRaises(AssertionError):
            self.assert_stored_state(1, EXPECTED_ORIGINAL)

    def test_unknown_consumer_leaves_records_unchanged(self):
        with self.assertRaisesRegex(ValueError, "unknown or already inactive"):
            retire(self.path, "unknown", "subject-a")
        self.assert_stored_state(1, EXPECTED_ORIGINAL)


if __name__ == "__main__":
    unittest.main()
