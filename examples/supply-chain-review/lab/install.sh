#!/bin/sh
set -eu
: "${LAB_BIN_DIR:?Set LAB_BIN_DIR to the installation directory}"
case "$(uname -s)-$(uname -m)" in
  Linux-x86_64) asset=cyclonedx-linux-x64; digest=1daceab1a7613603072db34d406659f0865623a4f137637440764cb9aa31236c ;;
  Linux-aarch64) asset=cyclonedx-linux-arm64; digest=f5e06b0ca05895feb39fb0d66443d6c64a50a7ac545e20a01b193b09adb1be9f ;;
  Darwin-arm64) asset=cyclonedx-osx-arm64; digest=d14e98223a2aff50b416eaebee0577566ff16e8b86a85cbb12c5a43b39f55f40 ;;
  Darwin-x86_64) asset=cyclonedx-osx-x64; digest=d38e495afdcb5b999b4e23dc61be0b06243fb253d8e849ec873ffabdb38d6013 ;;
  *) echo 'Unsupported platform' >&2; exit 2 ;;
esac
tmp_dir=$(mktemp -d)
trap 'rm -rf "$tmp_dir"' EXIT HUP INT TERM
curl -fsSL "https://github.com/CycloneDX/cyclonedx-cli/releases/download/v0.29.1/$asset" -o "$tmp_dir/cyclonedx"
python3 - "$tmp_dir/cyclonedx" "$digest" <<'PY'
import hashlib, pathlib, sys
actual = hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest()
if actual != sys.argv[2]:
    raise SystemExit(f'checksum mismatch: {actual}')
PY
mkdir -p "$LAB_BIN_DIR"
install -m 755 "$tmp_dir/cyclonedx" "$LAB_BIN_DIR/cyclonedx"
