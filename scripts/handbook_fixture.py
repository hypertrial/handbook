"""A small, valid handbook repository for the unit tests.

Tests copy it into a temporary directory and then change one file at a time.
Nothing here touches the real terms/ or upstream/ directories.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Final

from handbook_lib import REPOSITORY, sha256_hex

INDEX: Final[dict[str, Any]] = {
    "schema": 1,
    "version": "1.0.0",
    "standards": [
        {
            "anchors": ["make-command-standard", "execution-and-results", "terms"],
            "id": "make",
            "path": "standards/make.md",
            "terms": [
                {
                    "anchor": "terms",
                    "definition": "One of the twelve command names in the Commands table.",
                    "id": "core-target",
                    "term": "core target",
                },
                {
                    "anchor": "terms",
                    "definition": (
                        "An automated aggregate that passes only when every required check passes."
                    ),
                    "id": "gate",
                    "term": "gate",
                },
            ],
            "title": "Make command standard",
        }
    ],
}

GATE: Final = """---
id: gate
term: Gate
family: standards
see: [core-target]
standard: make#terms
---
Definition: An automated aggregate that passes only when every required check it runs passes.

Example: `make ci` fails when any required check fails, so one failing test blocks the push.
"""

CORE_TARGET: Final = """---
id: core-target
term: Core target
family: standards
standard: make#terms
---
Definition: One of the twelve command names in the Make standard's Commands table.

Example: `make test` and `make lint` are both core targets.
"""

EVIDENCE_REUSE: Final = """---
id: evidence-reuse
term: Evidence reuse
family: assurance
see: [gate]
---
Definition: Reusing a prior check result only when its inputs still match.

Example: A passing run from yesterday counts only if the code and tools are unchanged.
"""

SOURCE_FILE: Final = """---
id: source-file
term: Source file
family: data
---
Definition: A registered raw file from the publisher.

Example: `sales-2026.csv` is a source file until it is frozen into a snapshot.
"""

TERMS: Final[dict[str, str]] = {
    "core-target": CORE_TARGET,
    "evidence-reuse": EVIDENCE_REUSE,
    "gate": GATE,
    "source-file": SOURCE_FILE,
}


def index_bytes(index: dict[str, Any] | None = None) -> bytes:
    return (json.dumps(INDEX if index is None else index, indent=2, sort_keys=True) + "\n").encode(
        "utf-8"
    )


FIXTURE_COMMIT: Final = "e" * 40


def sha256_of_index() -> str:
    return sha256_hex(index_bytes())


def lock_bytes(sha256: str, tag: str = "v1.0.0", commit: str = FIXTURE_COMMIT) -> bytes:
    lock = {"repository": REPOSITORY, "tag": tag, "commit": commit, "sha256": sha256}
    return (json.dumps(lock, indent=2) + "\n").encode("utf-8")


def write_upstream(
    root: Path,
    index: dict[str, Any] | None = None,
    tag: str = "v1.0.0",
    commit: str = FIXTURE_COMMIT,
) -> None:
    """Write the index and a lock that matches it."""
    data = index_bytes(index)
    (root / "upstream").mkdir(parents=True, exist_ok=True)
    (root / "upstream" / "standards.json").write_bytes(data)
    (root / "upstream" / "standards.lock").write_bytes(lock_bytes(sha256_hex(data), tag, commit))


def make_repo(root: Path) -> None:
    """Write the valid fixture into root."""
    write_upstream(root)
    (root / "VERSION").write_text("1.0.0\n", encoding="utf-8")
    (root / "terms").mkdir(parents=True, exist_ok=True)
    for term_id, text in TERMS.items():
        (root / "terms" / f"{term_id}.md").write_text(text, encoding="utf-8")
