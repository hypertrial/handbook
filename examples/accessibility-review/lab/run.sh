#!/usr/bin/env bash
set -euo pipefail
lab_dir="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
python3 "$lab_dir/browser_checks.py"
