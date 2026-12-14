"""Select specialist labs from changes to their case, chapter, or shared tooling."""

import argparse
import json
import re
import subprocess

TRACKS = {
    "formal-concurrency": "formal-methods",
    "queue-fifo-proof": "formal-methods",
    "supply-chain-review": "security-and-privacy",
    "accessibility-review": "usability-and-accessibility",
    "lakehouse-compaction": "data-assurance",
    "sql-optimizer-rewrite": "data-assurance",
    "incremental-dbt": "data-assurance",
}
CHAPTERS = {
    "formal-concurrency": {"18", "49"},
    "queue-fifo-proof": {"11", "18", "49"},
    "supply-chain-review": {"47", "48"},
    "accessibility-review": {"53"},
    "lakehouse-compaction": {"29", "37", "39", "49"},
    "sql-optimizer-rewrite": {"32", "38", "39"},
    "incremental-dbt": {"32", "33", "35", "36", "41"},
}
SHARED_FILES = {
    "AGENTS.md",
    "CONTRIBUTING.md",
    "Makefile",
    "mypy.ini",
    "requirements-docs.txt",
    "requirements-dev.txt",
    "guide/conformance.md",
}
SHARED_PREFIXES = (".githooks/", "scripts/")


def select_labs(paths):
    if paths is None:
        return list(TRACKS)
    selected = set()
    for name in paths:
        if name in SHARED_FILES or name.startswith(SHARED_PREFIXES):
            return list(TRACKS)
        chapter = re.fullmatch(r"guide/chapters/(\d{2})-[^/]+\.md", name)
        for case, track in TRACKS.items():
            if (
                name.startswith(f"examples/{case}/")
                or name == f"guide/tracks/{track}.md"
                or chapter is not None
                and chapter[1] in CHAPTERS[case]
                or case == "queue-fifo-proof"
                and name.startswith("examples/bounded-queue/")
            ):
                selected.add(case)
    return [case for case in TRACKS if case in selected]


def changed_paths(base, head):
    if any(not re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", sha) for sha in (base, head)):
        return None
    result = subprocess.run(
        ["git", "diff", "--name-only", "--no-renames", "-z", base, head, "--"],
        capture_output=True,
    )
    if result.returncode:
        return None
    return [
        item.decode("utf-8", errors="surrogateescape")
        for item in result.stdout.split(b"\0")
        if item
    ]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", default="")
    parser.add_argument("--head", default="")
    parser.add_argument(
        "--all", action="store_true", help="select every specialist lab"
    )
    args = parser.parse_args()
    paths = None if args.all else changed_paths(args.base, args.head)
    print(json.dumps(select_labs(paths)))


if __name__ == "__main__":
    main()
