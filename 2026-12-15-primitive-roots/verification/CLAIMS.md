# Claims and dependencies

Numbering refers to the [manuscript](../manuscript/2026-12-15-primitive-roots.pdf). A primitive element generates the full group of units. Triangle sides are positive integers strictly below the prime and satisfy the Pythagorean equation over the integers.

## Theorem 1.1 · No GRH assumption

| Part | Claim | Decisive argument |
|---|---|---|
| (1), Sun 4.3(ii) | For every prime $p>31$ some triangle has both area and perimeter nonzero squares modulo $p$. A hypotenuse of at most 41 suffices. | The four sign tests in §2, explicit witnesses at 37 and 41, and the exceptional tests at 31 and 199 |
| (2), Sun 4.10 | For the plus sign take $p>7$ except 13. For the minus sign take $p>5$ except 13 and 61. For each sign one $g$ makes $g$ and $g\pm g^{-1}$ primitive at every positive power of $p$. | The published [prime-field result](https://arxiv.org/pdf/1711.06392#page=3) and Theorem 3.1. Each sign has its own choice of $g$. |

Proposition 2.1 bounds the hypotenuse by $\max(1599,5n_p)$ for three nonresidue sides when $p>50$, with $n_p$ the least positive quadratic nonresidue. The argument uses a sign enumeration and checks 371 primes directly.

## Section 3 · Lifting

Theorem 3.1 concerns an odd prime, a nonzero residue $x$ and $r$ reciprocal maps $az+b/z$ whose images at $x$ are primitive and whose derivatives there are nonzero. At least $p-r$ of the digits lifting $x$ work for every map at every positive level. The bound is attained for any prescribed primitive $x$ and $0\le r\le p$. Corollary 3.2 specializes this to eligible shifts and the bound $p-\varphi(p-1)$.

Proposition 3.3 permits a general rational function $P/Q$ at a residue $x$ with $Q(x)\ne0$ and primitive image. For $B=P^{p-1}-Q^{p-1}$, $c=B(X)/p\bmod p$ and $d=B'(x)$, with $X$ the least nonnegative representative, the successful digits satisfy $c+dt\ne0$. A constant zero condition defeats the whole family. Otherwise one removes exactly the distinct obstructions $-c/d$ for $d\ne0$.

## Theorem 1.2 · Dirichlet GRH

The analytic hypothesis includes conductor one. Parts (1) and (2) seek primitive area for $p>7$ and primitive side product for $p>13$, $p\ne31$, respectively. Lemma 4.2 finds a starting triangle outside the proper power subgroup when it exists. Lemma 4.1 treats the remaining orders by a weighted character sum over scales. The [finite coverage argument](../code/triangles.md) uses different filters for squares and cubes.

Part (3) follows from Theorem 5.1. For a nonempty set of $k$ distinct primes put $Q=\prod p^2$, $y=8\log(2Q)$ and $D=\prod\varphi(p(p-1))/(p(p-1))$. For $x\ge y^{400k}$ at least $8Dx/(35\log(2x))$ primes in $(x,2x)$ generate every odd prime power on the list, and the groups modulo 2 and 4 when applicable. Lemma 5.2 supplies a uniform smoothed prime estimate. The block sieve controls the number of subgroup averages. Sun 4.1(ii) follows for fixed list length, allowing repetitions, as the maximum tends to infinity. The precise two-prime claim in 4.1(i) remains outside this argument.

See [formal scope](RELEASE.md) for the distinction between a complete named Lean result, local lemmas and paper proofs.
