#!/bin/sh
# Run inside the pinned Ubuntu container. System package changes stay inside it.
set -eu
snapshot=https://snapshot.ubuntu.com/ubuntu/20261128T190000Z
cat > /etc/apt/sources.list <<EOF
deb [check-valid-until=no] $snapshot noble main universe
deb [check-valid-until=no] $snapshot noble-updates main universe
deb [check-valid-until=no] $snapshot noble-security main universe
EOF
rm -f /etc/apt/sources.list.d/ubuntu.sources
export DEBIAN_FRONTEND=noninteractive
apt-get -o Acquire::https::CaInfo=/tmp/herd-host-ca-bundle.crt \
  -o APT::Update::Error-Mode=any update
apt-get -o Acquire::https::CaInfo=/tmp/herd-host-ca-bundle.crt \
  install -y --no-install-recommends \
  ca-certificates curl python3 opam rsync m4 pkg-config libgmp-dev build-essential
export LAB_BIN_DIR=/tmp/herd-lab-bin
mkdir -p "$LAB_BIN_DIR"
export PATH="$LAB_BIN_DIR:$PATH"
sh examples/formal-concurrency/lab/test-install.sh
sh examples/formal-concurrency/lab/install.sh
sh examples/formal-concurrency/lab/run.sh
