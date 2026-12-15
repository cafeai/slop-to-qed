# Primitive roots and Pythagorean triples

[Paper](manuscript/2026-12-15-primitive-roots.pdf) · [LaTeX](manuscript/2026-12-15-primitive-roots.tex) · [Computational supplement](code/README.md) · [Scope and reproduction](PROJECT.md)

The paper addresses six assertions in [Zhi-Wei Sun's *New observations on primitive roots modulo primes*, §4](https://arxiv.org/pdf/1405.0290v5#page=14). A triangle below a prime $p$ has **positive integer** sides less than $p$ and satisfies $a^2+b^2=c^2$ over the integers.

| Question | Conclusion | Main input |
|---|---|---|
| 4.3(ii) | For every $p>31$ a triangle below $p$ has area and perimeter both nonzero squares modulo $p$. The optimal uniform hypotenuse bound is 41. | Four triangles and two small primes |
| 4.10(i), (ii) | For each prescribed sign, one integer $g$ makes both $g$ and $g\pm1/g$ primitive at every positive power of $p$ in Sun's range. | [Finite-field case, Corollary 2](https://arxiv.org/pdf/1711.06392#page=3) and simultaneous lifting |
| 4.3(i) | For every $p>7$ a triangle below $p$ has primitive area. | Dirichlet GRH and finite checks |
| 4.2(ii) | For every $p>13$ other than 31 a triangle below $p$ has primitive side product. | Dirichlet GRH and finite checks |
| 4.1(ii) | At a fixed number of primes, a common prime generator lies below their geometric mean when the largest prime is sufficiently large. | Dirichlet GRH and a uniform sieve |

## Two sharp bounds

The [triangle proof](../slop/SunTriangles.lean) includes both endpoints. The prime 31 admits no triangle with both area and perimeter square. At 199 every such triangle has hypotenuse at least 41. For primes above 41 the four candidates in §2 of the paper are enough.

For an odd prime and a family of $r$ maps $z\mapsto az+b/z$, one admissible starting residue has at least $p-r$ lifts modulo $p^2$ that work at every level. Every set of forbidden digits can occur, proving the bound sharp. The [reciprocal proof](../slop/Reciprocal.lean) and [rational-function extension](../slop/RationalLifts.lean) state the eligibility hypotheses explicitly.

## Related questions

Section 2 also bounds the hypotenuse by $\max(1599,5n_p)$ when all three sides must be nonresidues and $p>50$. Here $n_p$ is the least positive quadratic nonresidue. The [companion paper](../2026-12-15-pythagorean-signs/README.md) studies prescribed signs more generally. For common generators the present paper leaves the exact two-prime bound and exceptions of 4.1(i) open.

The proofs are AI-assisted drafts by cafeai. The Lean files prove the full triangle bound and the local lifting theorems. For Sun 4.10 the paper obtains a starting residue from the published prime-field theorem. Given such a residue, the Lean theorem `signed_lifts` supplies at least $p-2$ lifts, each valid at every level. The analytic estimates and large finite searches are verified separately. [Wu and Ni](https://arxiv.org/abs/2608.04391) give the sufficiently-large-prime area result without GRH. Here Section 4 uses the explicit GRH hypothesis to cover the full range.
