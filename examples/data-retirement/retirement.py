"""Retire one synthetic consumer and delete scoped records from two stores."""

from contextlib import closing
import sqlite3


def initialize(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.executescript("""
            CREATE TABLE access (consumer TEXT PRIMARY KEY, active INTEGER NOT NULL);
            CREATE TABLE primary_records (id TEXT PRIMARY KEY, subject TEXT NOT NULL, value TEXT NOT NULL);
            CREATE TABLE projection (id TEXT PRIMARY KEY, subject TEXT NOT NULL, value TEXT NOT NULL);
            CREATE TABLE retention (id TEXT PRIMARY KEY, reason TEXT NOT NULL);
        """)
        db.execute("INSERT INTO access VALUES (?, ?)", ("queue-export", 1))
        records = [
            ("e1", "subject-a", "ordinary"),
            ("e2", "subject-a", "retained"),
            ("e3", "subject-b", "unrelated"),
        ]
        db.executemany("INSERT INTO primary_records VALUES (?, ?, ?)", records)
        db.executemany("INSERT INTO projection VALUES (?, ?, ?)", records)
        db.execute(
            "INSERT INTO retention VALUES (?, ?)",
            ("e2", "illustrative retention exception"),
        )


def read_projection(path, consumer):
    with closing(sqlite3.connect(path)) as db:
        row = db.execute(
            "SELECT active FROM access WHERE consumer = ?", (consumer,)
        ).fetchone()
        if row is None or row[0] != 1:
            raise PermissionError("consumer access revoked or unknown")
        return db.execute(
            "SELECT id, subject, value FROM projection ORDER BY id"
        ).fetchall()


def retire(path, consumer, subject):
    """Revoke one consumer and delete non-retained records in a single transaction."""
    with closing(sqlite3.connect(path)) as db, db:
        result = db.execute(
            "UPDATE access SET active = 0 WHERE consumer = ? AND active = 1",
            (consumer,),
        )
        if result.rowcount != 1:
            raise ValueError("consumer is unknown or already inactive")
        for table in ("primary_records", "projection"):
            db.execute(
                f"DELETE FROM {table} WHERE subject = ? "
                "AND id NOT IN (SELECT id FROM retention)",
                (subject,),
            )
