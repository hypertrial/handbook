"""Reproduce a seeded Monte Carlo estimate of a finite fixture mean."""

import math
import random


def estimate(observations, sample_size, repetitions, seed):
    if not observations or sample_size < 1 or repetitions < 1:
        raise ValueError("a nonempty sample and positive budget are required")
    if any(not math.isfinite(value) for value in observations):
        raise ValueError("observations must be finite")
    generator = random.Random(seed)
    means = []
    for _ in range(repetitions):
        sample = [generator.choice(observations) for _ in range(sample_size)]
        means.append(sum(sample) / sample_size)
    return sum(means) / len(means)


def assess(observed, reference, tolerance):
    return (
        math.isfinite(observed)
        and math.isfinite(reference)
        and tolerance >= 0
        and abs(observed - reference) <= tolerance
    )
