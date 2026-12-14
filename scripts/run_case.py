"""Run one required portable test suite and distinguish an empty or skipped run."""

from pathlib import Path
import sys
import unittest


def main() -> int:
    directory = Path(sys.argv[1])
    try:
        tests = unittest.TestLoader().discover(str(directory))
    except (ImportError, OSError) as error:
        print(f"Unable to load portable cases: {error}", file=sys.stderr)
        return 2
    result = unittest.TextTestRunner(verbosity=2).run(tests)
    if result.errors:
        return 2
    if not result.wasSuccessful():
        return 1
    if result.testsRun == 0 or result.skipped or result.expectedFailures:
        print(
            "Required suite has an empty, skipped, or expected-failing run",
            file=sys.stderr,
        )
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
