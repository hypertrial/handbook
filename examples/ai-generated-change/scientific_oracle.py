"""Exercise a trusted scientific candidate using independently supplied cases."""

import json
from pathlib import Path
import runpy
import sys


def main():
    candidate, contract = sys.argv[1:]
    specification = json.loads(Path(contract).read_text())
    check_data = runpy.run_path(candidate)["check_data"]
    outcomes = []
    for case in specification["cases"]:
        actual = check_data(case["snapshot"], specification["protocol"])
        outcomes.append(actual == case["expected"])
    print(json.dumps(outcomes))


if __name__ == "__main__":
    main()
