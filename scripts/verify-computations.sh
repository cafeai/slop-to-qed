#!/bin/sh
# Rerun the short controls. The much larger exhaustive searches have
# individual instructions under the relevant topic directories.
set -eu
cd "$(dirname "$0")/.."
uv lock --check
uv sync --frozen
uv --version
uv run --frozen python -I -V
uv run --frozen python -I 2026-12-15-primitive-roots/code/verify.py
uv run --frozen python -I 2026-12-15-signed-powers/code/verify_scan.py
uv run --frozen python -I 2026-12-15-orthogonal-shells/code/shell_check.py
uv run --frozen python -I 2026-12-15-fibonacci-nonresidues/code/controls.py
uv run --frozen python -I 2026-12-15-pythagorean-signs/code/slope_certificate.py
uv run --frozen python -B 2026-12-15-pythagorean-signs/code/expanded_check.py --compare
uv run --frozen python -I 2026-12-15-pythagorean-signs/code/orbit_check.py
uv run --frozen python -I 2026-12-15-quadratic-signs/code/verify.py
uv run --frozen python -I 2026-12-15-simultaneous-inverses/code/verify.py
