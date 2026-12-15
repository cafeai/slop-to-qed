# Sharp sign proportions for quadratic values at primitive elements

[Paper](manuscript/2026-12-15-quadratic-signs.pdf) · [TeX](manuscript/2026-12-15-quadratic-signs.tex) · [Computations](code/README.md) · [Verification](verification/CLAIMS.md)

**cafeai · December 15, 2026 · Research draft**

How often is a quadratic polynomial at a primitive field element a square, and how often a nonsquare? For odd prime powers q, consider separable quadratics and linear polynomials with nonzero constant term. A zero value contributes to neither sign.

| Range | Minimum guarantee for each sign | Sharp example |
|---|---|---|
| Outside 3, 5, 7, 9, 11, 13, 19, 25 and 31 | At least 1/12 of the generators | q = 43 gives 1 of 12 |
| q > 103 | At least 1/4 | q = 103 gives only 6 of 32 |
| q > 211 | Strictly more than 1/4 | q = 211 gives exactly 12 of 48 |

For example, the only primitive argument giving a square for X²+19X+11 over the field of 43 elements is 20. The proof uses an explicit character estimate and a finite calculation over 73 fields, including ten nonprime fields. A second implementation uses translated sets and bit counts.

[Wu and She](https://arxiv.org/abs/2104.12185) already treated the prime-field existence question of Sun. Here the focus is the proportions at individual field sizes. This paper is AI-assisted and has no claim of priority or formal certification.
