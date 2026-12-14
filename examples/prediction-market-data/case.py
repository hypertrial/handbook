"""Reconcile a snapshot of synthetic market resolutions at a cutoff."""

from datetime import datetime, timezone


def timestamp(value):
    parsed = datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")
    return parsed.replace(tzinfo=timezone.utc)


def assess(partitions, required_partitions, cutoff, expected):
    if not required_partitions or set(partitions) != set(required_partitions):
        return False
    records = {}
    for rows in partitions.values():
        for row in rows:
            if row["id"] in records or timestamp(row["available_at"]) > timestamp(
                cutoff
            ):
                return False
            records[row["id"]] = row["resolution"]
    return bool(expected) and records == expected
