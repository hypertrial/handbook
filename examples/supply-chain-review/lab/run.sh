#!/bin/sh
set -eu
lab_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
command -v cyclonedx >/dev/null
case "$(cyclonedx --version)" in
  0.29.1+e7b6ea2ec2a95e705e8fa7a88ad5ac9dbfa7912d) ;;
  *) echo 'Expected CycloneDX CLI 0.29.1' >&2; exit 1 ;;
esac
cyclonedx validate --input-file "$lab_dir/valid.json" --input-version v1_6 --fail-on-errors
tmp_dir=$(mktemp -d)
trap 'rm -rf "$tmp_dir"' EXIT HUP INT TERM
status=0
cyclonedx validate --input-file "$lab_dir/invalid.json" --input-version v1_6 --fail-on-errors >"$tmp_dir/invalid.log" 2>&1 || status=$?
cat "$tmp_dir/invalid.log"
if [ "$status" -ne 1 ] || ! grep -F 'Required properties ["name"] are not present' "$tmp_dir/invalid.log" >/dev/null; then
  echo 'invalid fixture did not produce the expected schema rejection' >&2
  exit 1
fi
