# Scope and reproduction

## Proof inventory

The numbering follows the [manuscript](manuscript/2026-12-15-primitive-roots.pdf). The problem numbers are those of [Sun, version 5](https://arxiv.org/abs/1405.0290v5).

| Result | Verification scope |
|---|---|
| Theorem 1.1(1) | [SunTriangles.lean](../slop/SunTriangles.lean) proves the upper bound, sharpness at 199 and failure at 31. |
| Theorem 1.1(2) | The paper obtains existence modulo the prime from [Cohen, Oliveira e Silva, Sutherland and Trudgian, Corollary 2](https://arxiv.org/pdf/1711.06392#page=3). Given the starting residue, `Slop.Reciprocal.signed_lifts` proves the all-level lifting and count. |
| Proposition 2.1 | The bound for three nonresidues uses [Eliahou and coauthors, Proposition 4.1](https://arxiv.org/pdf/1605.00859#page=5), a separate finite sign enumeration and a small-prime search. |
| Theorem 3.1 and Corollary 3.2 | [Reciprocal.lean](../slop/Reciprocal.lean) treats simultaneous lifts, sharpness, exceptional digits and eligible shifts. |
| Proposition 3.3 | [RationalLifts.lean](../slop/RationalLifts.lean) gives the exact digit test for a finite family of rational functions, including singular cases. |
| Theorem 1.2(1), (2) | Lemmas 4.1 and 4.2 use explicit GRH estimates and the [quadratic and cubic enumeration](code/triangles.md). The [area](code/area.csv) and [side-product](code/product.csv) programs require witnesses at 6,811,051 and 5,810,527 primes respectively. |
| Theorem 1.2(3) and Theorem 5.1 | Under Dirichlet GRH, a smoothed prime estimate and blockwise inclusion-exclusion give a prime count uniform in the number of local conditions. No finite-exception classification for two primes is claimed. |

The analytic hypothesis covers primitive Dirichlet characters, including conductor one. Its exact formulation is given in §1. The proof does not import a GRH development into Lean. The formal results in the three linked files use Lean and Mathlib only. They introduce no additional axioms. Sun 4.10 as a statement of existence for each prime is proved in the paper, outside the scope of the Lean declarations.

## Reproduction

From this topic directory run the following commands with the pinned uv environment. The full verification requires a C++20 compiler with 128-bit integer support. The [computational guide](code/README.md) explains the individual runs and their controls.

~~~sh
nice -n 15 uv run --frozen python -I code/verify.py
nice -n 15 uv run --frozen python -I code/verify.py --full
~~~

For sustained runs on macOS, place `taskpolicy -b` after `nice -n 15`. Use the repository [Lean instructions](../REPRODUCING.md#lean-proofs) for the two toolchain pins, source checks and stable kernel replay.

The [LaTeX source](manuscript/2026-12-15-primitive-roots.tex) is self-contained. Use pdfLaTeX twice in a temporary build directory with shell escape disabled. The paper contains its own bibliography and requires no external images.
