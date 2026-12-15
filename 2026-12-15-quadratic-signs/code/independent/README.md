# Shifted-square verification

This implementation evaluates all monic separable quadratics, including both split and irreducible polynomials, and all monic linear polynomials with nonzero constant term. It covers every field on the quarter-bound exception list and, as a control, all odd prime fields through 1000. It works without loading a candidate list or a multiplication table from the main program.

## Reproduction

From this directory, run the following commands on macOS with a C++20 compiler that supports unsigned 128-bit integers. Keep assertions enabled. On Linux omit `taskpolicy -b`.

```sh
work=$(nice -n 15 mktemp -d)
nice -n 15 taskpolicy -b clang++ -O3 -std=c++20 -Wall -Wextra -Werror shifted.cpp -o "$work/shifted"
nice -n 15 taskpolicy -b "$work/shifted" > "$work/shifted.csv"
nice -n 15 cmp "$work/shifted.csv" shifted.csv
```

## Method

For m = q−1, n = φ(m), let h count the elements after sieving out the first k prime divisors of m. Multiplying the analytic comparison by 2m clears its fractions. The strict sufficient condition is

    3mn − 2(m+2)h − 4m > 4h(2^k − 1)√q.

The program checks positivity and squares the two sides using 128-bit arithmetic. Among the odd prime powers up to 65,536 this leaves 73 cases. Adding the control primes gives 187 fields.

Field elements are encoded by digits in base p, starting with the constant coefficient. For each q = p^d, test relations X^d = A(X) in increasing order of the integer encoding of A until repeated multiplication by X cycles through all q−1 nonzero residues and returns to 1. This proves every nonzero element of the quotient ring is invertible. The accepted code appears in the A column, and N is the number of primitive elements. In degree one, X is the constant A.

Write G for the primitive elements. For each shift t store the bit set G+t. For each nonzero D store the sets of y where y²−D has positive and negative character. Intersect each of those sets with G+t and count bits. This tests each monic separable quadratic exactly once since (t,D) maps bijectively to (b,c)=(2t,t²−D). The G+t sets with t nonzero also give the linear census directly. No reduction by dilation symmetry is used.

## Reading the data

The four groups of columns in [shifted.csv](shifted.csv) give separate minima for positive and negative character values of monic quadratics and monic linear polynomials. For each group the next two columns give the coefficients b,c of a witness, and ties counts all monics attaining the minimum. A linear witness has b=1. Zeros count toward neither sign. The last column gives the largest absolute difference between the positive and negative counts. For a general leading coefficient one must allow the signs to interchange.

The computation covers 108,489,064 quadratic and 99,664 linear polynomials. The smaller sign count agrees in each of the 73 cases with the main program. Outside the nine zero-minimum fields, the sharp combined lower fraction is 1/12 at q=43. For example, on primitive elements the only positive value of the character of X²+19X+11 occurs at X=20. At q=103, X²+30X+1 gives 6 positive signs out of 32. At q=211, X²+149X+1 gives 12 positive signs out of 48.
