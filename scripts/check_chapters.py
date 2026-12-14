"""Check the checked-in chapter catalogue and its evidence routes."""

import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import sys

from check_examples import REFERENCE_CASES
from export_coverage import export_coverage
from requirements import parse_markers


ROOT = Path(__file__).resolve().parents[1]
MAKE_SNAPSHOT = "guide/make-v0.1.0.md"
MAKE_SHA256 = "6d396b83823f6e396d6c6793465fc443b7f684cef48a5b8d05605e768f6adff3"
PART_COUNTS = (4, 5, 5, 8, 6, 15, 3, 7, 5)
SECTIONS = (
    "Objective and scope",
    "Requirements",
    "Inputs and outputs",
    "Workflow",
    "Verification",
    "Anti-patterns",
    "Worked example",
    "References",
)
CATALOGUE_ENTRY = re.compile(r"- \[(\d{2}) · (.+)\]\((chapters/\d{2}-[a-z0-9-]+\.md)\)")
FINGERPRINTS = re.compile(
    r"^\s*- `([^`\n]+)`: `([0-9a-f]{64})`|^\| \[[^\]\n]+\]\(([^)\n]+)\) \| `([0-9a-f]{64})` \|",
    re.M,
)


def check_fingerprints(case: Path) -> list[str]:
    report = (case / "report.md").read_text(encoding="utf-8")
    fingerprints = FINGERPRINTS.findall(report)
    if not fingerprints:
        return [f"Missing source or fixture fingerprints in {case.name}/report.md"]
    errors = []
    for list_path, list_digest, table_path, table_digest in fingerprints:
        path = list_path or table_path
        artifact = (case / path).resolve()
        if not artifact.is_relative_to(case.resolve()) or not artifact.is_file():
            errors.append(
                f"Missing or out-of-scope evidence artifact: {case.name}/{path}"
            )
        elif sha256(artifact.read_bytes()).hexdigest() != (list_digest or table_digest):
            errors.append(f"Stale evidence fingerprint: {case.name}/{path}")
    return errors


def check_catalogue(root: Path, *, require_review: bool = False) -> list[str]:
    index = root / "guide" / "index.md"
    index_text = index.read_text(encoding="utf-8")
    catalogue = re.search(
        r"^## Chapter catalogue\n(.*?)(?=^## |\Z)", index_text, re.M | re.S
    )
    if catalogue is None:
        return ["Missing chapter catalogue in guide/index.md"]
    parts = re.split(r"^### Part [IVX]+ — [^\n]+$", catalogue[1], flags=re.M)[1:]
    chapters_by_part = [CATALOGUE_ENTRY.findall(part) for part in parts]
    all_entries = [entry for part in chapters_by_part for entry in part]
    errors = []
    snapshot = root / MAKE_SNAPSHOT
    if (
        not snapshot.is_file()
        or sha256(snapshot.read_bytes()).hexdigest() != MAKE_SHA256
    ):
        errors.append(f"Missing or changed Make standard snapshot: {MAKE_SNAPSHOT}")
    if tuple(len(part) for part in chapters_by_part) != PART_COUNTS:
        errors.append(
            "Chapter parts must contain 4, 5, 5, 8, 6, 15, 3, 7 and 5 chapters"
        )
    if [number for number, _, _ in all_entries] != [f"{n:02}" for n in range(1, 59)]:
        errors.append("Chapter catalogue must list 01 through 58 in order")
    paths = {root / "guide" / path for _, _, path in all_entries}
    if len(paths) != len(all_entries) or paths != set(
        (root / "guide/chapters").glob("*.md")
    ):
        errors.append("Canonical chapter paths must be unique and match guide/chapters")

    coverage = export_coverage(root / "guide" / "coverage.md", root)
    by_id = {row["id"]: row for row in coverage["topics"]}
    ids: Counter[str] = Counter()
    for number, title, relative in all_entries:
        path = root / "guide" / relative
        if not path.is_file():
            continue
        content = path.read_text(encoding="utf-8")
        if not content.startswith(f"# {number} · {title}\n"):
            errors.append(f"{relative}: heading must match the catalogue")
        if not path.name.startswith(f"{number}-"):
            errors.append(f"{relative}: filename must start with its chapter number")
        section_headings = re.findall(r"^## (.+)$", content, re.M)
        if tuple(section_headings) != SECTIONS:
            errors.append(f"{relative}: missing or reordered chapter sections")
        req_section = re.search(
            r"^## Requirements\n(.*?)(?=^## |\Z)", content, re.M | re.S
        )
        requirements, aliases = parse_markers(req_section[1] if req_section else "")
        chapter_ids = [identifier for identifier, _, _ in requirements] + [
            identifier for identifier, _ in aliases
        ]
        numbered = sorted(
            identifier for identifier in chapter_ids if identifier.startswith("CH")
        )
        if not numbered or numbered != [
            f"CH{number}-R{n:02}" for n in range(1, len(numbered) + 1)
        ]:
            errors.append(
                f"{relative}: use consecutive CH{number} requirement IDs or canonical references"
            )
        ids.update(chapter_ids)
        row = by_id.get(f"chapter-{number}")
        if (
            row is None
            or row["page"] != path.relative_to(root).as_posix()
            or row["topic"] != title
        ):
            errors.append(f"{relative}: missing matching coverage row")
        elif require_review and row["review"] == "Pending":
            errors.append(f"{relative}: independent chapter review is pending")
    errors.extend(
        f"Duplicate requirement ID {name}" for name, count in ids.items() if count > 1
    )

    for case in REFERENCE_CASES:
        case_path = root / "examples" / case
        if f"../examples/{case}/README.md)" not in index_text:
            errors.append(f"Reference case is absent from the index: {case}")
        for filename in ("README.md", "report.md"):
            if not (case_path / filename).is_file():
                errors.append(f"Missing reference case artifact: {case}/{filename}")
        if (case_path / "report.md").is_file():
            errors.extend(check_fingerprints(case_path))
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--require-review",
        action="store_true",
        help="fail when a chapter review is pending",
    )
    args = parser.parse_args()
    try:
        errors = check_catalogue(ROOT, require_review=args.require_review)
    except (OSError, ValueError) as error:
        print(f"Chapter catalogue could not be checked: {error}", file=sys.stderr)
        return 1
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(
        "Nine parts, 58 canonical chapter routes, coverage rows and nine reference-case reports passed."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
