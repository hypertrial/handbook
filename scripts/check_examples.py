"""Run the portable handbook cases in isolated unittest processes."""

import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
REFERENCE_CASES = (
    "lakehouse-compaction",
    "sql-optimizer-rewrite",
    "financial-attribution",
    "incremental-dbt",
    "bitcoin-analytics",
    "prediction-market-data",
    "quantitative-backtesting",
    "scientific-analysis",
    "ai-generated-change",
)
REFERENCE_REQUIREMENTS = {
    "lakehouse-compaction": "CH37-R01",
    "sql-optimizer-rewrite": "CH38-R01",
    "financial-attribution": "DATA-INCR-001, CH36-R01",
    "incremental-dbt": "DATA-INCR-001, CH41-R02",
    "bitcoin-analytics": "CH40-R01",
    "prediction-market-data": "CH30-R01, CH42-R01",
    "quantitative-backtesting": "CH45-R01, CH45-R02",
    "scientific-analysis": "CH44-R01, CH46-R01",
    "ai-generated-change": "CH22-R01, CH20-R04, CH27-R04",
}
CASES = (
    "bounded-queue",
    "data-assurance",
    "formal-concurrency",
    "supply-chain-review",
    "safety-watchdog",
    "reliability-recovery",
    "queue-migration-release",
    "persistent-migration",
    "data-retirement",
    "agent-assurance",
    "tenant-privacy",
    "accessibility-review",
    *REFERENCE_CASES,
)


def check_case(path: Path) -> str:
    if not any(path.glob("test_*.py")):
        return "not run"
    try:
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/run_case.py"), str(path)],
            cwd=ROOT,
            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
            timeout=60,
        )
    except subprocess.TimeoutExpired:
        print("Portable case exceeded 60 seconds", file=sys.stderr)
        return "inconclusive"
    except OSError as error:
        print(f"Portable case could not run: {error}", file=sys.stderr)
        return "error"
    return {0: "pass", 1: "fail", 2: "error", 3: "inconclusive"}.get(
        result.returncode, "error"
    )


def main() -> int:
    unresolved = []
    for name in CASES:
        print(f"\n=== {name} ===", flush=True)
        if name in REFERENCE_REQUIREMENTS:
            print(f"Handbook requirements: {REFERENCE_REQUIREMENTS[name]}", flush=True)
        outcome = check_case(ROOT / "examples" / name)
        print(f"Check result: {outcome}", flush=True)
        if outcome != "pass":
            unresolved.append(f"{name} ({outcome})")
    if unresolved:
        print("Required case gate held: " + ", ".join(unresolved), file=sys.stderr)
        return 1
    print(f"Passed {len(CASES)} portable cases")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
