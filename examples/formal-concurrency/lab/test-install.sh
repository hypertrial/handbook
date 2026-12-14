#!/bin/sh
# Exercise installer failure paths with disposable commands and files.
set -eu
lab_dir=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
test_root=$(mktemp -d "${TMPDIR:-/tmp}/herd-installer-test.XXXXXX")
trap 'rm -rf "$test_root"' EXIT HUP INT TERM
mkdir -p "$test_root/mock" "$test_root/bin"
HERD_REAL_PYTHON=$(command -v python3)
export HERD_REAL_PYTHON

cat > "$test_root/mock/curl" <<'SH'
#!/bin/sh
while [ "$1" != --output ]; do shift; done
printf 'corrupt snapshot' > "$2"
SH
cat > "$test_root/mock/tar" <<'SH'
#!/bin/sh
while [ "$1" != -C ]; do shift; done
repo="$2/opam-repository-6ad1cd428ee10f2308a4ee6cfc30f9de4dffd8a6"
mkdir -p "$repo"
printf 'opam-version: "2.0"\n' > "$repo/repo"
exit 0
SH
cat > "$test_root/mock/opam" <<'SH'
#!/bin/sh
if [ "$1" = init ]; then
  for repo do :; done
  if ! grep -Fqx 'archive-mirrors: [ "https://opam.ocaml.org/cache" ]' "$repo/repo"; then
    printf 'Opam archive mirror is missing\n' >&2
    exit 1
  fi
fi
if [ "$1" = list ]; then
  printf 'herdtools7 7.58\nunexpected 1\n'
fi
SH
cat > "$test_root/mock/python3" <<'SH'
#!/bin/sh
# The second control bypasses only the archive check to reach package validation.
case "${HERD_TEST_CHECKSUM_BYPASS:-0}:$3" in
  1:8b740a6589ab4b3fcd3d9e0de61622413cbcc04ea9e69aed6f6bba1df5e007f6)
    cat >/dev/null
    exit 0
    ;;
esac
exec "$HERD_REAL_PYTHON" "$@"
SH
chmod +x "$test_root/mock/"*
PATH="$test_root/mock:$PATH"
LAB_BIN_DIR="$test_root/bin"
RUNNER_TEMP="$test_root"
export PATH LAB_BIN_DIR RUNNER_TEMP

if sh "$lab_dir/install.sh" > "$test_root/stdout" 2> "$test_root/stderr"; then
  printf 'Corrupt repository archive was accepted\n' >&2
  exit 1
fi
grep -q 'opam repository checksum mismatch' "$test_root/stderr"
test -z "$(ls -A "$LAB_BIN_DIR")"
test -z "$(find "$test_root" -maxdepth 1 -type d -name 'herd-opam.*' -print)"

export HERD_TEST_CHECKSUM_BYPASS=1
if sh "$lab_dir/install.sh" > "$test_root/stdout" 2> "$test_root/stderr"; then
  printf 'Unexpected package graph was accepted\n' >&2
  exit 1
fi
if ! grep -q 'opam package mismatch: missing=' "$test_root/stderr"; then
  cat "$test_root/stderr" >&2
  exit 1
fi
grep -q "unexpected=\['unexpected.1'\]" "$test_root/stderr"
test -z "$(ls -A "$LAB_BIN_DIR")"
test -z "$(find "$test_root" -maxdepth 1 -type d -name 'herd-opam.*' -print)"
printf 'Installer rejected the corrupt archive and unexpected package graph\n'
