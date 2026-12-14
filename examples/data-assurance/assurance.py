"""Small synthetic data-assurance case with explicit boundaries."""

from collections import Counter, defaultdict
from datetime import datetime
from fractions import Fraction
from math import sqrt
import json
import re


UTC_TIMESTAMP = re.compile(
    r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]{1,6})?Z"
)


def normalize(record):
    if not isinstance(record, dict):
        raise ValueError("unsupported record or schema version")
    version = record.get("version")
    if type(version) is not int or version not in (1, 2):
        raise ValueError("unsupported record or schema version")
    required = ("event_id", "job_id", "event_type", "timestamp")
    if any(not isinstance(record.get(key), str) or not record[key] for key in required):
        raise ValueError("missing or invalid field")
    if record["event_type"] not in ("submitted", "completed"):
        raise ValueError("invalid event type")
    timestamp = record["timestamp"]
    if not UTC_TIMESTAMP.fullmatch(timestamp):
        raise ValueError(
            "expected a full UTC timestamp with up to six fractional digits"
        )
    try:
        datetime.fromisoformat(timestamp)
    except ValueError as exc:
        raise ValueError("invalid timestamp") from exc
    if version == 1 and "source_region" in record:
        raise ValueError("source region requires schema version 2")
    region = record.get("source_region", "unknown")
    if not isinstance(region, str) or not region:
        raise ValueError("invalid source region")
    return {**{key: record[key] for key in required}, "source_region": region}


def ingest(records):
    """Return accepted identity map and quarantined records.

    Conflicting IDs are fully quarantined, independent of arrival order.
    """
    variants = defaultdict(list)
    quarantine = []
    for record in records:
        try:
            event = normalize(record)
        except ValueError as exc:
            quarantine.append(
                {"reason": "invalid", "detail": str(exc), "record": record}
            )
            continue
        variants[event["event_id"]].append((event, record))
    accepted = {}
    for event_id, records_for_id in variants.items():
        events = [event for event, _ in records_for_id]
        if any(event != events[0] for event in events[1:]):
            for _, original in records_for_id:
                quarantine.append(
                    {"reason": "conflicting_id", "detail": event_id, "record": original}
                )
        else:
            accepted[event_id] = events[0]
    quarantine.sort(key=lambda entry: json.dumps(entry, sort_keys=True))
    return accepted, quarantine


def job_states(events):
    """Materialize last event in event-time order, using ID as tie-breaker."""
    ordered = sorted(
        events.values(),
        key=lambda row: (datetime.fromisoformat(row["timestamp"]), row["event_id"]),
    )
    states = {}
    for event in ordered:
        states[event["job_id"]] = event["event_type"]
    return states


def reconcile(source, target):
    """Compare identities, contents and event-time job states."""
    source_ids, target_ids = set(source), set(target)
    return {
        "missing": sorted(source_ids - target_ids),
        "extra": sorted(target_ids - source_ids),
        "changed": sorted(
            key for key in source_ids & target_ids if source[key] != target[key]
        ),
        "state_mismatch": job_states(source) != job_states(target),
    }


def recall_by_group(rows):
    groups = defaultdict(list)
    for row in rows:
        groups[row["group"]].append(row)
    results: dict[str, dict[str, int | float | tuple[float, float] | str | None]] = {}
    z = 1.959963984540054
    for group, items in sorted(groups.items()):
        positives = [item for item in items if item["label"] == 1]
        n = len(positives)
        hits = sum(item["prediction"] == 1 for item in positives)
        if not n:
            results[group] = {
                "hits": 0,
                "n": 0,
                "recall": None,
                "interval": None,
                "status": "insufficient",
            }
            continue
        p = hits / n
        denominator = 1 + z * z / n
        center = (p + z * z / (2 * n)) / denominator
        radius = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denominator
        results[group] = {
            "hits": hits,
            "n": n,
            "recall": p,
            "interval": (center - radius, center + radius),
            "status": "sufficient" if n >= 20 else "insufficient",
        }
    return results


def subgroup_alert(results):
    eligible = [
        Fraction(row["hits"], row["n"])
        for row in results.values()
        if row["status"] == "sufficient"
    ]
    if len(eligible) >= 2 and max(eligible) - min(eligible) > Fraction(1, 10):
        return "review"
    if len(eligible) < 2 or any(
        row["status"] == "insufficient" for row in results.values()
    ):
        return "insufficient"
    return "no alert"


def drift(first, second):
    if not first or not second:
        return None, "insufficient"
    a, b = Counter(first), Counter(second)
    total = sum(
        abs(a[key] * len(second) - b[key] * len(first)) for key in a.keys() | b.keys()
    )
    distance = Fraction(total, 2 * len(first) * len(second))
    return float(distance), "review" if distance > Fraction(1, 5) else "no alert"
