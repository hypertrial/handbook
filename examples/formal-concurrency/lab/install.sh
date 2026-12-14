#!/bin/sh
set -eu
: "${LAB_BIN_DIR:?Set LAB_BIN_DIR to an existing directory on PATH}"
lab_dir=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
repo_commit=6ad1cd428ee10f2308a4ee6cfc30f9de4dffd8a6
repo_sha256=8b740a6589ab4b3fcd3d9e0de61622413cbcc04ea9e69aed6f6bba1df5e007f6
lab_root=$(mktemp -d "${RUNNER_TEMP:-/tmp}/herd-opam.XXXXXX")
export OPAMROOT="$lab_root"
installed=false
cleanup_failed_install() {
  if [ "$installed" = false ]; then
    rm -rf "$lab_root"
  fi
}
trap cleanup_failed_install EXIT HUP INT TERM

# The opam repository snapshot carries checksums for each package source.
curl --fail --location --retry 3 --silent --show-error \
  "https://codeload.github.com/ocaml/opam-repository/tar.gz/$repo_commit" \
  --output "$lab_root/opam-repository.tar.gz"
python3 - "$lab_root/opam-repository.tar.gz" "$repo_sha256" <<'PY'
from hashlib import sha256
from pathlib import Path
import sys

archive = Path(sys.argv[1])
actual = sha256(archive.read_bytes()).hexdigest()
if actual != sys.argv[2]:
    raise SystemExit(f"opam repository checksum mismatch: {actual}")
PY
tar -xzf "$lab_root/opam-repository.tar.gz" -C "$lab_root"
repo_dir="$lab_root/opam-repository-$repo_commit"
# Try the official content-addressed archive cache before upstream source URLs.
# Opam verifies the package checksums from the pinned repository in either case.
printf '\narchive-mirrors: [ "https://opam.ocaml.org/cache" ]\n' >> "$repo_dir/repo"
opam init --bare --no-setup --disable-sandboxing --yes default "$repo_dir"
opam switch create herd-lab --empty --yes
opam switch import --switch=herd-lab --yes "$lab_dir/herd-switch.export"
opam list --switch=herd-lab --installed --short --columns=name,version > "$lab_root/installed.txt"
python3 - "$lab_dir/herd-switch.export" "$lab_root/installed.txt" <<'PY'
from pathlib import Path
import re
import sys

lock = Path(sys.argv[1]).read_text(encoding="utf-8")
match = re.search(r"(?ms)^installed:\s*\[(.*?)^\]", lock)
if match is None:
    raise SystemExit("opam switch export has no installed package list")
expected = set(re.findall(r'"([^"]+)"', match.group(1)))
installed = set()
for line in Path(sys.argv[2]).read_text(encoding="utf-8").splitlines():
    name, version = line.split()
    installed.add(f"{name}.{version}")
if installed != expected:
    raise SystemExit(
        f"opam package mismatch: missing={sorted(expected - installed)} "
        f"unexpected={sorted(installed - expected)}"
    )
PY
eval "$(opam env --switch=herd-lab --set-switch)"
ln -s "$(command -v herd7)" "$LAB_BIN_DIR/herd7"
installed=true
