"""SQLite backfill and backup primitives for a synthetic migration case."""

from contextlib import closing
from pathlib import Path
import os
import sqlite3
import sys


SOURCE = (
    ("e1", "j1", "submitted", 1),
    ("e2", "j1", "completed", 2),
    ("e3", "j2", "submitted", 3),
)
LATER = ("e4", "j3", "submitted", 4)


def initialize(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.executescript("""
            CREATE TABLE source (event_id TEXT PRIMARY KEY, job_id TEXT NOT NULL,
                                 event_type TEXT NOT NULL, event_order INTEGER NOT NULL);
            CREATE TABLE target (event_id TEXT PRIMARY KEY, job_id TEXT NOT NULL,
                                 event_type TEXT NOT NULL, event_order INTEGER NOT NULL);
        """)
        db.executemany("INSERT INTO source VALUES (?, ?, ?, ?)", SOURCE)


def backfill(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("INSERT OR IGNORE INTO target SELECT * FROM source")


def interrupted_backfill(path):
    """Exit with a transaction open after inserting one previously absent row."""
    db = sqlite3.connect(path)
    db.execute("BEGIN")
    db.execute("INSERT INTO target SELECT * FROM source WHERE event_id = ?", ("e2",))
    os._exit(23)


def backup(source_path, destination_path):
    with closing(sqlite3.connect(source_path)) as source:
        with closing(sqlite3.connect(destination_path)) as destination:
            source.backup(destination)


def snapshot(path):
    with closing(sqlite3.connect(path)) as db:
        rows = db.execute(
            "SELECT event_id, job_id, event_type, event_order FROM target ORDER BY event_id"
        ).fetchall()
    states = {}
    for _, job_id, event_type, _ in sorted(rows, key=lambda row: (row[3], row[0])):
        states[job_id] = event_type
    return rows, states


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] != "interrupt":
        raise SystemExit("usage: migration.py interrupt DATABASE")
    interrupted_backfill(Path(sys.argv[2]))
