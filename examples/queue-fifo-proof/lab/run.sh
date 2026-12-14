#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
command -v lean >/dev/null
grep -Fx 'leanprover/lean4:v4.36.0' lean-toolchain.txt
lean --version | grep -F 'Lean (version 4.36.0,'
proof_dir=$(mktemp -d "${RUNNER_TEMP:-/tmp}/fifo-proof.XXXXXX")
trap 'rm -rf "$proof_dir"' EXIT
lean -o "$proof_dir/Queue.olean" Queue.lean > "$proof_dir/axioms"
cat "$proof_dir/axioms"
grep -Fx "'fifo_all_traces' depends on axioms: [propext]" "$proof_dir/axioms"
LEAN_PATH="$proof_dir" lean --run Main.lean > "$proof_dir/model-output"
python3 conformance.py "$proof_dir/model-output"
