# Claims and dependencies

In the [manuscript](../manuscript/2026-12-15-orthogonal-shells.pdf), $d=2m+1\ge3$ and $\Omega_a$ is the shell $a<|u|<1$ with Lebesgue measure. Frequencies use $\exp(i\lambda\cdot u)$. The outer radius is one throughout. $M_d(a)$ is the supremum of the sizes of finite orthogonal frequency sets.

## Unconditional assertions

**Lemma 2.1.** Slicing perpendicular to the frequency difference and integrating by parts gives the equation $G_m(x)=G_m(ax)$ for a positive distance $x$. The leading oscillations have different amplitudes, so positive zeros exist. A regular simplex gives $M_d(a)\ge d+1$.

**Theorem 1.2.** For every fixed irrational $b>1$, a dense set of ratios supports two zero distances $z,bz$. Every configuration in $\mathbb R^d$ with distances in $\{1,b\}$ then works after multiplication by $z$. The proof uses density of a two-torus flow, a uniform waiting-time argument and persistence of a simple zero. Choosing $b=\sqrt2$ gives $\binom{d+1}{2}$ frequencies on a dense set. The dense set can depend on $b$.

**Example 2.2.** A separate [rational certificate](../code/shell_check.py) proves the sign conditions used to obtain an octahedron in dimension three for some $9/20<a<1/2$.

## Assertions assuming complex Schanuel

- **Lemma 3.1 and Theorem 3.2.** For rational $a$, isolate the lattice zeros and remove them. The union of all remaining positive zeros over every $m\ge1$ and rational ratio is jointly algebraically independent with $\pi$, taking each value only once. The common-pole argument uses irreducibility of the ordinary Bessel polynomials.
- **Theorem 4.1.** At a fixed irrational algebraic ratio and fixed dimension, all distinct positive radial zeros are algebraically independent. The proof uses a power basis of $\mathbb Q(a)$ and two branches of a quadratic equation over a rational function field.
- **Lemma 5.1 and Corollary 5.2.** The determinant lemma is elementary. Its application to the mixed rational-shell distances uses Theorem 3.2. Both the order and the rational ratio may vary from pair to pair.
- **Theorem 1.1.** For every algebraic ratio, $M_d(a)=d+1$. For each fixed frequency diameter only finitely many ratios admit $d+2$ frequencies. The finite-diameter assertion uses o-minimality of the restricted analytic functions and exclusion of rational ratios. The union over integer diameter bounds is countable. Theorem 4.1 excludes irrational algebraic ratios. Density comes separately from Theorem 1.2.
