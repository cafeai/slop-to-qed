# Equal values of signed powers

These programs verify finite searches for

$$x^m+s x^r=y^n+t y^q,\qquad x,y\ge2,\quad m>r\ge1,\quad n>q\ge1,\quad s,t\in\{-1,1\}.$$

The [Scott–Styer supplement](https://homepage.villanova.edu/robert.styer/ReeseScott/indexReese.htm) gives the reference range and the conventions for counting the exceptions to their generalized Pillai equation. The larger search and the finite polynomial checks below use integer or rational arithmetic. They do not require abc. The separate effective finiteness argument in the [manuscript](../manuscript/) uses effective abc.

## Reproduction

Run from this directory. The pinned Python 3.12.11 suffices for the first command. The last two commands also need a C++17 compiler with 64-bit unsigned long and the GMP and GMP C++ development libraries. Set `CXX` to a compiler executable and `GMP_PREFIX` to a nonstandard GMP installation prefix if needed. The script recognizes the usual Homebrew installation on Apple silicon.

```sh
nice -n 15 uv run --frozen python -I verify_scan.py
nice -n 15 uv run --frozen python -I verify_scan.py --reference
nice -n 15 uv run --frozen python -I verify_scan.py --full
```

The default run checks both analytic certificates, the two tables and the classifications. It independently enumerates the smaller box in Python. The reference option also compiles both scanners and checks their full output on that box. The full option reruns both scanners in both boxes and compares complete witness sets and counts. Builds use a temporary directory. On macOS one may run the full command under `nice -n 15 taskpolicy -b` to reduce scheduling priority.

## Search ranges

| Maximum base | Power limit, excluded | Labelled expressions | Distinct values | Unordered equalities | Outside both families |
|---:|---:|---:|---:|---:|---:|
| 52,999 | $10^{20}$ | 767,808 | 706,667 | 63,452 | 42 |
| 1,000,000 | $10^{100}$ | 295,064,590 | 293,555,468 | 1,586,081 | 42 |

The power limit applies separately to $x^m$ and $y^n$, even if their common signed value exceeds that limit. The supplementary [collision table](collisions.csv) contains one row per unordered pair outside the two explicit families. Each record consists of the two labels $(x,m,r,s)$ and $(y,n,q,t)$ in lexicographic order. The same 42 rows occur in each range. This says nothing about possible extra rows above the limits.

### Two independent enumeration methods

[collision_scan.cpp](collision_scan.cpp) merges one nondecreasing stream per leading exponent. For fixed $x,m$ the minus signs occur in decreasing order of lower exponent and the plus signs in increasing order. Consecutive bases have disjoint interiors because
$$(x+1)^m-x^m\ge (x+1)^{m-1}+x^{m-1}.$$
The square case has equality, so its upper endpoint must be retained when advancing the same stream. A value occurring in $k$ labels contributes $k(k-1)/2$ equalities. The program removes pairs with equal lower powers and the adjacent-square identity $z^2+sz=(z+s)^2-s(z+s)$.

[interval_scan.cpp](interval_scan.cpp) instead sweeps the closed intervals $[x^m-x^{m-1},x^m+x^{m-1}]$ by increasing left endpoint. It compares overlapping pairs by advancing the smaller of the two sorted lists of signed values. If $b$ is the factor of $y$ left after removing all primes dividing $x$, equality requires $x^{m-r}\equiv\pm1\pmod b$. The program applies this necessary condition in both directions before the exact comparison. For the second exceptional family it suffices to test that both leading exponents double the lower ones, by completing the square. This independent scan visits 172,785 intervals and 1,094,809 overlaps in the smaller box, then 16,577,434 intervals and 113,468,763 overlaps in the larger one.

For standalone use, each binary takes a base bound and the exponent of 10 in the strict power limit. The stream program uses an **exclusive** base bound (53000 or 1000001). The interval program uses an **inclusive** bound (52999 or 1000000). Both programs write witness rows to standard output and counts to standard error.

## From equalities to classes

Each retained equality supplies two possible positive right-hand sides for $\pm a^i\pm b^j=c$:

$$
|x^m-y^n|=|t y^q-s x^r|,\qquad
|x^m-t y^q|=|y^n-s x^r|.
$$

They give 75 unordered triples. [Scott and Styer, Theorem 1](https://homepage.villanova.edu/robert.styer/ReeseScott/2006JNTPaper/REESE26June2009NOTHIRDSOLUTION.pdf#page=3) identifies all higher-multiplicity cases. Six occur here. Removing them gives 69 unordered triples or 138 ordered triples. Replacing each base with its smallest positive-power root and identifying duplicates then gives [58 image labels](classes.csv). The columns list the two roots in increasing order, followed by the original $c$.

The order matters. The triple $(3,16,13)$ has exactly two representations, yet its image $(2,3,13)$ admits three. Similarly, two different $c$ values derived from a single equality are counted separately. [representations.py](representations.py) checks both sums and absolute differences of all powers in the larger box for every candidate base pair before filtering. It reproduces the triple counts without the two rearrangement formulas.

[compare14.py](compare14.py) then identifies the numerical powers under the adjacent-square identity and interchanges the two sides. It obtains 25 groups. Fourteen each match a different representative on the authors' website. The other eleven meet a higher-multiplicity case. This is a separate equivalence from perfect-power reduction.

## Additional controls

* [controls.py](controls.py) checks the rational exponent inequalities and all 11,207 unordered equalities with upper powers at most $10^8$. Among the 42 exceptional pairs, 15 have two minus signs, 9 have two plus signs, and 18 have different signs.
* [certificate_check.py](certificate_check.py) verifies a degree-43 polynomial certificate for $x^2-x=y^3+y^2$ coefficient by coefficient, including the exponent saving $1/6$ and the genuine solution $(4,2)$. The program uses the polynomial $(4T+1)^{27}(27T-4)^{16}/4^{16}$.
