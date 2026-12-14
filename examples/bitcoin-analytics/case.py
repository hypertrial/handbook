"""Replay a declared synthetic chain and reconcile a reorganization."""


def chain(blocks, tip):
    by_hash = {block["hash"]: block for block in blocks}
    if len(by_hash) != len(blocks):
        raise ValueError("duplicate block hash")
    result = []
    seen = set()
    while tip is not None:
        if tip in seen or tip not in by_hash:
            raise ValueError("cycle or missing parent")
        seen.add(tip)
        block = by_hash[tip]
        if block["work"] <= 0:
            raise ValueError("work must be positive")
        result.append(block)
        tip = block["parent"]
    return list(reversed(result))


def events(blocks):
    result = {}
    for block in blocks:
        for event in block["events"]:
            if event["id"] in result:
                raise ValueError("duplicate event identity")
            result[event["id"]] = event["value"]
    return result


def replay(blocks, previous_tip, next_tip):
    previous = chain(blocks, previous_tip)
    current = chain(blocks, next_tip)
    if sum(block["work"] for block in current) <= sum(
        block["work"] for block in previous
    ):
        raise ValueError("replacement chain must have greater work")
    if previous[0]["hash"] != current[0]["hash"]:
        raise ValueError("chains must share a genesis")
    common = 0
    for left, right in zip(previous, current):
        if left["hash"] != right["hash"]:
            break
        common += 1
    state = events(previous)
    for block in reversed(previous[common:]):
        for event in block["events"]:
            del state[event["id"]]
    for block in current[common:]:
        for event in block["events"]:
            if event["id"] in state:
                raise ValueError("duplicate event identity")
            state[event["id"]] = event["value"]
    return state


def reconcile(actual, expected, expected_total):
    return (
        bool(expected) and actual == expected and sum(actual.values()) == expected_total
    )
