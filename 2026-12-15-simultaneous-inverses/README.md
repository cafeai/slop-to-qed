# Simultaneous primitivity of reciprocal sums and differences

[Paper](manuscript/2026-12-15-simultaneous-inverses.pdf) · [TeX](manuscript/2026-12-15-simultaneous-inverses.tex) · [Finite verification](code/README.md) · [Scope and reproduction](PROJECT.md)

For which finite fields does a single element x make all three values

$$
x,\qquad x+x^{-1},\qquad x-x^{-1}
$$

generators of the multiplicative group? The signs share the same x.

The exceptions found in the manuscript are

| Type | Field sizes |
|---|---|
| Odd prime fields | 3, 5, 7, 13, 17, 19, 37, 41, 61, 73, 181, 241, 313, 433 |
| Proper extensions of odd characteristic | 9, 25, 49, 81, 121, 169, 289, 961 |
| Characteristic two | 2, 4 |

A second result concerns the rings of integers modulo prime powers. For an odd prime outside the first row, each successful residue has at least p−3 lifts modulo p² that work simultaneously at every positive power of p. Both assertions use the classical multiplicative Weil bound and a finite calculation. The characteristic-two assertion uses an earlier theorem of [Cohen, Oliveira e Silva, Sutherland and Trudgian](https://arxiv.org/abs/1711.06392).

This strengthens the two separate sign conditions studied in [Sun, Conjecture 4.10](https://arxiv.org/pdf/1405.0290v5#page=17) by imposing them together, with its own exceptional set. For instance, modulo 17 the plus sign works for $x\in\{5,7,10,12\}$ and the minus sign for $x\in\{3,6,11,14\}$. Both lists are nonempty and their intersection is empty. Modulo 11 one may take $x=2$ for both signs.

AI-assisted research draft by cafeai, December 15, 2026. The finite verification is part of the proof. No claim of historical priority or formal verification is made.

[Claim register](verification/CLAIMS.md) · [Checks and limitations](verification/FINDINGS.md) · [Sources](verification/SOURCES.md) · [Release record](verification/RELEASE.md)
