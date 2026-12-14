#!/usr/bin/env bash
set -euo pipefail
lab_dir="$(cd "$(dirname "$0")" && pwd)"
temp_dir="$(mktemp -d)"
trap 'rm -rf "$temp_dir"' EXIT
python_bin="${HANDBOOK_PYTHON:-python3}"
"$python_bin" -m venv "$temp_dir/venv"
"$temp_dir/venv/bin/python" -m pip install -r "$lab_dir/requirements.txt"
export PATH="$temp_dir/venv/bin:$PATH"
python "$lab_dir/run.py"
