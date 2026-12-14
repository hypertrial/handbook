"""Reference semantics for a grouped SQL projection."""


def reference(rows):
    """Return non-null group totals with at least one non-null amount."""
    groups: dict[str, int] = {}
    for key, amount in rows:
        if key is not None and amount is not None:
            groups[key] = groups.get(key, 0) + amount
    return sorted(groups.items())
