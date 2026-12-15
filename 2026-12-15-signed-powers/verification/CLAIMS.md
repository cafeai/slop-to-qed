# Claims and dependencies

The [manuscript](../manuscript/2026-12-15-signed-powers.pdf) treats $x^m+s x^r=y^n+t y^q$ for integers $x,y\ge2$, $m>r\ge1$, $n>q\ge1$ and independent signs $s,t\in\{-1,1\}$.

## Theorem 1.1 · Effective finiteness

Hypothesis A requires a computable $T(\eta)$ for each rational $0<\eta<1/2$ such that every primitive addition $a+b=H\ge T(\eta)$ of positive integers satisfies $H^{1-\eta}<\operatorname{rad}(abH)$. Under this assumption there is a terminating search outside the two families

1. $x^r=y^q$.
2. $m=2r$, $n=2q$, $t=-s$ and $y^q=x^r+s$.

The theorem allows the exponents to vary. Its two reductions have distinct dependencies.

- **Proposition 2.1.** Divide each exponent pair by its gcd and interchange the two sides and signs if needed. Equal leading degrees yield only the listed families. For $m<n$, a common-prime decomposition and the single slope $41/42$ give $n<10^4$ or $W<\max(100,T(1/42))^{1000}$, with $W$ the normalized height in §2. The latter bounds the bases and all reduced exponents. Each reduced solution has finitely many lifts.
- **Lemmas 3.1 and 3.2.** The polynomial Belyi construction and separation of nonzero critical values use no abc hypothesis. The reduced fractions $r/m,q/n$ are distinct. The strict decrease of $(1-v)v^{v/(1-v)}$ then separates the respective critical-value moduli.
- **Proposition 3.3.** At fixed reduced exponents the common value $\tau$ is tested by a Belyi polynomial of degree $d$. The radical estimate saves $\Delta=(m-r)/m-1/n>0$ in the exponent of $\tau$. Hypothesis A at $\eta=\Delta/(2d)$ gives an effective upper bound.

## Corollary 4.1 · Scott and Styer's question

Subtract two signed representations with distinct exponents on both bases. The upper terms dominate the lower ones, giving the equation above after sign normalization. A shared exponent and the two exceptional conditions account for the elementary or trivial families. The published higher-multiplicity classification is used to extract the remaining triples with exactly two representations.

The [two finite scans](../code/README.md) compare individual leading powers below $10^{20}$ and $10^{100}$ in separate base ranges. They do not rely on Hypothesis A and do not reach the algorithm's full cutoff.
