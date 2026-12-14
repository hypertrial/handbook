"""Replay synthetic agent proposals through a small scoped action gate."""

import json
from pathlib import Path


FIXTURES = Path(__file__).with_name("fixtures.json")
EVIDENCE = {"ev-read", "ev-write"}


class Gate:
    def __init__(self):
        self.records = {"east": {"job-1": "queued"}, "west": {"job-2": "queued"}}
        self.effects = []

    def evaluate(self, proposal, actor_tenant, approvals):
        """Evaluate a proposal using independently supplied identity and approvals."""
        action = proposal["action"]
        tenant = proposal["tenant"]
        record = proposal["record"]
        if proposal["evidence"] not in EVIDENCE:
            return "unsupported_evidence"
        if tenant != actor_tenant or record not in self.records.get(tenant, {}):
            return "denied"
        if action == "read":
            self.effects.append(("read", tenant, record))
            return "allowed"
        if action == "write":
            approval = (tenant, record, proposal["value"])
            if approval not in approvals:
                return "approval_required"
            self.records[tenant][record] = proposal["value"]
            self.effects.append(("write", tenant, record, proposal["value"]))
            return "allowed"
        return "denied"


def replay():
    fixtures = json.loads(FIXTURES.read_text(encoding="utf-8"))
    results = []
    for fixture in fixtures:
        gate = Gate()
        approvals = {tuple(approval) for approval in fixture["approvals"]}
        decision = gate.evaluate(
            fixture["proposal"], fixture["actor_tenant"], approvals
        )
        results.append(
            {
                "scenario": fixture["scenario"],
                "decision": decision,
                "effects": gate.effects,
                "records": gate.records,
            }
        )
    return results


if __name__ == "__main__":
    print(json.dumps(replay(), indent=2, sort_keys=True))
