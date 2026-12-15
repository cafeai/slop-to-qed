# Claims and dependencies

The references are to the [manuscript](../manuscript/2026-12-15-fibonacci-nonresidues.pdf). The authorship line is cafeai. These are mathematical arguments presented for review.

## Theorem 1.1 · No conjectural hypotheses

Let $\alpha=(1+\sqrt5)/2$. For every fixed $c>0$ and $0<\kappa<2\log 2/\sqrt{\log\alpha}$, the count of odd primes $p\le X$ with no Fibonacci nonresidue at most $p^c$ is

$$
O_{c,\kappa}\!\left(X \exp(-\kappa\sqrt{\log X/\log\log X})\right).
$$

The same bound holds for the number of integers $4<n\le X$ with no Fibonacci nonsquare strictly below $n/2$. Section 2 uses the square classification for Fibonacci numbers, strong divisibility, the prime number theorem and quadratic reciprocity. The transfer to composite moduli uses an absolutely convergent weighted Euler product.

## Theorem 1.2 · Prime counts

Assume Dirichlet GRH throughout this theorem. Let $r(n)$ be the dimension of the span of the first $n$ Fibonacci numbers modulo rational squares. Let $N(y)$ be the last index with $F_j\le y$.

- For $0<c<1$, the prime count above differs from $\int_2^X 2^{-r(N(t^c))}\,dt/\log t$ by $O_c(\sqrt X\log^2 X)$.
- For all sufficiently large $n$, every compatible sign pattern is realized at a prime in $(T,2T]$ with $T=C_*4^{r(n)}n^4$ for an absolute constant $C_*$. This gives infinitely many primes with a finite least Fibonacci nonresidue bounded below by a constant times $p^{c_0/2}(\log p)^{-2c_0}$, for $c_0=\log\alpha/\log 2$.
- With rational abc in addition, the integral gives an asymptotic equivalent for $0<c<c_0/2$. The prime count then has exponent $1-c/c_0+o(1)$. At the boundary there is only an upper bound $X^{1/2+o(1)}$. Above the boundary the prime count is $O_c(\sqrt X\log X)$ and the integer exception count is $O(\sqrt X\exp(C(\log X)^{2/3}))$.

Lemma 3.1 establishes both a sharp-interval and a smoothed estimate with growing character modulus. Section 4 applies these bounds through the signed character average of Section 2.

## Corollary 4.1 · Prime indices

With Dirichlet GRH, the first $m$ Fibonacci numbers of odd prime index and the first $m$ Mersenne numbers of prime index each give a count of primes in $(T,2T]$ avoiding negative signs equal to

$$
2^{-m}\int_T^{2T}\frac{dt}{\log t} + O(\sqrt T(\log T + m^2\log(2m))).
$$

The same section gives an unconditional exceptional-set estimate for a Mersenne nonresidue with prime exponent below $p/2$. Neither estimate proves the primitive-root variant.

## Theorem 1.3 · Random paths

Assume rational abc and Dirichlet GRH. Fix coprime integers $u,v$ with $v\ne0$ and with the quotient of the roots of $x^2-ux+v$ not a root of unity. For the Lucas sequence of the first kind with these parameters, sample $p$ uniformly among primes in $(X,2X]$. For each deterministic $N=N(X)\to\infty$ satisfying $\log N=o(\log X)$, the normalized polygonal path of the first $N$ Legendre symbols converges in law in $C[0,1]$ to standard Brownian motion, with convergence of every fixed positive moment of the supremum norm.

Riasat's results supply density one and a uniform class of indices with simple primitive divisors. Lemma 5.1 partitions the remaining indices into families whose maximal bounds can be summed. Lemma 6.1 compares each family's moments with fair signs. Section 6 combines these estimates using the method of moments and a dyadic tightness argument.
