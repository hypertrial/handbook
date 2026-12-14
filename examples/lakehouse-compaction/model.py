"""Compare compaction snapshots as multisets of complete typed records."""

from collections import Counter


def reconcile(before, after):
    """Report lost and added rows, retaining repeated identical rows."""
    source = Counter(before)
    target = Counter(after)
    return {"missing": source - target, "extra": target - source}
