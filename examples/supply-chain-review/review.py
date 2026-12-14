"""Illustrative release evidence review over synthetic in-memory records."""

from datetime import date
from hashlib import sha256


def review(manifest, inventory, artifact, provenance, exceptions, records, today):
    findings: list[tuple[str, list[str] | str | None]] = []
    missing = set(manifest) - set(inventory)
    if missing:
        findings.append(("missing component", sorted(missing)))
    actual = sha256(artifact).hexdigest()
    if provenance.get("sha256") != actual:
        findings.append(("digest mismatch", actual))
    if not provenance.get("builder") or not provenance.get("source_revision"):
        findings.append(("incomplete provenance", None))
    for component in inventory:
        if component not in manifest:
            expiry = exceptions.get(component)
            if expiry is None or expiry < today:
                findings.append(("unapproved component", component))
    for record in records:
        if record["delete_by"] < today:
            findings.append(("over-retained record", record["id"]))
    return findings


def fixture():
    artifact = b"synthetic release\n"
    return dict(
        manifest={"queue", "runtime"},
        inventory={"queue", "runtime"},
        artifact=artifact,
        provenance={
            "sha256": sha256(artifact).hexdigest(),
            "builder": "example-builder",
            "source_revision": "r1",
        },
        exceptions={},
        records=[{"id": "sample", "delete_by": date(2026, 12, 31)}],
        today=date(2026, 11, 28),
    )
