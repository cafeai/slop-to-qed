# Mathematical checks and remaining limits

## Dependence and first occurrences

**Control.** The first Fibonacci signs cannot be freely assigned. We have $F_1=F_2=1$, $F_3F_6=16$, and $F_{12}=144$. A test that treats the first twelve signs as unrestricted predicts 4,096 patterns. The valuation matrix and direct Legendre-symbol calculation both give 256.

**Path issue.** Discarding $o(N)$ terms in a path normalized by $\sqrt N$ has no useful deterministic error bound unless one controls their signs. For example, inserting $\lfloor N^{3/4}\rfloor$ positive constants into an independent sign sequence would preserve independence on a density-one subfamily and introduce an unbounded normalized drift. Lemma 5.1 gives the additional arithmetic argument. The removal rule starts only if the totient ratio exceeds two, so the removed part is nonempty. If the index is even the two-part is removed first. Consequently the remaining index is odd, and its simple primitive divisor exceeds every prime in the removed part. No assertion of independence across the different groups is used.

## Prime-counting and path checks

- The sign-character mean is over units. Lemma 3.1 separately controls how prime averages differ from that mean. Each coefficient in the average for a compatible pattern has absolute value $2^{-r}$, so the error for a single pattern incurs no factor $2^r$.
- For the sharp prime interval the proof smooths on a relative width $T^{-1/2}$. The uniform estimate for a fixed smooth function is used only for broad majorants or minorants. The resulting powers of the logarithm differ.
- A prime can divide a tested term, especially when the index is large. The zero symbols are counted separately for the prime-index application and in the last step of the normal limit.
- The maximal estimates are for fixed even moments. The path length assumption $N=X^{o(1)}$ absorbs the errors for each fixed moment order. Convergence in the uniform topology uses fourth moments and dyadic tightness, in addition to the finite-dimensional laws.
- Riasat's Lemma 3.3 explicitly includes complex conjugate characteristic roots. Only the asymptotic formula in (3.5) is used. The sharper real-root estimate is unnecessary.

## Finite controls

The [independent arithmetic script](../code/controls.py) checks all compatible sign vectors for each of three lists using Euler's criterion over primes up to 50,000. It computes the binary span of the valuation columns separately.

| List | Rank | Patterns recovered |
|---|---:|---:|
| Fibonacci indices 1 through 12 | 8 | 256 |
| Fibonacci indices 3, 5, 7, 11, 13, 17, 19 | 7 | 128 |
| Mersenne exponents 2, 3, 5, 7, 11, 13, 17 | 7 | 128 |

The same program tests the divisibility transfer in Lemma 5.1 on indices up to 10,000. It finds a simple primitive divisor explicitly at each eligible reduced index up to 24. It includes indices satisfying the removal conditions even when the full index already has a simple primitive divisor.

| Parameters $(u,v)$ | Nonempty groups | Verified divisibility witnesses |
|---|---:|---:|
| $(1,-1)$ | 10 | 81 |
| $(3,2)$ | 11 | 102 |
| $(1,2)$ | 10 | 62 |
| $(-1,-1)$ | 10 | 81 |

This is a finite arithmetic test. It neither computes the threshold in Riasat's theorem nor establishes the asymptotic estimates by sampling.

## Unresolved claims

For primes the modeled main term reaches the square-root exponent at $c=c_0/2$. The error in the present argument does not settle Sun's bound for all primes at $c>c_0$. The integer estimate permits exceptional moduli. Mersenne quadratic nonresidues do not ensure primitive roots. No result here proves the corresponding universal assertions.
