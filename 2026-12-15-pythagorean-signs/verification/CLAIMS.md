# Proof map

**15 December 2026 · cafeai**  
[Paper](../manuscript/2026-12-15-pythagorean-signs.pdf) · [Main source](../manuscript/2026-12-15-pythagorean-signs.tex) · [Finite section](../manuscript/finite.tex)

All three assertions concern positive **integer** triples satisfying $A^2+B^2=C^2$ and $C<p$. Signs are prescribed on the two ordered legs and then the hypotenuse. The classification and the first quantitative result use finite computations. The primitive-triangle estimate uses explicit inequalities without a computer-assisted step. None assumes a conjecture.

## Theorem 1.1 · Seven patterns with a negative sign

This combines Theorem 1.2 and Proposition 5.1 for the seven indicated patterns. The joint cutoff is sharp at 71. Interchanging the legs accounts for the two patterns omitted from the five-row table. Negation of all signs requires an admissible scale, which the finite proof checks before use.

| Legendre symbols | Odd primes with no witness |
|---|---|
| + + − | 3, 5, 7, 11, 17, 19, 29, 31 |
| + − + or − + + | 3, 5, 7, 11, 13 |
| + − − or − + − | 3, 5, 11, 13 |
| − − + | 3, 5, 7, 11, 23, 29, 31, 67, 71 |
| − − − | 3, 5, 7, 13, 17, 19, 23, 31, 41, 43, 47 |

**Proposition 5.1.** Below 100, an exhaustive search over ordered leg pairs certifies both existence and failure. Between 101 and $10^8$ every prime has witnesses. For $10^8<p<3\cdot10^{12}$ the 35-prime sign filter and Chinese remainder search isolate 352 primes for direct witness checks. The [primary code](../code/finite.cpp) and [second implementation](../code/independent/README.md) share the mathematical reduction and differ in enumeration and arithmetic.

## Theorem 1.2 · Many shapes

For $p\ge3\cdot10^{12}$ there are more than $p/10^6$ pairwise nonproportional ordered triangles for each of the eight patterns.

- **Lemma 2.1.** The determinant bound and Möbius inversion yield a subset of slopes of density greater than $465/10^6$. Every selected transformation lifts to a triangle inside the size restriction.
- **Lemma 3.1.** Distinct supports yield products that are nonsquares up to scalar. The even number of projective roots ensures that a nonempty symmetric difference cannot consist solely of the point at infinity.
- **Lemma 3.2.** The [factor-based calculation](../code/slope_certificate.py) and [polynomial expansion](../code/expanded_check.py) give the same 40,910 matrices. The number of ordered coincidences is 452,424.
- **Lemma 4.1.** The [Weil bound](SOURCES.md) on complete character sums controls all other pairs. The mean squared discrepancy is below $440/10^6$. Cauchy–Schwarz and injectivity of the output ratio for each matrix give the claimed lower bound.

## Theorem 6.1 · Primitive triples

For $p\ge10^{27}$ there are more than $p/10^{13}$ primitive ordered triangles for each of the eight patterns. The proof replaces the lift domain and matrix family. It uses parity to correct the prescribed signs after removing common factors. Counting rational directions and reduced Gaussian ratios bounds coincidences directly. No numerical matrix census or finite prime search enters this theorem. It does not classify the smaller primes for primitive triangles.
