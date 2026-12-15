# Scope and reproduction

## Statements and dependencies

| Result | Input | Scope |
|---|---|---|
| Theorem 1.1 | Complex Schanuel, restricted analytic o-minimality, Theorems 3.2 and 4.1 | Maximum for algebraic ratios and bounded-frequency finiteness |
| Theorem 1.2 | Elementary asymptotics, torus density, contraction principle | Dense exceptional set and the two-distance construction |
| Example 2.2 | Rational Taylor bounds | Six frequencies in dimension three |
| Theorem 3.2 | Complex Schanuel and irreducibility of ordinary Bessel polynomials | Joint independence for rational ratios, with lattice zeros removed |
| Theorem 4.1 | Complex Schanuel and algebraic function fields | Independence at each fixed irrational algebraic ratio |
| Corollary 5.2 | Theorem 3.2 and a parity argument | Mixed distance constraints from rational shells, all outer radii one |

The paper states the [complex Schanuel hypothesis](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Schanuel.lean) explicitly. It does not import a proof of that hypothesis. The unconditional construction uses the irrationality of a prescribed **distance ratio** $b$. The transcendence conclusion concerns the **radius ratio** $a$ and uses Schanuel. No assertion about the maximum at every exceptional $a$, or about even dimensions, is made.

## Reproduction

Run from this topic directory with the pinned uv environment. Assertion checks must be enabled.

~~~sh
nice -n 15 uv run --frozen python -I code/shell_check.py
~~~

The [example guide](code/README.md) gives the six inequalities and explains the error estimates. The signs are exact. Decimal values printed by the program are illustrative.

The [source](manuscript/2026-12-15-orthogonal-shells.tex) is a self-contained AMS article with embedded bibliography. In a temporary build directory, run pdfLaTeX twice with shell escape disabled.
