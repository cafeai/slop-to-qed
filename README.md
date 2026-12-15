# Slop to QED

**cafeai · December 15, 2026 · Research drafts for review**

For which primes is there an integer right triangle with sides below the prime whose area and perimeter are both nonzero squares modulo that prime? How small can the triangle be? For every prime above 31 a hypotenuse of at most **41** suffices, and at 199 the bound is attained. The [proof in Lean](slop/SunTriangles.lean) includes both sharpness examples. The [paper](2026-12-15-primitive-roots/manuscript/2026-12-15-primitive-roots.pdf) gives the four triangles used for large primes.

The seven papers below study primitive roots, quadratic characters, exponential equations and orthogonal exponentials. Each folder contains the statement, manuscript, LaTeX source, computations, sources and a record of checks and limitations. The date in its name is the original work date.

## Papers

| Topic | Main result | Evidence and hypotheses |
|---|---|---|
| [Primitive roots and right triangles](2026-12-15-primitive-roots/) · [PDF](2026-12-15-primitive-roots/manuscript/2026-12-15-primitive-roots.pdf) | Sun 4.3(ii) with optimal bound 41 and both signs of 4.10 separately | Full Lean proof for 4.3(ii). The paper proof of 4.10 uses a published finite-field result. Three further results use Dirichlet GRH. |
| [Prescribed signs on Pythagorean triples](2026-12-15-pythagorean-signs/) · [PDF](2026-12-15-pythagorean-signs/manuscript/2026-12-15-pythagorean-signs.pdf) | All seven patterns containing a nonresidue for every prime above 71, with exact exceptions. Two counting bounds cover all eight patterns. | Character sums and exhaustive computation for the classification. The primitive-triangle bound has a separate analytic proof. |
| [Simultaneous reciprocal sums and differences](2026-12-15-simultaneous-inverses/) · [PDF](2026-12-15-simultaneous-inverses/manuscript/2026-12-15-simultaneous-inverses.pdf) | One generator for both signs outside 24 finite fields. A single integer works at every prime-power level outside 14 odd primes. | Character sieve, exact finite searches and a lifting argument. The characteristic-two case uses a published one-sign theorem. |
| [Quadratic values at primitive elements](2026-12-15-quadratic-signs/) · [PDF](2026-12-15-quadratic-signs/manuscript/2026-12-15-quadratic-signs.pdf) | Each sign accounts for at least a quarter of primitive arguments above field size 103, and strictly more above 211, for the stated polynomials in odd characteristic | Character estimate and two enumerations of the 73 remaining fields. Both thresholds are sharp. |
| [Fibonacci nonresidues and Lucas paths](2026-12-15-fibonacci-nonresidues/) · [PDF](2026-12-15-fibonacci-nonresidues/manuscript/2026-12-15-fibonacci-nonresidues.pdf) | An exceptional-set estimate for integers and a Brownian limit along Lucas sequences | The exceptional-set estimate is unconditional. The path limit uses rational abc and Dirichlet GRH. Universal Fibonacci and Mersenne assertions remain open in this work. |
| [Signed powers](2026-12-15-signed-powers/) · [PDF](2026-12-15-signed-powers/manuscript/2026-12-15-signed-powers.pdf) | Effective finiteness away from two explicit families. Two scans agree on 42 pairs outside the families in the stated box. | Effective rational abc for finiteness. The bounded classification uses exact arithmetic and does not establish global completeness. |
| [Orthogonal exponentials on spherical shells](2026-12-15-orthogonal-shells/) · [PDF](2026-12-15-orthogonal-shells/manuscript/2026-12-15-orthogonal-shells.pdf) | In odd dimension $d\ge3$, the maximum is $d+1$ at algebraic radius ratios under complex Schanuel. A dense set admits at least $d(d+1)/2$ frequencies. | The dense construction is unconditional. A rational certificate checks a six-frequency example. |

## What has been formalized

- [SunTriangles](slop/SunTriangles.lean) proves [Sun, Conjecture 4.3(ii)](https://arxiv.org/pdf/1405.0290v5#page=15) from the stated prime bound. It proves failure at 31 and optimality of the hypotenuse bound at 199.
- [Reciprocal](slop/Reciprocal.lean) proves simultaneous lifts from an admissible residue, sharpness and specializations. [RationalLifts](slop/RationalLifts.lean) proves an exact criterion and counts the successful digits, including singular cases.
- The [formal scope](2026-12-15-primitive-roots/verification/RELEASE.md) identifies the hypotheses of each theorem. In particular, lifting an admissible residue requires establishing its existence separately. No unproved number-theoretic conjecture was added to the Lean environment as an axiom.

## Reproduction and review

Start with [Reproducing the results](REPRODUCING.md). The short controls use **uv 0.13.15** and **CPython 3.12.11**. The Lean source check uses the exact Mathlib-compatible **4.37.0-rc2** toolchain. The separate **Lean 4.37.0** kernel checks an export of the 16 selected declarations and their dependencies. Consult the guide before running Lake.

Each topic has a `PROJECT.md` and a `verification/` directory. Start with `CLAIMS.md` for the quantifiers and proof map, `SOURCES.md` for earlier results, `FINDINGS.md` for the review and `RELEASE.md` for the scope of the evidence. The [SHA-256 inventory](SHA256SUMS) covers the sources, data and PDFs.

These papers were developed with AI assistance, including independent mathematical and computational reviews by AI systems. The arguments await human review. No claim of historical priority or third-party certification is intended. The organization follows [Elliot Glazer’s mathematics collection](https://github.com/elliotglazer/astra-6-3-math).
