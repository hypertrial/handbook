"""Deterministic retry and schema migration models."""

import json
import random


class Worker:
    def __init__(self, effects):
        self.effects = effects
        self._applied = set()
        self.acknowledged = set()
        self.clock = 0

    def checkpoint(self, path):
        state = {
            "applied": sorted(self._applied),
            "acknowledged": sorted(self.acknowledged),
            "clock": self.clock,
        }
        path.write_text(json.dumps(state), encoding="utf-8")

    @classmethod
    def restart(cls, path, effects):
        persisted = json.loads(path.read_text(encoding="utf-8"))
        worker = cls(effects)
        worker._applied = set(persisted["applied"])
        worker.acknowledged = set(persisted["acknowledged"])
        worker.clock = persisted["clock"]
        return worker

    def deliver(self, job, crash_after_effect=False):
        self.clock += 1
        if job not in self._applied:
            self.effects[job] = self.effects.get(job, 0) + 1
            self._applied.add(job)
        if not crash_after_effect:
            self.acknowledged.add(job)


def migrate(records):
    """Replayable backfill from schema 1 to schema 2."""
    return {
        record["id"]: {
            "id": record["id"],
            "value": record["value"],
            "region": record.get("region", "unknown"),
        }
        for record in records
    }


class RollbackDataLoss(ValueError):
    """The prior schema cannot represent all data in the current records."""


def read_legacy(records):
    if any(record["region"] != "unknown" for record in records.values()):
        raise RollbackDataLoss("rollback would discard non-default region data")
    return [
        {"id": record["id"], "value": record["value"]} for record in records.values()
    ]


def paired_interval(before, after, seed=17, iterations=2000):
    if len(before) != len(after) or not before:
        raise ValueError("paired samples must have equal nonzero length")
    if type(iterations) is not int or iterations < 1:
        raise ValueError("resampling budget must be a positive integer")
    differences = [b - a for a, b in zip(before, after)]
    rng = random.Random(seed)
    means = sorted(
        sum(rng.choice(differences) for _ in differences) / len(differences)
        for _ in range(iterations)
    )
    return means[int(iterations * 0.025)], means[int(iterations * 0.975)]
