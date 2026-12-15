# Fibonacci nonresidues and a Brownian limit for Lucas sequences

[Manuscript](manuscript/2026-12-15-fibonacci-nonresidues.pdf) · [TeX source](manuscript/2026-12-15-fibonacci-nonresidues.tex) · [Project and reproduction](PROJECT.md) · [Claim register](verification/CLAIMS.md)

**Research draft by cafeai.** How often does a prime see nothing but squares among the first Fibonacci numbers? [Zhi-Wei Sun](https://arxiv.org/abs/1405.0290v5) asked whether every integer $n>4$ has a Fibonacci nonsquare below $n/2$, and how large the least Fibonacci nonresidue modulo a prime can be.

### An unconditional estimate

For every fixed $0<\kappa<2\log 2/\sqrt{\log\alpha}$, where $\alpha=(1+\sqrt5)/2$, at most

$$
O_\kappa\!\left(X\exp\!\left[-\kappa\sqrt{\frac{\log X}{\log\log X}}\right]\right)
$$

integers $4<n\le X$ lack such a nonsquare. The proof selects Fibonacci numbers at prime indices. They have disjoint prime support and are nonsquares by Cohn's theorem. Quadratic reciprocity then gives a set of periodic tests. An Euler product transfers the estimate from primes to integers.

### The role of the hypotheses

- **Dirichlet GRH.** The probability model depends on the rank of the tested Fibonacci numbers modulo rational squares. We give an integral formula for the prime count and a bound for realizing every compatible sign pattern. A related argument gives a partial answer to [Sun's Mersenne question](https://mathoverflow.net/questions/301624/) with prime exponents.
- **Rational abc and Dirichlet GRH.** For fixed $0<c<c_0/2$ with $c_0=\log\alpha/\log 2$, the number of odd primes $p\le X$ with no Fibonacci nonresidue at most $p^c$ is $X^{1-c/c_0+o(1)}$. Above $c_0/2$ the upper bound is $O_c(\sqrt X\log X)$.
- **The same two inputs.** For each fixed nondegenerate Lucas sequence of the first kind with coprime parameters, the normalized partial sums of Legendre symbols converge to standard Brownian motion as paths. Here the prime is sampled uniformly from $(X,2X]$ and the path length $N$ tends to infinity with $\log N=o(\log X)$.

### Why dependence matters

The first twelve Fibonacci signs have only $256$ compatible patterns. The identities $F_3F_6=16$ and $F_{12}=144$ already prohibit unrestricted independence. [Riasat's theorem](https://arxiv.org/abs/2611.20650) supplies a density-one set of independent classes under rational abc. In the path problem, a discarded set of $o(N)$ terms could still outweigh fluctuations of size $\sqrt N$. The proof partitions it into families on which a maximal estimate can be summed.

These are paper arguments awaiting review. Neither of Sun's universal Fibonacci assertions nor the universal Mersenne assertion is established here. No new Lean formalization is claimed. [Finite checks](code/controls.py) test selected arithmetic steps.
