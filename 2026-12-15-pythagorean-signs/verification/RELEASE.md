# Release record

**15 December 2026 · cafeai · Research draft for review**

[Paper](../manuscript/2026-12-15-pythagorean-signs.pdf) · [Main TeX](../manuscript/2026-12-15-pythagorean-signs.tex) · [Finite section](../manuscript/finite.tex) · [Reproduction](../code/README.md)

## Scope

The seven-pattern classification in Theorem 1.1 combines a proof for large primes with exhaustive coverage of the remaining range. The two quantitative theorems cover all eight patterns. Theorem 1.2 uses a finite calculation on matrices. The primitive estimate in Theorem 6.1 is a separate paper proof. See the [proof map](CLAIMS.md), [external inputs](SOURCES.md) and [findings](FINDINGS.md).

## Checks

- The publication PDF was built twice with pdfLaTeX in a fresh output directory. All seven A4 pages were rendered and inspected. The final build reported no unresolved references, warnings, missing characters or box overflow. The byline and date appear on page one. The PDF author is cafeai.
- Two programs enumerated the matrix family, one by factors and the other by expanded homogeneous polynomials. They selected 40,910 identical matrices and agreed on the 452,424 ordered support coincidences.
- The small sign-table checks, the assignment filter and the matrix programs ran in the repository's frozen uv environment with Python 3.12.11. The independent assignment list matched its recorded SHA-256 digest. The primary and independent C++ calculations both covered the finite prime ranges. Their enumeration methods, totals and checksums are described in the [computational supplement](../code/README.md) and [second calculation](../code/independent/README.md).

The proof and calculations were developed with AI assistance. Model-based review prompted explicit parity and coefficient checks and a distinction between the filtering and witness-search bounds. Human peer review remains open. No historical priority or external certification is claimed.
