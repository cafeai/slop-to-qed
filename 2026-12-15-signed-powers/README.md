# Effective finiteness for equal values of signed binomials

[Paper](manuscript/2026-12-15-signed-powers.pdf) · [LaTeX](manuscript/2026-12-15-signed-powers.tex) · [Computations](code/README.md) · [Scope and reproduction](PROJECT.md)

Let $x,y\ge2$, $m>r\ge1$ and $n>q\ge1$ be integers. Choose the two signs $s,t\in\{-1,1\}$ independently. We study

$$x^m+s x^r=y^n+t y^q.$$

**Under effective rational abc**, there is a terminating algorithm for all solutions outside two families.

1. The lower powers coincide, $x^r=y^q$.
2. Both upper exponents double the corresponding lower ones, $m=2r$ and $n=2q$, with $s=-t$ and $y^q=x^r+s$.

The proof uses one numerical abc slope, $41/42$, to control large exponents. For each remaining exponent pattern, the two polynomials have disjoint sets of nonzero critical values. A polynomial Belyi map then gives a strict saving in the radical bound on their common value. The paper constructs the required map explicitly.

## Finite computation

The searches below use no abc hypothesis. Each bound on powers applies separately to $x^m$ and $y^n$.

| Bases | Powers | Labelled expressions | Equal pairs | Outside the two families |
|---|---|---:|---:|---:|
| Below 53,000 | Below $10^{20}$ | 767,808 | 63,452 | 42 |
| At most 1,000,000 | Below $10^{100}$ | 295,064,590 | 1,586,081 | 42 |

The two searches found the same [42 pairs](code/collisions.csv). The [58 reduced labels](code/classes.csv) use Scott and Styer's convention for identifying perfect-power bases. Different reductions answer different counting questions. The [computational supplement](code/README.md) distinguishes equalities, triples, labels and the 14 further representatives on the [authors' website](https://homepage.villanova.edu/robert.styer/ReeseScott/indexReese.htm).

## Context

[Bugeaud and Luca, Theorem 6.1](https://nyjm.albany.edu/j/2006/12-12p.pdf) gives the abc implication for the two negative signs. The present argument treats all four sign combinations and gives effective bounds under the stated stronger input. The finite comparison does not establish global completeness of the known list.

This is an AI-assisted manuscript by cafeai. The theorem is a paper argument. The two exact integer algorithms check the finite search ranges.
