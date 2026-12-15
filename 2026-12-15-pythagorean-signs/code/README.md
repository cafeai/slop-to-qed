# Computational supplement

The [paper](../manuscript/2026-12-15-pythagorean-signs.pdf) uses two finite calculations. Lemma 3.2 selects a family of matrices. Proposition 5.1 covers the finite prime range. Theorem 6.1 on primitive triangles does not use either calculation.

Run the commands below from this directory. Use uv and the repository's frozen environment with Python 3.12.11. The scripts use the standard library. Keep assertions enabled.

## Matrix counts and small orbits

~~~sh
nice -n 15 uv run --frozen python -I slope_certificate.py
nice -n 15 uv run --frozen python -B expanded_check.py --compare
nice -n 15 uv run --frozen python -I orbit_check.py
~~~

- [slope_certificate.py](slope_certificate.py) represents supports by primitive coefficient vectors of their factors. The greedy selection caps support occurrences at five. It also checks the numerical bounds in the large-prime proof with rational arithmetic.
- [expanded_check.py](expanded_check.py) multiplies homogeneous polynomials and retains zero coefficients, including the one encoding a root at infinity. The option shown above checks that the two procedures select exactly the same matrices in the same order.
- [orbit_check.py](orbit_check.py) enumerates all ordered leg pairs at odd primes below 100. It separately constructs small smooth integers by multiplication and traverses the three sign orbits in one depth-first search. It checks the 16 surviving prefixes directly.

The matrix counts are 69,328 candidates, 40,910 selected and 232,724 distinct supports. Multiplicities one through five have respective frequencies 195,993, 28,692, 2,753, 1,696 and 3,590. The sum of their squared multiplicities is 452,424.

## Finite prime ranges

Use a C++20 compiler supporting unsigned 128-bit integers. The commands keep files outside the checkout. Omit taskpolicy on platforms other than macOS.

~~~sh
out=$(nice -n 15 mktemp -d)
nice -n 15 taskpolicy -b clang++ -std=c++20 -O3 -Wall -Wextra -Werror finite.cpp -o "$out/finite"
nice -n 15 taskpolicy -b "$out/finite" small > "$out/small.txt"
nice -n 15 taskpolicy -b "$out/finite" large > "$out/large.txt"
~~~

Check both exit statuses. The [program](finite.cpp) rejects a build with assertions disabled. Above 71 it requires witnesses for all seven patterns containing a negative sign. At 71 it checks failure for two negative legs and a positive hypotenuse. In the table of small primes, bit $j$ is set if a pattern is found. The three bits of $j$ indicate a negative sign on the first leg, second leg and hypotenuse, respectively, starting from the least significant bit. The target mask is 254. Bit zero is excluded from the finite classification. All three sign orbits are needed because the equal-sign orbit supplies the all-negative pattern.

| Check | Expected result |
|---|---:|
| Primes below $10^8$, including 2 | 5,761,455 |
| Assignments missing each of the three orbits | 0, 292, 2 |
| Union of missing assignments | 293 |
| Prefixes through prime 47 | 16 |
| Large integers passing prefix conditions | 203,038,513 |
| Full assignment matches | 192,134 |
| Primes among those matches | 352 |

The filter uses hypotenuse at most 10,000. The witness search allows an initial unscaled hypotenuse of 1,000,000. It always tests the final hypotenuse against the actual prime. The [independent implementation](independent/README.md) uses a different search order, prime enumeration and generation of triangles. It reproduces the 352 surviving primes and all 32 prefix counts. The short Python scripts alone do not check the full prime range.
