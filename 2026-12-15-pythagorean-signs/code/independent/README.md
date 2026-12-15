# Independent checks of the finite prime range

These programs check the finite proposition in [the manuscript](../../manuscript/2026-12-15-pythagorean-signs.tex). They use neither the candidate list nor the witness list produced by [the primary calculation](../finite.cpp). They share its mathematical reduction to three sign orbits and their assigned prime cutoffs. The slope and character-sum arguments for the infinite range are separate.

## Running the checks

Use the repository’s pinned Python environment through uv and a C++20 compiler with unsigned 128-bit arithmetic. Keep assertions enabled. The following macOS commands run sequentially from this directory and put all generated files in a new temporary directory. On Linux omit `taskpolicy -b`.

```sh
work=$(nice -n 15 mktemp -d)
nice -n 15 uv run --frozen python -I independent_patterns.py "$work/words.txt"
nice -n 15 taskpolicy -b clang++ -O3 -std=c++20 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=undefined independent_crt.cpp -o "$work/crt"
nice -n 15 taskpolicy -b "$work/crt" "$work/words.txt" "$work/primes.txt"
nice -n 15 taskpolicy -b clang++ -O3 -std=c++20 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=undefined independent_small.cpp -o "$work/small"
nice -n 15 taskpolicy -b "$work/small"
nice -n 15 shasum -a 256 "$work/words.txt" "$work/primes.txt"
```

## How the checks differ

* [independent_patterns.py](independent_patterns.py) tests each odd prime below 100 by iterating over the hypotenuse and one leg and finding the other by integer square root. It determines signs by Euler's criterion. To handle the large range, it constructs the parity vectors of smooth integers by successive prime-power extension, starting at 1. It visits primes in order of decreasing occurrence in the parity constraints and searches for assignments missing each sign orbit.
* [independent_small.cpp](independent_small.cpp) uses a segmented sieve for primes from 101 through 99,999,999. It generates triangles by the three Berggren transformations, checks their integer equations directly and computes the signs by modular exponentiation. It can exchange legs or scale a triangle by the least nonresidue when the resulting hypotenuse is below the prime. Each prime needs positive witnesses for all seven patterns containing a negative sign. Exhausting the search without them aborts, so no completeness theorem about the tree or the height cutoff is needed.
* [independent_crt.cpp](independent_crt.cpp) uses a different partition of the local conditions through 47. It forms two lists of additive CRT contributions, one for 11, 13, 23, 31, 41, 47 and one for the remaining primes. The local modulus for 2 is 8. For each modulus M dividing their product D, the summand for residue r is r times the unique idempotent equal to 1 modulo M and 0 modulo D/M. The lists contain sums reduced to the interval [0,D). Their pairwise sums lie in [0,2D), so the two target intervals are the prime range itself and its translate by D. Sorting both lists permits a monotone scan in opposite directions. Each admissible integer occurs exactly once by CRT uniqueness and the fact that the upper threshold is below D.
* The remaining prime signs through 149 are checked against the surviving assignments. A base-2 Fermat test only rejects composites. Full trial division by all odd divisors up to the square root certifies the remaining primes. Each prime's entire sign vector is verified by Euler's criterion. The witness search then scans Euclid parameters by row without parity or coprimality restrictions. The unscaled hypotenuse is below two million, and the program checks the true size after scaling.
* The modulus is below 2⁶². Hence all two-list sums fit in 64 bits, with the idempotent products and modular exponentiation for large primes using 128-bit intermediates. For the small-prime program the modular products are below 10¹⁶. Both C++ programs assert the needed integer identities.

## Expected results

The seven lists of exceptions reproduce the five rows of Theorem 1.1 after distinguishing both leg orders. The Python enumeration uses a set bit for a positive sign and tests codes 0 through 6. The C++ witness checks use a set bit for a negative sign and test codes 1 through 7. The first check finds 1,593 primitive triples through hypotenuse 10,000 and 454 distinct parity constraints on smooth triples. Missing the uniform-sign orbit, the opposite-hypotenuse orbit and the unequal-leg orbit gives 0, 292 and 2 assignments respectively. Their union has 293 distinct elements and 16 distinct prefixes on the first 15 primes.

| Quantity | Independent result |
|---|---:|
| Primes from 101 up to 10⁸ | 5,761,430 |
| Sum of those primes | 279,209,790,386,216 |
| Large integers passing the first 15 signs | 203,038,513 |
| Large integers matching a full assignment | 192,134 |
| Prime matches in the classes 1 and 3 modulo 4 | 130 and 222 |
| Total surviving primes in [10⁸, 3·10¹²) | 352 |
| Sum of these 352 primes | 570,289,036,860,544 |

The 32 prime counts indexed by prefix and by residue modulo 4 agree individually with the primary program. Both text files use one decimal integer per line in increasing order with LF endings. Their SHA-256 digests are

```text
3a5b12426dcf57631763f96fe7799bf1c04a030e55ce5d17c421c7ce1fde389f  words.txt
97f776eec416e4eb97594d7f82bcb948a899ceac7ccdfc6504f6ce8df07d7021  primes.txt
```
