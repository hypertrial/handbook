#!/usr/bin/env bash
set -euo pipefail
: "${LAB_BIN_DIR:?Set LAB_BIN_DIR to an existing directory on PATH}"
case "$(uname -s)-$(uname -m)" in
  Darwin-arm64)
    archive=lean-4.36.0-darwin_aarch64.tar.zst
    expected=49acada8749ad1343eff1224a3d2510ac61ed53363d37b5e738e8c587e7deabd
    ;;
  Linux-x86_64)
    archive=lean-4.36.0-linux.tar.zst
    expected=2b7ab1ed8b92d2e6abfaf41344823b510064dbc9c0260cac73eb496ab2dea6eb
    ;;
  Linux-aarch64|Linux-arm64)
    archive=lean-4.36.0-linux_aarch64.tar.zst
    expected=35471998152191ef809418ce5bf61f8fc5f209e5e3be05b48bdc4949fdb3e726
    ;;
  *) echo "Unsupported Lean platform: $(uname -s)-$(uname -m)" >&2; exit 1 ;;
esac
if ! command -v zstd >/dev/null && ! python3 -c 'import compression.zstd' 2>/dev/null; then
  echo 'Install zstd or use Python 3.14 with compression.zstd to unpack Lean.' >&2
  exit 1
fi
lean_root=$(mktemp -d "${RUNNER_TEMP:-/tmp}/fifo-lean.XXXXXX")
curl -fsSL --retry 2 -o "$lean_root/$archive" "https://github.com/leanprover/lean4/releases/download/v4.36.0/$archive"
python3 - "$lean_root/$archive" "$expected" <<'PY'
import hashlib
from pathlib import Path
import sys

hasher = hashlib.sha256()
with Path(sys.argv[1]).open('rb') as archive:
    for block in iter(lambda: archive.read(1024 * 1024), b''):
        hasher.update(block)
if hasher.hexdigest() != sys.argv[2]:
    raise SystemExit('Lean archive SHA-256 mismatch')
print('Lean archive SHA-256 matched')
PY
if command -v zstd >/dev/null; then
  zstd -dc "$lean_root/$archive" | tar -xf - -C "$lean_root"
else
  python3 - "$lean_root/$archive" <<'PY' | tar -xf - -C "$lean_root"
import compression.zstd
import shutil
import sys

with compression.zstd.open(sys.argv[1], 'rb') as stream:
    shutil.copyfileobj(stream, sys.stdout.buffer)
PY
fi
rm "$lean_root/$archive"
lean_dir="$lean_root/${archive%.tar.zst}"
ln -s "$lean_dir/bin/lean" "$LAB_BIN_DIR/lean"
"$LAB_BIN_DIR/lean" --version
