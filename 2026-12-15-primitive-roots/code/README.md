# Primitive roots and integer triangles

The problem numbers follow [Zhi-Wei Sun, *New observations on primitive roots modulo primes*, version 5, pp. 14–17](https://arxiv.org/pdf/1405.0290v5#page=14). This supplement contains the finite parts of the proofs and independent arithmetic checks. The [manuscript](../manuscript/) gives the analytic arguments. The deductions for 4.1(ii), 4.2(ii) and 4.3(i) use Dirichlet GRH. The finite searches are unconditional.

## Reproduction

Run either command from this directory. The pinned Python 3.12.11 and its standard library suffice for the first command. The full calculation additionally requires a C++20 compiler supporting signed and unsigned 128-bit integers, such as Clang or GCC on 64-bit Linux or macOS.

```sh
nice -n 15 uv run --frozen python -I verify.py
nice -n 15 uv run --frozen python -I verify.py --full
```

The first command checks the threshold calculations, small-prime exceptions, sign and subgroup arguments, all table partitions, and the reported example primes and triangles. The second also builds the search programs in a temporary directory, regenerates all arithmetic rows and compares them with the published CSV tables. Use `--section product` or `--section area` in place of `--full` for one search. Set `CXX` to select the compiler executable. On macOS, `nice -n 15 taskpolicy -b uv run --frozen python -I verify.py --full` gives sustained calculations background priority.

The search programs stop on an unverified prime. Their witness limits are failure thresholds. A successful completion requires the full set of rows, in particular rows where the filtered prime count is zero.

| Problem | Search | Explicitly tested primes | Evidence |
|---|---|---:|---|
| 4.2(ii) | Primitive product of the three integer sides | 5,810,527 | [Product table](product.csv) |
| 4.3(i) | Primitive area | 6,811,051 | [Area table](area.csv) |

The numbers refer to different searches and need not count disjoint sets of primes. [Triangle coverage](triangles.md) specifies the exact intervals, reciprocal characters, lattice enumeration, controls and integer bounds for both rows.

## Additional controls

| File | Purpose |
|---|---|
| [boundaries.py](review/boundaries.py) | Direct first-return orders and all integer triangles for primes below 100. For 4.2(ii), a witness exists at 11 and none exists at 13 or 31. |
| [reciprocal.py](reciprocal.py) | Rational maps on every residue at odd primes through 19, with independent generator tests through exponent four. Includes 158 regular examples, 28 singular examples forbidding all digits, 39 singular examples admitting all digits and 373 prescribed singleton exclusions. |
| [verify_short.py](review/verify_short.py) | All eight Legendre sign assignments for 4.3(ii), sharpness at 199 and failure at 31. For 4.10, 355 admissible signed base pairs and 23,715 successful lifts through 101, with direct order checks through prime 31 and exponent four. |
| [signs.py](review/signs.py) | The [all-nonresidue question](https://mathoverflow.net/questions/392111/pythagorean-triples-and-quadratic-residues-modulo-primes) from A260911. The finite checks cover 8,192 sign assignments and 371 primes. |
| [validate.py](grh/validate.py) | The generator test of 4.1(ii) over six lists with 544,928 units, 1,600 subgroup indices and 7,371 pointwise lower-bound tests. Includes two counterexamples to replacing local generators by maximal order and to skipping the check modulo $p^2$. |
| [check_fibonacci.py](grh/check_fibonacci.py) | Square-class rank 44 through index 48. The first ten terms exhibit 128 equally frequent sign patterns across 368,640 units modulo 2,042,040. This checks finite algebra only. |

For the nonresidue bound, let $n_p$ denote the least positive quadratic nonresidue modulo $p$. The target for $p>50$ is a triangle below $p$ with all three sides nonresidues and hypotenuse at most $\max(1599,5n_p)$. For $p>2665$ and $n_p>5$, use $(3n_p,4n_p,5n_p)$. When $n_p\le5$, the script checks all assignments of signs to the thirteen primes through 41. For each assignment it finds a monochromatic primitive triangle of hypotenuse at most 533 whose signs depend only on these primes. Among the assignments with a negative sign at 2, 3 or 5, scaling by the first such prime when needed gives a triangle of nonresidues with hypotenuse at most 1599.

For each prime $50<p\le2665$, the script searches primitive triples in increasing order of hypotenuse. A common multiplier preserves equality of the three signs. For a monochromatic triple, the least multiplier giving three nonresidues is 1 or $n_p$. The largest least hypotenuse is 195, attained at $p=641$.

Each of these scripts can also be run individually, for example `nice -n 15 uv run --frozen python -I review/signs.py`. The [companion study](../../2026-12-15-pythagorean-signs/README.md) addresses both mixed-sign questions in A260911. The [Fibonacci paper](../../2026-12-15-fibonacci-nonresidues/README.md) gives exceptional-set estimates and leaves the universal assertions unresolved.
