#!/bin/sh
# Run from the repository root inside "lake env". Check one module at a
# time and keep all generated objects under the ignored build directory.
set -eu
export LEAN_NUM_THREADS=1
output=.lake/build/lib/lean
mkdir -p "$output/slop"
export LEAN_PATH="$PWD/$output:${LEAN_PATH:-}"
lean --version
for name in SunTriangles Reciprocal RationalLifts; do
    lean -j1 -M3500 -t0 -DwarningAsError=true -o "$output/slop/$name.olean" "slop/$name.lean"
    leanchecker -v "slop.$name"
done
lean -j1 -M3500 -t0 -DwarningAsError=true -o "$output/slop.olean" slop.lean
echo 'All modules checked and replayed against the imports.'
