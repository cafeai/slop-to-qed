# Finite coverage of the triangle problems

The targets are Conjectures [4.2(ii) and 4.3(i) of Sun](https://arxiv.org/pdf/1405.0290v5#page=15). Fix a prime $p$. For the product, require $p>13$ and $p\ne31$. For the area, require $p>7$. In both cases a witness is an ordinary integer triangle

$$
k(m^2-n^2,\,2mn,\,m^2+n^2),\quad 1\le n<m,\quad k\ge1,\quad k(m^2+n^2)<p.
$$

The [side-product verifier](review/side_product.cpp) tests $v=2k^3mn(m^2-n^2)(m^2+n^2)$, and the [area verifier](review/triangles.cpp) tests $v=k^2mn(m^2-n^2)$. For every prime divisor $q$ of $p-1$ the test is $v^{(p-1)/q}\not\equiv1\pmod p$, with $p\nmid v$. This is equivalent to order $p-1$ by cyclicity.

## What the analytic bound leaves to compute

Put $e=3$ for the product, $e=2$ for the area. The manuscript uses [McGown, Treviño and Trudgian, Lemma 1](https://arxiv.org/pdf/1508.05182#page=2) under Dirichlet GRH. The initial triangle has hypotenuse $h$ and an area or product outside the $e$-th powers whenever $e\mid p-1$. Let $q_1<\cdots<q_r$ be the prime divisors of $p-1$ other than $e$. When the first $l<r$ are handled exactly, define

$$
\delta=1-\sum_{j>l}\frac{1}{q_j},\qquad
W=2^l\left(2+\frac{r-l-1}{\delta}\right)-1,\qquad \delta>0 .
$$

For $l=r$ use $W=2^r-1$. A sufficient condition for a successful scale is

$$
p\ge10^4 h,\qquad \sqrt p>\frac85 W\sqrt h\log p.
$$

At $p\ge10^8$ and $e\mid p-1$, if the least positive $e$-th power nonresidue is at most $t$ in the following table, the construction in the manuscript gives $h\le t^2$. For the cube case, [product_bound.py](review/product_bound.py) checks the small-product identities. All intervals have an included left endpoint and an excluded right endpoint.

| Lower | Upper | $t$ | Max. $r$ | Upper bound for $W$ |
|---:|---:|---:|---:|---:|
| $10^8$ | $2\cdot10^8$ | 11 | 7 | 30 |
| $2\cdot10^8$ | $5\cdot10^8$ | 11 | 8 | 39 |
| $5\cdot10^8$ | $10^9$ | 17 | 8 | 39 |
| $10^9$ | $2\cdot10^9$ | 23 | 8 | 39 |
| $2\cdot10^9$ | $5\cdot10^9$ | 31 | 8 | 39 |
| $5\cdot10^9$ | $10^{10}$ | 37 | 9 | 50 |
| $10^{10}$ | $2\cdot10^{10}$ | 53 | 9 | 50 |
| $2\cdot10^{10}$ | $5\cdot10^{10}$ | 73 | 9 | 50 |
| $5\cdot10^{10}$ | $10^{11}$ | 113 | 9 | 50 |
| $10^{11}$ | $2\cdot10^{11}$ | 149 | 9 | 50 |
| $2\cdot10^{11}$ | $7\cdot10^{12}$ | 149 | 10 | 63 |
| $7\cdot10^{12}$ | $10^{14}$ | 149 | 11 | 78 |

Take $l=1$ for $r>1$ and the full product otherwise. The number of odd prime factors is bounded by comparing the product of 2 and the first $r$ odd primes with the upper endpoint. The smallest permissible primes maximize the tail reciprocal sum. In the product problem with $3\mid p-1$ replacing the first prime 3 in the area list by 2 leaves all tails after that term unchanged. [verify_bounds.py](review/verify_bounds.py) checks the table using exact rational upper bounds on the logarithm at each lower endpoint, proved by truncating the positive Taylor series for the exponential. The ratio $\sqrt p/\log p$ increases on all these rows.

The analytic ranges differ in three places.

1. Above $10^{14}$ use [Lamzouri, Li and Soundararajan, Theorem 1.1(2)](https://arxiv.org/pdf/1309.3595#page=2), which gives least nonresidue at most $(\log p)^2$. For $p<10^{23}$ we have $r\le16$ and $W<163$ using $l=2$ capped by $r$. Beyond this range, $2^r\le p^{1/4}$ by the product of the first 20 primes and induction.
2. For the product with $3\mid p-1$ the better bound $h\le((\log p)^4+25)/2$ suffices from $4\cdot10^{12}$ onward. Use the last two bounds on $W$ at $4\cdot10^{12}$ and $7\cdot10^{12}$ respectively. The product computation consequently stops at $4\cdot10^{12}$.
3. For the product with $3\nmid p-1$, scaling by cubes is bijective on the units. The initial triangle $(3,4,5)$ has $h=5$. For $p\ge10^8$ split at $10^9,10^{14},10^{23}$. The first three intervals have $r\le9,12,17$ and $W<56,94,240$ respectively, using $l=2,2,3$ capped by $r$. The full-product bound works beyond $10^{23}$. The script [product_bound.py](review/product_bound.py) checks these extra comparisons.

## The quadratic filter

Below $10^8$ test all eligible primes. In the remaining finite range, the primes requiring direct verification have every prime $q\le t$ a square modulo $p$. This is sufficient as a filter because the least positive nonresidue must be prime. The condition at 2 gives $p\equiv\sigma\pmod 8$, $\sigma=\pm1$. For odd $q$ quadratic reciprocity then requires

$$
\left(\frac{\sigma p}{q}\right)=1 .
$$

Below $10^{10}$ enumerate permitted classes modulo $8\cdot3\cdot5\cdot7\cdot11$ and test remaining symbols. Above that split the conditions through 47 into two coprime moduli

$$
M=8\cdot13\cdot17\cdot19\cdot29\cdot37\cdot43,\qquad
N=3\cdot5\cdot7\cdot11\cdot23\cdot31\cdot41\cdot47 .
$$

For each permitted residue $a\bmod M$ write $p=a+jM$, $0\le j\le\lfloor(10^{14}-1-a)/M\rfloor$. The translated interval of $aM^{-1}+j\bmod N$ is intersected with the sorted permitted values $bM^{-1}\bmod N$ by binary search, splitting once at wraparound. Apply the remaining prime tests through $t$. In [area.csv](area.csv) the final field counts integers after these congruences and before primality testing, for the four rows using this split.

## The cubic filter

Below $10^8$ test all eligible primes. In the remaining finite product range include only $p\equiv1\pmod3$. Every prime $q\le t$ must be a cube for $p$ to require this check. Since 2 and 3 are cubes, [Pollack, Lemma 2.3 and Theorem 2.4](https://www.pollack-math.net/NABDofficial.pdf#page=60) give $4p=L^2+27M^2$ with $L=2a$, $M=6b$. Thus $p=a^2+243b^2$ with $a,b>0$.

For $5\le q\le t$ prime use [Vandervelde, Theorem 1](https://myslu.stlawu.edu/~svanderv/ratcubicres.pdf#page=1). For some $z\bmod q$ the condition is

$$
(z^2-1)a\equiv 3z(z^2-9)b\pmod q .
$$

Enumerate the line $b=0$ and the permitted finite slopes $a/b$ by scanning $z$. A zero norm modulo $q$ is impossible because $p>q$. Both signs of $b$ are covered by $z\mapsto-z$.

In [product.csv](product.csv) the column `wheel` gives the largest prime whose lines enter the lattice construction, and `lattices` counts the combinations of lines. For each such combination the Chinese remainder theorem gives $a\equiv Cb\pmod R$ and $b\equiv0\pmod F$, with coprime squarefree $R,F$. Start with the basis $(R,0),(CF\bmod R,F)$ of determinant $D=RF$. Gauss reduction for $Q(a,b)=a^2+243b^2$ preserves the absolute determinant. For the resulting basis $u,v$, write $h=Q(u)$, $c=\langle u,v\rangle$. Then

$$
hQ(iu+jv)=(ih+jc)^2+243D^2 j^2.
$$

For upper bound $B$ take every $j\ge0$ with $243D^2j^2<Bh$, reversing both coordinates if necessary. For $j=0$ prime norm permits only $i=\pm1$. Otherwise start at the integer nearest to $-jc/h$ and scan outwards in both directions until $Q\ge B$. Convexity gives every point with $Q<B$. Retain a positive representative, apply the remaining line tests and check all cube conditions again by modular powering for every prime survivor.

The lattice program compares its entire survivor set on $[151,2\cdot10^6)$ with direct modular powering for five cutoff pairs. Three of those small controls are empty. [side_checks.py](review/side_checks.py) supplies positive examples from the larger bands. The full driver also changes the lattice cutoff on two nonempty bands. Replacing 23 by 29 on $[10^{10},2\cdot10^{10})$ reproduces 3 primes. Replacing 23 by 17 on $[10^9,2\cdot10^9)$ reproduces 1,114.

## Exact arithmetic and termination

A base-2 Fermat test can reject composites. Each accepted prime is proved by a sieve or trial division up to its square root. The two prime tables extend to $10^7$ and $2\cdot10^6$, respectively. These also suffice for factoring $p-1$. Modular products use widened arithmetic above 32 bits.

For the lattice calculation, $D\le1{,}078{,}282{,}205$, and each unreduced basis norm is at most $244 D^2$. This bound persists in reduction. Even one failed iteration of the row bound has $243j^2D^2\le 2B\cdot244D^2+486D^2$. The vectors scanned lie within a single basis vector of the ellipse or half a basis vector from the real minimum. The implementation uses signed 128-bit integers for these calculations.

The area search uses $1\le n<m\le200$ and $1\le k\le128$. The product search uses $1\le n<m\le160$ and $1\le k\le256$. Every accepted triangle satisfies $k(m^2+n^2)<p$. A failure within these search limits aborts the program. The recorded rows total 6,811,051 area witnesses and 5,810,527 product witnesses. The example in each row attains the largest hypotenuse returned by the specified search order. Empty rows have zero in both example columns. Adjacent intervals using the same $t$ are combined in the CSV files.

To reproduce the two enumerations separately, run the following from this directory.

```sh
nice -n 15 uv run --frozen python -I verify.py --section area
nice -n 15 uv run --frozen python -I verify.py --section product
```
