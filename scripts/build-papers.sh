#!/bin/sh
# Use a clean output directory. A stale same-named source in that directory
# can take precedence in the TeX search path, even on a successful build.
set -eu
cd "$(dirname "$0")/.."
root=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$#" -eq 0 ]; then
    set -- ????-??-??-*
fi
for topic in "$@"; do
    case "$topic" in
        ????-??-??-*) ;;
        *) echo "Expected a dated topic folder: $topic" >&2; exit 1 ;;
    esac
    name=$topic
    # Require agreement between the topic, the literal source and the PDF.
    stamp=$(uv run --frozen python -I -c '
from datetime import date
import sys
d = date.fromisoformat(sys.argv[1][:10])
print(f"{d:%B} {d.day}, {d.year}")' "$topic")
    build="$work/$name"
    mkdir -p "$build"
    cd "$root/$topic/manuscript"
    grep -Fxq "\\date{$stamp}" "$name.tex" ||
        { echo "Missing or mismatched writing date in $name.tex" >&2; exit 1; }
    for pass in 1 2; do
        pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode \
            -output-directory="$build" "$name.tex" > "$build/pass-$pass.txt" ||
            { tail -50 "$build/pass-$pass.txt"; exit 1; }
    done
    if grep -Ei 'Overfull |Missing character|LaTeX Warning|Package .* Warning|pdfTeX warning|Undefined control sequence' "$build/$name.log"; then
        echo "Check the diagnostics for $topic" >&2
        exit 1
    fi
    pdftotext -f 1 -l 1 -layout "$build/$name.pdf" "$build/text.txt"
    grep -i -q 'cafeai' "$build/text.txt"
    grep -Fq "$stamp" "$build/text.txt"
    pdfinfo "$build/$name.pdf" | grep -iq '^Author: *cafeai'
    if [ "${CHECK_ONLY:-0}" = 1 ]; then
        cmp "$build/$name.pdf" "$name.pdf"
    else
        cp "$build/$name.pdf" "$name.pdf"
    fi
    printf '%s  ' "$topic"
    pdfinfo "$build/$name.pdf" | grep '^Pages:'
done
