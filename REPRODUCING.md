# Reproducing the results

Run the examples from the repository root unless a topic guide specifies a different directory. The commands use POSIX shell syntax. On macOS, `nice -n 15` lowers scheduling priority. For a longer job, insert `taskpolicy -b` immediately after it. Omit `taskpolicy -b` on Linux. Keep compiler and interpreter assertions enabled.

## Pinned environment

| Component | Version or revision | Role |
|---|---|---|
| [uv](https://github.com/astral-sh/uv/releases/tag/0.13.15) | 0.13.15 | Exact version required by [pyproject.toml](pyproject.toml) |
| [CPython](.python-version) | 3.12.11 | Exact interpreter in the [lockfile](uv.lock). Standard library only. |
| [Lean](lean-toolchain) | [4.37.0](https://github.com/leanprover/lean4/releases/tag/v4.37.0) | Stable kernel replay at commit `8ace68f13a4e75a6379035dc8cb6366221ca8c1d` |
| [Lean for source compilation](mathlib-toolchain) | 4.37.0-rc2 | [Mathlib's required compiler](https://github.com/leanprover-community/mathlib4/blob/81afe3a0946c01d15986110352287a067ed4f2e4/lean-toolchain) at Lean commit `97c12b4b3a30da846df0acb6ea9bedffa21428ea` |
| [Mathlib](lakefile.toml) | [81afe3a0946c01d15986110352287a067ed4f2e4](https://github.com/leanprover-community/mathlib4/tree/81afe3a0946c01d15986110352287a067ed4f2e4) | All transitive package commits are in [lake-manifest.json](lake-manifest.json). |

The tested native environment was macOS on Apple silicon, Git 2.54.0, elan 4.2.3, Apple Clang 21.0.0 (clang-2100.4.1.1) and GMP 6.3.0 with C++ bindings. The finite searches require 64-bit arithmetic and compiler support for 128-bit integers. The signed-power searches use C++17 and GMP. The other native programs use C++20. The compiler, system libraries and TeX distribution are recorded versions, outside the uv and Lake locks.

## Python and short controls

Put the exact [uv release](https://github.com/astral-sh/uv/releases/tag/0.13.15) for your platform on PATH. An older system copy can stay installed. From the root run

```sh
nice -n 15 uv --version
nice -n 15 uv python install 3.12.11
nice -n 15 uv sync --frozen
nice -n 15 sh scripts/verify-computations.sh
```

The [short suite](scripts/verify-computations.sh) checks the lock, interpreter, arithmetic bounds, representative cases and stored tables. It also recomputes the sign-pattern matrix counts and checks all the proper-extension certificates. Use the topic commands below to regenerate the larger tables. A successful short run alone does not certify the exhaustive steps.

## Complete calculations

| Topic | How to reproduce the computational component |
|---|---|
| [Primitive roots](2026-12-15-primitive-roots/code/README.md) | Run `nice -n 15 uv run --frozen python -I 2026-12-15-primitive-roots/code/verify.py --full`. Use `--section area` or `--section product` instead of `--full` to run just one search. |
| [Pythagorean signs](2026-12-15-pythagorean-signs/code/README.md) | Run the matrix checks, then the finite ranges in the guide and the [second implementation](2026-12-15-pythagorean-signs/code/independent/README.md). Compare the counts for every range. |
| [Simultaneous inverses](2026-12-15-simultaneous-inverses/code/README.md) | Run `nice -n 15 uv run --frozen python -I 2026-12-15-simultaneous-inverses/code/verify.py --full`. It rebuilds and compares all three data files. |
| [Quadratic signs](2026-12-15-quadratic-signs/code/README.md) | Rebuild the direct table, run the [shifted-square count](2026-12-15-quadratic-signs/code/independent/README.md) and rerun the comparison. |
| [Signed powers](2026-12-15-signed-powers/code/README.md) | Run `nice -n 15 uv run --frozen python -I 2026-12-15-signed-powers/code/verify_scan.py --full`. Set `GMP_PREFIX` if required. |
| [Fibonacci nonresidues](2026-12-15-fibonacci-nonresidues/PROJECT.md) and [orthogonal shells](2026-12-15-orthogonal-shells/code/README.md) | The short suite includes the arithmetic controls. The remaining arguments are on paper. |

## Lean proofs

On December 15, 2026, 4.37.0 was the latest stable Lean release. The pinned Mathlib artifacts have a 4.37.0-rc2 header. Stable Lean rejects these compiled objects. The source stage uses the matching compiler and exports the selected proofs. A fresh stable kernel checks that export without reading the release-candidate objects.

Install [elan](https://github.com/leanprover/elan) and use both pins. A clean setup needs network access for the toolchains, Git dependencies and Mathlib cache. Keep the supplied manifest unchanged. For the pinned version of [Mathlib's cache tool](https://github.com/leanprover-community/mathlib4/blob/81afe3a0946c01d15986110352287a067ed4f2e4/Cache/README.md), the following prepares the imports.

```sh
export LEAN_NUM_THREADS=1
kernel_toolchain=$(cat lean-toolchain)
source_toolchain=$(cat mathlib-toolchain)
nice -n 15 elan toolchain install "$kernel_toolchain"
nice -n 15 elan toolchain install "$source_toolchain"
nice -n 15 elan run "$source_toolchain" lake exe cache get \
  Mathlib.NumberTheory.LegendreSymbol.Basic Mathlib.Tactic.NormNum \
  Mathlib.RingTheory.ZMod.UnitsCyclic Mathlib.Algebra.Order.BigOperators.Group.Finset \
  Mathlib.Tactic.Ring Mathlib.Algebra.Polynomial.Taylor
nice -n 15 elan run "$source_toolchain" lake build
nice -n 15 sh scripts/check-proofs.sh
```

The recorded run used the pinned Git revisions and locally available matching Mathlib cache files. The network bootstrap above is provided for a new checkout. The build and [proof check](scripts/check-proofs.sh) were tested with the prepared imports. If cache downloads are unavailable, the same explicit source-toolchain build can compile missing dependencies from source. This may take much longer. Plain `lake build` selects the stable toolchain in this directory and cannot reuse the pinned release-candidate cache.

The source check sets trust level zero and treats warnings as errors. It replays each local module, compares the axiom reports with the [16 requested names](scripts/theorems.txt) and [checks the exported declarations](scripts/check-export.py) for actual proof terms. The only exported axioms are `propext`, `Classical.choice` and `Quot.sound`. The last command uses `leanchecker --from-export` under stable Lean. Expect **Lean default kernel accepts the solution** and exit status zero. The export is temporary and approximately 98 MB. See the [formal inventory](2026-12-15-primitive-roots/verification/RELEASE.md) for the mathematical scope.

## Papers and checksums

The manuscripts use the AMS article class. The recorded environment was TeX Live 2026, pdfTeX 3.141592653-2.6-1.40.29 and Poppler 26.10.0. Install the AMS and Latin Modern fonts, geometry, mathtools, microtype, booktabs, hyperref and the remaining packages in the preambles. The scripts use `pdfinfo` and `pdftotext`.

```sh
nice -n 15 shasum -a 256 -c SHA256SUMS
nice -n 15 uv run --frozen python -I scripts/check-release.py
CHECK_ONLY=1 nice -n 15 sh scripts/build-papers.sh
```

The [build script](scripts/build-papers.sh) runs pdfLaTeX twice per paper with shell escape disabled in clean temporary directories. It checks diagnostics, byline, author metadata and the first-page date against the topic and TeX. In comparison mode it requires byte-identical PDFs. Different TeX distributions or font revisions can change the bytes. To regenerate a single PDF intentionally, omit `CHECK_ONLY=1` and supply its dated folder name. The checksum inventory describes the original files.
