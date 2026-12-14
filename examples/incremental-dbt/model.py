"""Deterministic full and incremental models for versioned synthetic events."""


def full_build(events, cutoff):
    """Select latest version of each identity visible at the supplied cutoff."""
    result = {}
    for event in sorted(events, key=lambda row: (row["observed"], row["version"])):
        if event["observed"] <= cutoff:
            result[event["id"]] = event
    return result


def incremental(existing, events, cutoff, previous_cutoff):
    """Upsert visible versions, including late arriving corrections."""
    if cutoff < previous_cutoff:
        raise ValueError("incremental cutoff must not decrease")
    if any(row not in events for row in existing.values()):
        raise ValueError("prior materialized source version is missing")
    result = dict(existing)
    for key, event in full_build(events, cutoff).items():
        prior = result.get(key)
        if prior is None or (event["observed"], event["version"]) > (
            prior["observed"],
            prior["version"],
        ):
            result[key] = event
    return result
