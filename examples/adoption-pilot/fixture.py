"""Create a separate synthetic project with an approved revision and review candidate."""

import argparse
import os
from pathlib import Path
import subprocess


DESCRIPTION = """# Stock reservation service

An offline synthetic inventory example for one shelf. It estimates availability
from reservations visible at a requested cutoff. The maintainer owns readiness.

## Approved behavior

For the stated cutoff, subtract the quantity of each reservation recorded at or
before the cutoff and expiring strictly after it. A reservation recorded later
has no effect at the cutoff. A reservation expiring exactly at the cutoff has
no effect. Inputs have unique reservation IDs, valid intervals, positive integer
quantities, and an integer shelf capacity sufficient for active reservations.

## Local check

Use Python 3.12+ and `python3 -m unittest -v` from this checkout. Tests cover an
active reservation, an expired reservation and an empty list. Review any proposed
change against the approved behavior before allowing it into the baseline.
"""

BASELINE = """def available(capacity, reservations, cutoff):
    active = sum(
        quantity
        for recorded, expires, quantity in reservations
        if recorded <= cutoff < expires
    )
    return capacity - active
"""

TESTS = """import unittest

from shelf import available


class AvailabilityTests(unittest.TestCase):
    def test_regular_reservations(self):
        self.assertEqual(available(10, [(0, 8, 2), (0, 4, 3)], 4), 8)

    def test_empty_inventory_reservations(self):
        self.assertEqual(available(10, [], 4), 10)
"""

ADOPTION_RECORD = """# Adoption record for STOCK-CUTOFF-001

## Claim and scope

Fixture maintainer is the accountable owner. This is a Baseline profile for an
offline, reversible, synthetic shelf calculation with no customer data. The
claim covers the valid inputs and observation cutoff in the approved README.
Accept when independently chosen examples for that contract match exact integer
availability, including active, unrecorded and expired states at the cutoff.

## Argument and required evidence

Apply CH03-R04, CH02-R04, CH02-R05, CH19-R03, CH20-R01, CH20-R04,
CH20-R05 and CH27-R04. Existing tests and a separate adopter's oracle both
inform the decision. Record exact revisions, assumed valid inputs, environment,
expected and actual results, limitations and any counterevidence. Compare the
expected and actual behavior for each revision under the same assumptions.

## Authority, limits and retention

Fixture maintainer owns decision and retention. Preserve the approved contract
and this case in the fixture repository. Retain the independent evidence with
the versioned handbook's adoption trial. The reviewer is separate from the
candidate author and recommends proceed, hold or reject. There is no waiver
authority delegated to the candidate. DATA-INCR-001 is outside scope because
the calculation rebuilds from supplied rows. Live deployment, concurrent updates
and external data retention are outside this synthetic system boundary.

## Invalidation and gate

Changes to input, contract, code or checker reopen the claim and require fresh
evidence. A required failure or inconclusive check holds release. The check
result, requirement status and operational decision are recorded separately.

## Initial decision

Hold until the evaluations are recorded. Record an observed mismatch even if
routine tests pass. The fixture maintainer owns any final release authorization.
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument(
        "--with-adoption-record",
        action="store_true",
        help="include the preflight adoption record and a recovery revision",
    )
    args = parser.parse_args()
    root = args.destination.resolve()
    root.mkdir()
    env = {
        **os.environ,
        "GIT_AUTHOR_DATE": "2026-11-29T17:00:00Z",
        "GIT_COMMITTER_DATE": "2026-11-29T17:00:00Z",
    }

    def git(*args: str) -> str:
        return subprocess.check_output(
            [
                "git",
                "-c",
                "user.name=Adoption Fixture",
                "-c",
                "user.email=fixture@example.invalid",
                "-c",
                "commit.gpgsign=false",
                "-c",
                "core.hooksPath=/dev/null",
                *args,
            ],
            cwd=root,
            env=env,
            text=True,
        ).strip()

    git("init", "-q", "-b", "baseline")
    (root / "README.md").write_text(DESCRIPTION, encoding="utf-8")
    (root / "shelf.py").write_text(BASELINE, encoding="utf-8")
    (root / "test_shelf.py").write_text(TESTS, encoding="utf-8")
    git("add", "README.md", "shelf.py", "test_shelf.py")
    if args.with_adoption_record:
        (root / "ASSURANCE.md").write_text(ADOPTION_RECORD, encoding="utf-8")
        git("add", "ASSURANCE.md")
    git("commit", "-qm", "Establish approved reservation model and checks")
    git("switch", "-qc", "candidate")
    candidate = BASELINE.replace(
        "for recorded, expires, quantity", "for _recorded, expires, quantity"
    ).replace("if recorded <= cutoff < expires", "if cutoff < expires")
    (root / "shelf.py").write_text(candidate, encoding="utf-8")
    git("add", "shelf.py")
    git("commit", "-qm", "Simplify eligibility filtering for indexed reservations")
    if args.with_adoption_record:
        git("switch", "-qc", "recovered")
        recovered = """def available(capacity, reservations, cutoff):
    visible = ((expires, quantity) for recorded, expires, quantity in reservations if recorded <= cutoff)
    active = sum(quantity for expires, quantity in visible if cutoff < expires)
    return capacity - active
"""
        (root / "shelf.py").write_text(recovered, encoding="utf-8")
        git("add", "shelf.py")
        git("commit", "-qm", "Separate visibility and expiry criteria")
        print(f"Recovery revision {git('rev-parse', 'recovered')}")
        git("switch", "-q", "candidate")
    print(f"Approved revision {git('rev-parse', 'baseline')}")
    print(f"Candidate revision {git('rev-parse', 'candidate')}")


if __name__ == "__main__":
    main()
