# Six orthogonal frequencies in dimension three

This is the exact sign calculation for the octahedron example in the [manuscript](../manuscript/2026-12-15-orthogonal-shells.pdf). It uses only the pinned Python 3.12.11 and the standard library. From this directory run

```sh
nice -n 15 uv run --frozen python -I shell_check.py
```

The program proves six strict inequalities. All decisions use fractions and integer square roots. The printed decimals are approximations for the reader.

## Certificate

Let $G(t)=\sin t-t\cos t$, $F(a,x)=G(x)-G(ax)$, $L=9/20$ and $U=1/2$. The following entries give certified bounds. Empty cells require no test.

| Ratio | $x=7.9$ | $x=8$ | $x=8.1$ | $x=8\sqrt2$ |
|---|---:|---:|---:|---:|
| $L$ | | $<-0.1$ | $>0.1$ | $<-0.1$ |
| $U$ | $<-0.1$ | $>0.1$ | | $>0.1$ |

On $[L,U]\times[7.9,8.1]$ we have $\sin x>0$ and $\sin(ax)<0$. Since $G'(t)=t\sin t$, the first difference increases strictly in both arguments. Its unique continuous root $x(a)$ satisfies $x(L)>8>x(U)$. The test $\sin(\sqrt2 x)<-1/4$ on this rectangle makes $F(a,\sqrt2 x)$ strictly decreasing in $x$. The last column therefore gives opposite signs at the two ends of the root curve. The intermediate value theorem produces some $L<a<U$ with both differences zero.

The six vectors $e_i+e_j$ for $1\le i<j\le4$ lie in the affine three-space where the coordinate sum equals two. Their squared distances are 2 and 4. Multiplication by $x(a)/\sqrt2$ produces precisely the two zero distances required in the paper.

## Error bounds

The Taylor polynomials through degree 80 have error at most $\varepsilon=12^{81}/81!$ for all arguments used here. Each evaluation of $G$ costs at most $13\varepsilon$, so that the difference costs at most $26\varepsilon$. Varying $x$ by at most $\delta$ contributes at most $24\delta$ by the derivative bound. The script encloses $\sqrt2$ between consecutive multiples of $10^{-20}$ and applies the 1-Lipschitz bound for sine at interval midpoints. In particular the signs are proved at the exact irrational arguments.

This computation needs no transcendence hypothesis. It proves existence in a strict interval. Substituting a rounded ratio need not preserve orthogonality.
