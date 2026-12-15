# Checking simultaneous primitivity

The [manuscript](../manuscript/2026-12-15-simultaneous-inverses.pdf) gives the character bound and the monotone reduction to 26,289,477 candidate integers. The two field computations use the same list. This is a count of integers in the search, including composites, rather than a count of primes or fields.

## Commands

Run from this directory within the repository. Use uv 0.13.15 and the pinned Python 3.12.11 environment. Only the standard library is needed. The complete replay also needs a C++20 compiler supporting 128-bit unsigned arithmetic, such as Clang on macOS or GCC on 64-bit Linux. Set CXX to the compiler name if needed.

~~~sh
nice -n 15 uv run --frozen python -I verify.py
nice -n 15 taskpolicy -b uv run --frozen python -I verify.py --full
~~~

On systems other than macOS omit taskpolicy. The default checks the rational bounds, independently verifies all 2,466 extension entries, directly enumerates odd prime fields through 20,000, and checks every reported prime example by modular inversion and powering. The full run additionally reproduces the three data files in a temporary directory and compares their bytes. It aborts on any discrepancy. Compile with assertions enabled throughout.

## Traversal

[bounds.py](bounds.py) covers supports with at least 15 distinct primes. [sieve.hpp](sieve.hpp) implements the support-dependent cutoff and traverses the remaining integers. For each support size the search starts at 2. Appending the next smallest available primes minimizes the admissible completed product and simultaneously maximizes its cutoff. Each branch is pruned only when even that minimal completion is too large. The prime table covers every prime below 20,000,000. Exhaustion of the table is checked explicitly and aborts the program. A separate assertion checks that each cutoff is below 2^61.

The cutoff uses reciprocal rounding with denominator 10,000,000. The sum of at most 42 rounded numerators fits in an unsigned 64-bit word. The numerator for each cost uses 128 bits, with at most 42 powers of two and a multiplier below 420,000,000. The minimum never exceeds 2^42. The cutoff square is formed in 128 bits before conversion. Support products are bounded by repeated division before multiplication. Each added power is tested by division too.

## Prime fields

[prime.cpp](prime.cpp) regenerates [primes.csv](primes.csv). A failed strong probable-prime test is used only for composite rejection. For every survivor the order tests on a successful element force primality without any unproved assumption on the six bases. Missing a witness is a fatal error when the candidate exceeds 10,001. Smaller unwitnessed candidates undergo full enumeration and trial division.

For speed one may first restrict a prospective witness x to a nonsquare with x²+1 and x²−1 both squares. The lookup table uses quadratic reciprocity and the Jacobi symbol on the odd part of each test value. This filter only runs above 10,001. Every accepted witness passes the complete order tests, regardless of that table. Small exceptional fields are tested without it.

The modular product uses radix R=2^64. Six Newton steps followed by an explicit inverse check produce the inverse of the odd modulus p modulo R. With z the product of two representatives below p and t=−z/p modulo R, the integer z+tp is divisible by R and smaller than 2pR<2^126. Thus a 128-bit intermediate and at most one final subtraction suffice. Unsigned wrap modulo R is intentional in the inverse and t.

The columns in the table give the support size, number of distinct supports, total candidates, prime witnesses counted by modulus, sum of the witnessed primes, largest witnessed prime, largest returned generator, the corresponding prime, and the largest prime factor in the visited supports. A zero maximum denotes an empty class. The sum uses 128 bits. The order tests use all and only the primes dividing p−1, supplied by the traversal itself. No claim about minimal generators is needed.

## Extension fields

[fields.cpp](fields.cpp) regenerates [fields.txt](fields.txt), one row per proper extension candidate. Each row gives q, p, k and the distinct prime factors of q−1, with q=p^k. For k≥3 a table of all prime powers below 2^61 suffices using base primes below 2^21. For k=2 a floating-point square-root estimate is corrected by integer comparisons in both directions. Trial division then verifies the root's primality.

[witness.cpp](witness.cpp) reads that text and regenerates [extension.csv](extension.csv). Its four columns are q, p, k and a nonnegative integer c. A positive c has base-p digits f₀,…,fₖ₋₁ starting at the units digit. It certifies that the image of T in the algebra with relation T^k=Σ fᵢ T^i has the three required orders. The first order implies that the algebra itself is a field. Zero marks a complete exceptional search. In this run p<10^7 and k≤12, both checked. All coefficient products are reduced immediately, with unrestricted products below 10^14. The search for larger q uses a fixed integer sequence, with intentional unsigned wrap. Its output is checked, and failing to find a witness aborts. No probability estimate enters the proof.

[check_extensions.py](check_extensions.py) uses a different algorithm, evaluating products by repeated multiplication by T and exponentiating from the highest bit. It checks the recorded orders by taking the actual inverse in each certified field. In the eight exceptional proper extensions it constructs a field from a primitive element, explicitly enumerates all generators and tests the two signs. It also checks that the rows are distinct, that p is prime and that the supplied prime support is exact in every row. The count of extension candidates by degree is

| Degree | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Count | 2351 | 44 | 45 | 6 | 10 | 2 | 4 | 1 | 2 | 1 |

## Recorded results

The [prime table](primes.csv) records 6,016,787 supports and 26,289,477 integers. There are 5,547,437 successful prime moduli in this finite range, with sum 6,840,352,586,659,197,751. The largest returned generator was 3,124 at the prime 28,706,872,734,541. Exhaustive failure occurred at the fourteen prime fields in Theorem 1.1. The first six support rows agreed with a separate run omitting the quadratic priority filter.

The [extension table](extension.csv) records 2,458 successful proper extensions and eight failures. The C++ witnesses were generated with undefined-behavior checks enabled, and every row passed the independent polynomial test. The short verification also tested all prime fields up to 20,000 by direct enumeration and agreed on the fourteen exceptional odd primes.

On December 15, 2026 a fresh run of the full command compiled all three packaged programs with the shared traversal in place. The regenerated fields.txt, extension.csv and primes.csv matched the distributed files byte for byte. This run checks reproducibility. Independent checks of the algorithm are described [separately](../verification/FINDINGS.md).
