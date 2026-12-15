#!/bin/sh
# Reproduce the exact source check and independent stable-kernel replay.
# Both toolchains must be installed via elan and the Mathlib cache prepared.
set -eu
cd "$(dirname "$0")/.."
source_toolchain=$(cat mathlib-toolchain)
kernel_toolchain=$(cat lean-toolchain)
export LEAN_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

elan run "$source_toolchain" lake env sh scripts/verify-lean.sh > "$tmp/check.txt" 2>&1 ||
  { cat "$tmp/check.txt" >&2; exit 1; }
cat "$tmp/check.txt"
elan run "$source_toolchain" lake env sh scripts/export-lean.sh > "$tmp/proofs.ndjson"
test -s "$tmp/proofs.ndjson"
uv run --frozen python -I scripts/check-export.py "$tmp/check.txt" "$tmp/proofs.ndjson"
elan run "$kernel_toolchain" lean --version
elan run "$kernel_toolchain" leanchecker --from-export "$tmp/proofs.ndjson"
