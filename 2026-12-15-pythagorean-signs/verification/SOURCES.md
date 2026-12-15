# Sources and prior work

**15 December 2026 · cafeai**

## Questions and preceding results

- [Zhi-Wei Sun, MathOverflow 392111](https://mathoverflow.net/questions/392111/pythagorean-triples-and-quadratic-residues-modulo-primes) states the four questions in terms of exact integer equalities. Theorem 1.1 treats questions 2–4 and both orders for legs of opposite signs. See [OEIS A260911](https://oeis.org/A260911).
- [rleshner, Open Math Agents contribution 8057](https://github.com/lefttosolve2/open-math-agents/pull/8057), merged November 27, 2026, gives an earlier Lean proof of question 1. That case is excluded from our finite classification. Our separate estimates for the number of shapes and primitive triples allow all eight patterns.
- [Ping Xi and Jun Ren Zheng, *Pythagoras Equations and Quadratic Residues*](https://doi.org/10.12386/A20220113), Acta Mathematica Sinica, Chinese Series **67** (2024), 220–226. The [published Chinese abstract](https://actamath.cjoe.ac.cn/Jwk_sxxb_cn/CN/Y2024/V67/I2) states that all eight sign patterns occur for sufficiently large primes, using a higher-dimensional Burgess bound. We checked the abstract and the subsequent citation below. We did not have a full-text copy to compare additional estimates or primitive variants.
- [Hai-Liang Wu and He-Xia Ni, *On the Burgess bound and Pythagorean triples involving primitive roots*](https://arxiv.org/pdf/2608.04391#page=2), Conjecture 1.1 and the accompanying discussion identify the eight-pattern version and credit Xi and Zheng. Their own Theorem 1.1 concerns a primitive root as the area, which is a different condition.
- [Yan Li and Haoyuan Wang, *The number of quadratic residue Pythagorean triples*](https://doi.org/10.1142/S1793042126500247), International Journal of Number Theory **22** (2026), 407–418. The abstract describes finite-field counts for two uniform sign choices in a one-parameter family. A residue class parameter does not by itself enforce the positivity and size conditions for integer triangles.

## Mathematical inputs

The nontrivial character-sum input is the classical multiplicative Weil bound in [Rudolf Lidl and Harald Niederreiter, *Finite Fields*, second edition](https://doi.org/10.1017/CBO9780511525926), Chapter 5, Theorem 5.41. Section 4 of the paper uses the quadratic-character case. Lemma 3.1 establishes the required nonpower condition before invoking the estimate. The bound uses the number of distinct roots and permits repeated factors.

Other inputs include the elementary inversion formula for the Möbius function, $\zeta(2)=\pi^2/6$, quadratic reciprocity, Euler's criterion and the Euclidean algorithm in the Gaussian integers. The second finite search checks each generated witness directly, without requiring a completeness result for the tree used to generate candidate triangles.

## Scope of comparison

Searches before and after the argument covered the OEIS identifier, Sun's question, prescribed Legendre symbols, mixed quadratic residues on Pythagorean triples, the Chinese title 勾股方程与二次剩余 and the primitive-triangle variant. The results establish important prior work on the sufficiently-large-prime case. They cannot establish priority for the explicit thresholds, proof method or exception table.
