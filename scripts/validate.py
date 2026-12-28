"""Check terms/ against the pinned standards index in upstream/.

Usage: python3 scripts/validate.py [--root DIR]

Prints one 'path:line: message' line per problem to stderr and exits 1 when
any problem exists. Exits 0 and prints a summary otherwise.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from handbook_lib import load_repository

REPO_ROOT = Path(__file__).resolve().parent.parent


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate terms/ against upstream/.")
    parser.add_argument(
        "--root",
        type=Path,
        default=REPO_ROOT,
        help="repository root to check (default: this repository)",
    )
    args = parser.parse_args(argv)
    repo = load_repository(args.root)
    if repo.problems:
        for problem in repo.problems:
            print(problem.render(), file=sys.stderr)
        return 1
    print(f"ok: {len(repo.terms)} terms validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
