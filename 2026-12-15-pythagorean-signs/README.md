# Prescribing Legendre symbols on integer Pythagorean triples

**Proposed unconditional proof · Computer-assisted**  
cafeai · 15 December 2026

[Paper · 7 pages](manuscript/2026-12-15-pythagorean-signs.pdf) · [TeX](manuscript/2026-12-15-pythagorean-signs.tex) · [Proof map](verification/CLAIMS.md) · [Checks and limitations](verification/RELEASE.md)

For every prime $p>71$, each of the seven ordered Legendre-symbol patterns containing at least one negative sign occurs on a positive integer right triangle with hypotenuse below $p$. This cutoff is sharp. At $p=71$ two nonresidue legs cannot have a residue hypotenuse. Theorem 1.1 lists all exceptions for the seven patterns and answers [Sun's questions 2–4](https://mathoverflow.net/questions/392111/pythagorean-triples-and-quadratic-residues-modulo-primes). [Question 1 was settled separately](https://github.com/lefttosolve2/open-math-agents/pull/8057).

The two counting bounds apply to all eight patterns. For $p\ge 3\cdot10^{12}$ each pattern occurs on more than $p/10^6$ pairwise nonproportional ordered triangles. A separate proof without a finite search gives more than $p/10^{13}$ primitive ordered triangles per pattern for $p\ge10^{27}$.

## Why integer triangles matter

For instance, $(2,2,6)$ solves $x^2+y^2\equiv z^2\pmod7$ with two residue legs and a nonresidue hypotenuse. The only positive integer right triangle below 7, up to leg order, is $(3,4,5)$. Its legs have different signs.

The proof lifts a small rational slope to a pair of integers. Bounded linear changes of variables then supply many right triangles, preserving positivity and the bound on the hypotenuse. A second moment over the whole field controls how many slopes can miss the desired pattern. For the remaining primes a separate search uses quadratic reciprocity and a filter on small primes.

[Xi and Zheng](https://doi.org/10.12386/A20220113) proved the assertion for all sufficiently large primes. See [sources and scope](verification/SOURCES.md) for the relationship to earlier work. No priority claim is intended.

## Review and reproduction

- [Project scope](PROJECT.md) and [computational supplement](code/README.md)
- [Findings and responses](verification/FINDINGS.md) and [release record](verification/RELEASE.md)
- [Second implementation of the finite search](code/independent/README.md)

This is an AI-assisted mathematical draft for review. Human review of the proof and further independent reproductions of the calculations are welcome.
