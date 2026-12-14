"""Build or check the versioned requirement register from the chapter catalogue."""

import argparse
import json
from pathlib import Path
import re
import sys

from markdown_it import MarkdownIt


ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "guide/requirements.json"
# Preserve the original schema-1 provenance field for existing consumers.
ORIGINAL_BASELINE = "2026-11-29T17:25:17.687Z"
MARKER = re.compile(
    r"\*\*(CH\d{2}-R\d{2}|DATA-INCR-001) (MUST|SHOULD|MAY)\.\*\* (.+)", re.S
)
ALIAS = re.compile(r"\*\*(CH\d{2}-R\d{2}) references (CH\d{2}-R\d{2})\.\*\*")
PARSER = MarkdownIt("commonmark")
ROLES = (
    "Assurance owner",
    "Decision owner",
    "Risk owner",
    "Delegating owner",
    "Repository maintainer",
    "Build maintainer",
    "Documentation owner",
    "Environment owner",
    "Repository maintainer",
    "Product owner",
    "Contract owner",
    "Architecture owner",
    "Risk owner",
    "Implementation owner",
    "Verification lead",
    "Test owner",
    "Analysis owner",
    "Formal verification lead",
    "Assurance lead",
    "Evidence custodian",
    "CI owner",
    "Agent policy owner",
    "Release owner",
    "Deployment owner",
    "Service owner",
    "Incident owner",
    "Claim owner",
    "Retirement owner",
    "Data architect",
    "Dataset owner",
    "Ingestion owner",
    "Transformation owner",
    "Model owner",
    "Metric owner",
    "Pipeline owner",
    "Reconciliation owner",
    "Storage owner",
    "Query engine owner",
    "Interoperability owner",
    "Stream owner",
    "Lineage owner",
    "Data operations owner",
    "Data governance owner",
    "Numerical method owner",
    "Research lead",
    "Scientific method owner",
    "Security and privacy owner",
    "Supply-chain owner",
    "Distributed system owner",
    "Reliability owner",
    "AI product owner",
    "Safety owner",
    "Accessibility owner",
    "Assurance method owner",
    "Reference repository owner",
    "Case owner",
    "Assurance lead",
    "Assessment owner",
)
GATES = {
    "MUST": "An applicable unmet requirement is unsatisfied. Required automated evidence keeps its original result and blocks the automated gate when it fails or is unavailable.",
    "SHOULD": "Apply by default. Record the scope-based rationale and authority for a deviation.",
    "MAY": "Optional. Record the declared evidence for any assurance claim that relies on it.",
}


def parse_markers(
    text: str,
) -> tuple[list[tuple[str, str, str]], list[tuple[str, str]]]:
    requirements = []
    aliases = []
    list_depth = 0
    for token in PARSER.parse(text):
        if token.type == "list_item_open":
            list_depth += 1
        elif token.type == "list_item_close":
            list_depth -= 1
        elif token.type == "inline" and list_depth == 1:
            if requirement := MARKER.fullmatch(token.content):
                requirements.append(
                    (requirement[1], requirement[2], " ".join(requirement[3].split()))
                )
            elif alias := ALIAS.match(token.content):
                aliases.append((alias[1], alias[2]))
    return requirements, aliases


def register() -> str:
    entries = []
    references = []
    seen = set()
    for chapter in sorted((ROOT / "guide/chapters").glob("*.md")):
        path = chapter.relative_to(ROOT).as_posix()
        text = chapter.read_text(encoding="utf-8")
        body, after = text.split("\n## Requirements\n", maxsplit=1)
        scope = body.split("\n## Objective and scope\n", maxsplit=1)[1].strip()
        requirements = after.split("\n## Inputs and outputs\n", maxsplit=1)[0]
        chapter_requirements, chapter_aliases = parse_markers(requirements)
        for identifier, level, behavior in chapter_requirements:
            if identifier in seen:
                raise ValueError(f"Duplicate requirement ID: {identifier}")
            seen.add(identifier)
            entry = {
                "id": identifier,
                "chapter": path,
                "level": level,
                "behavior": behavior,
                "applicability": scope,
                "owner": ROLES[int(chapter.name[:2]) - 1],
                "evidence": [f"{path}#verification", f"{path}#worked-example"],
                "gate": GATES[level],
                "invalidation": "Reassess when the artifact, scope, requirements, verification method, or assumptions supporting this claim change.",
            }
            if identifier == "DATA-INCR-001":
                entry.update(
                    {
                        "applicability": "A dataset or model is maintained incrementally.",
                        "evidence": [
                            f"{path}#verification",
                            "examples/incremental-dbt/report.md",
                            "examples/financial-attribution/report.md",
                        ],
                        "invalidation": "Changes to the transformation, source contract, input version, temporal policy, comparator, or relevant execution environment.",
                    }
                )
            entries.append(entry)
        for identifier, canonical in chapter_aliases:
            if identifier in seen:
                raise ValueError(f"Duplicate requirement ID: {identifier}")
            seen.add(identifier)
            references.append(
                {"id": identifier, "chapter": path, "canonical_id": canonical}
            )
    canonical_ids = {row["id"] for row in entries}
    if "DATA-INCR-001" not in canonical_ids or len(seen) < 174:
        raise ValueError("Canonical requirements or DATA-INCR-001 are missing")
    for row in references:
        if row["canonical_id"] not in canonical_ids:
            raise ValueError(
                f"Unknown canonical requirement for {row['id']}: {row['canonical_id']}"
            )
    return (
        json.dumps(
            {
                "schema_version": 1,
                "notion_baseline": ORIGINAL_BASELINE,
                "requirements": entries,
                "references": references,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write",
        action="store_true",
        help="regenerate the checked-in register after a spec change",
    )
    args = parser.parse_args()
    try:
        expected = register()
        if args.write:
            REGISTER.write_text(expected, encoding="utf-8")
        elif REGISTER.read_text(encoding="utf-8") != expected:
            raise ValueError(
                "Requirement register drift. Review changed requirements and regenerate with scripts/requirements.py --write."
            )
    except (OSError, ValueError) as error:
        print(f"Requirement register check failed: {error}", file=sys.stderr)
        return 1
    records = json.loads(expected)
    print(
        f"{'Wrote' if args.write else 'Checked'} {len(records['requirements'])} requirements and {len(records['references'])} shared-rule references."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
