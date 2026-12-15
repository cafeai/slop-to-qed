# Orthogonal exponentials on spherical shells in odd dimensions

[Paper](manuscript/2026-12-15-orthogonal-shells.pdf) · [LaTeX](manuscript/2026-12-15-orthogonal-shells.tex) · [Exact example](code/README.md) · [Scope and reproduction](PROJECT.md)

For $d\ge3$ odd, let $M_d(a)$ be the largest possible size, allowing infinity as a supremum, of a family of mutually orthogonal exponentials for Lebesgue measure on

$$\Omega_a=\{u\in\mathbb R^d:a<|u|<1\}.$$

**Under complex Schanuel**, every algebraic ratio $0\le a<1$ satisfies $M_d(a)=d+1$. The set of ratios admitting more frequencies is countable, dense and entirely transcendental. With a fixed bound on the diameter of the frequencies, only finitely many exceptional ratios occur.

**Unconditionally**, a dense set of ratios admits at least $d(d+1)/2$ frequencies. More generally, for any fixed irrational $b>1$, a dense set of ratios admits every configuration of distances $1,b$ after a common rescaling. In dimension three, an octahedron gives six frequencies for some ratio between $9/20$ and $1/2$. The [certificate](code/shell_check.py) uses rational inequalities and the intermediate value theorem.

## What changes when the center is removed

The ball implication from Schanuel appears in [Binyamini, Kiro, Kozma and Pila, §8](https://arxiv.org/abs/2610.28477). A rational shell can have radial Fourier zeros that are rational multiples of $\pi$. For example, at $a=1/5$ in dimension three, $5\pi/2$ is a zero. The proof handles these exceptions by the parity of a distance determinant. It establishes joint algebraic independence of all the other positive zeros, together with $\pi$, across all rational shells in every odd dimension at least three.

An irrational algebraic ratio requires a different argument. The exponential coordinates of a zero lie on a quadratic curve. Comparing its two branches at infinity rules out extra linear relations between distinct zeros.

These are AI-assisted mathematical arguments by cafeai. The computational supplement verifies the explicit example. The analytic and algebraic arguments remain paper proofs. This work concerns finite cardinality, a separate question from the spectral-set and tiling equivalence.
