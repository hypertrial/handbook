"""Select specialist labs from changes to their case tree."""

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
# Prose and shared tooling select no lab: a tag, or make pre-push, runs them all.


def select_labs(paths):
    if paths is None:
        return list(TRACKS)
    selected = set()
    for name in paths:
        for case in TRACKS:
            if (
                name.startswith(f"examples/{case}/")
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
