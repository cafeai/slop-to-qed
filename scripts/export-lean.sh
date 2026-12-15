#!/bin/sh
# Write a dependency-closed proof export for a separate Lean kernel.
# Run via "lake env" after verify-lean.sh. The output can be large.
set -eu
export LEAN_NUM_THREADS=1
export LEAN_PATH="$PWD/.lake/build/lib/lean:${LEAN_PATH:-}"
set --
while IFS= read -r target; do
    set -- "$@" "$target"
done < scripts/theorems.txt
test "$#" -eq 16
leanexport slop -- "$@"
