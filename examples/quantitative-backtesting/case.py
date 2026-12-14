"""Evaluate a fixed sign rule only after checking temporal availability."""

from datetime import date


def assess(rows, train_end, test_start):
    train_end = date.fromisoformat(train_end)
    test_start = date.fromisoformat(test_start)
    if train_end >= test_start or not rows:
        return None
    train = []
    test = []
    days = set()
    for row in rows:
        day = date.fromisoformat(row["day"])
        available = date.fromisoformat(row["feature_available"])
        if day in days or available >= day or row["feature"] not in (-1, 1):
            return None
        if row["outcome"] not in (-1, 1):
            return None
        days.add(day)
        if day <= train_end:
            train.append(row)
        elif day >= test_start:
            test.append(row)
        else:
            return None
    if not train or not test:
        return None
    return (sum(row["feature"] == row["outcome"] for row in test), len(test))
