# Release record

**December 15, 2026 · cafeai · AI-assisted research draft**

[Five-page paper](../manuscript/2026-12-15-simultaneous-inverses.pdf) · [LaTeX](../manuscript/2026-12-15-simultaneous-inverses.tex) · [Claim register](CLAIMS.md) · [Reproduction](../code/README.md)

The finite verification visits 6,016,787 distinct prime supports and 26,289,477 candidate integers. It records 5,547,437 successful odd prime fields and fourteen failures. Of 2,466 proper odd extensions, 2,458 have explicit certificates. The remaining eight are checked exhaustively. The two exceptions in even characteristic are handled in the paper.

The prime table summarizes a traversal and requires recomputation for a full audit. The extension data include explicit witnesses for each positive case. The general field theorem and the lifting corollary are mathematical arguments for review. No human referee report or formal certification is claimed.

A complete rerun of the packaged verifier on December 15, 2026 regenerated [fields.txt](../code/fields.txt), [extension.csv](../code/extension.csv) and [primes.csv](../code/primes.csv) byte for byte. The check used Apple Clang 21.0.0, uv 0.13.15 and CPython 3.12.11.
