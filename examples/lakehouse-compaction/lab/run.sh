#!/usr/bin/env bash
set -euo pipefail
lab_dir="$(cd "$(dirname "$0")" && pwd)"
temp_dir="$(mktemp -d)"
trap 'rm -rf "$temp_dir"' EXIT
python_bin="${HANDBOOK_PYTHON:-python3}"
java -version
"$python_bin" -m venv "$temp_dir/venv"
"$temp_dir/venv/bin/python" -m pip install -r "$lab_dir/requirements.txt"
jar="$temp_dir/iceberg-spark-runtime.jar"
base='https://repo.maven.apache.org/maven2/org/apache/iceberg/iceberg-spark-runtime-3.5_2.12/1.8.1/iceberg-spark-runtime-3.5_2.12-1.8.1.jar'
curl --fail --location --silent --show-error "$base" -o "$jar"
curl --fail --location --silent --show-error "$base.sha512" -o "$jar.sha512"
"$temp_dir/venv/bin/python" - "$jar" <<'PY'
import hashlib
from pathlib import Path
import sys
jar = Path(sys.argv[1])
expected = jar.with_suffix(jar.suffix + ".sha512").read_text().split()[0]
actual = hashlib.sha512(jar.read_bytes()).hexdigest()
if expected.lower() != actual:
    raise SystemExit("Iceberg runtime SHA-512 does not match Maven metadata")
print("Iceberg runtime SHA-512", actual)
PY
export ICEBERG_RUNTIME_JAR="$jar"
"$temp_dir/venv/bin/python" "$lab_dir/run.py"
