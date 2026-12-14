#!/bin/sh
set -eu
# Execute from any directory while mounting the repository read-only.
repo_root=$(CDPATH= cd -- "$(dirname "$0")/../../.." && pwd)
if [ -n "${LAB_CA_BUNDLE:-}" ]; then
  ca_bundle=$LAB_CA_BUNDLE
elif [ -s /etc/ssl/certs/ca-certificates.crt ]; then
  ca_bundle=/etc/ssl/certs/ca-certificates.crt
else
  ca_bundle=/etc/ssl/cert.pem
fi
case "$ca_bundle" in
  /*) ;;
  *) printf 'LAB_CA_BUNDLE must be an absolute path\n' >&2; exit 1 ;;
esac
if [ ! -f "$ca_bundle" ] || [ ! -s "$ca_bundle" ]; then
  printf 'CA bundle is missing or empty: %s\n' "$ca_bundle" >&2
  exit 1
fi
exec docker run --rm --platform linux/amd64 \
  --volume "$repo_root:/workspace:ro" --workdir /workspace \
  --volume "$ca_bundle:/tmp/herd-host-ca-bundle.crt:ro" \
  ubuntu@sha256:9a04f13b3f80ef056361e30868593b1cfd2279fe19e4081cb93a90bf56819d6a \
  sh examples/formal-concurrency/lab/ubuntu-run.sh
