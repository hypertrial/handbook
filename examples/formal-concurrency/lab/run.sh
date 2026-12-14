#!/bin/sh
set -eu
cd "$(dirname "$0")"
command -v herd7 >/dev/null
herd7 -version | grep -F '7.58'
tmp_dir=$(mktemp -d)
trap 'rm -rf "$tmp_dir"' EXIT
herd7 -cat sc.cat SB.litmus > "$tmp_dir/sc"
herd7 -cat x86tso.cat SB.litmus > "$tmp_dir/tso"
cat "$tmp_dir/sc"
cat "$tmp_dir/tso"
grep -E '^Observation .* Never' "$tmp_dir/sc"
grep -E '^Observation .* Sometimes' "$tmp_dir/tso"
