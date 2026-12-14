"""Allocate integer minor units and reconcile identity and value."""

from collections import Counter


def allocate(amount, weights):
    """Allocate signed integer cents by largest remainder with key tie-breaking."""
    if type(amount) is not int:
        raise ValueError("amount must be integer cents")
    if (
        not weights
        or any(not isinstance(key, str) or not key for key in weights)
        or any(type(weight) is not int for weight in weights.values())
        or any(weight < 0 for weight in weights.values())
        or sum(weights.values()) == 0
    ):
        raise ValueError("weights must be nonnegative with positive total")
    total = sum(weights.values())
    sign = -1 if amount < 0 else 1
    amount = abs(amount)
    shares = {key: amount * weight // total for key, weight in weights.items()}
    residual = amount - sum(shares.values())
    order = sorted(weights, key=lambda key: (-(amount * weights[key] % total), key))
    for key in order[:residual]:
        shares[key] += 1
    return {key: sign * cents for key, cents in shares.items()}


def reconcile(expected, actual):
    """Compare transaction, recipient, and cents triples as a multiset."""
    return Counter(expected) == Counter(actual)
