# Scope and reproduction

## Mathematical dependencies

Theorem 1.1 assumes that for each rational $0<\eta<1/2$ a computable threshold $T(\eta)$ ensures $H^{1-\eta}<\operatorname{rad}(abH)$ for coprime positive integers $a+b=H$ above the threshold. This is the only arithmetic hypothesis. The paper includes its own elementary polynomial Belyi construction and uses no Lean imports.

| Result | Role |
|---|---|
| Proposition 2.1 | After simultaneous gcd reduction and exchange of sides, either $n<10^4$ or the normalized height satisfies $W<\max(100,T(1/42))^{1000}$. |
| Lemmas 3.1 and 3.2 | Construct a Belyi polynomial and separate the nonzero critical values. |
| Proposition 3.3 | For each fixed reduced pattern, save $\Delta=(m-r)/m-1/n>0$ in the exponent of the radical bound. |
| Example 3.4 | Check an explicit degree-43 certificate for $x^2-x=y^3+y^2$. |
| Corollary 4.1 | Bound the anomalous part of the [Scott–Styer question](https://homepage.villanova.edu/robert.styer/ReeseScott/2006JNTPaper/REESE26June2009NOTHIRDSOLUTION.pdf). |

The variable-exponent estimate uses a fixed slope on the radical. The fixed-exponent argument constructs a polynomial of lower growth retaining the primes of the height triple, apart from a computable finite set. Related background includes [effective abc](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Main.lean) and [Surroca's Belyi approach](https://arxiv.org/abs/math/0408168). The numerical cutoff given by effectivity can be far beyond the limits tested here.

## Reproduction

Run from this topic directory. The first command checks the data and polynomial identities. The second adds both arbitrary-precision searches. Use the pinned uv environment and, for the larger check, a C++17 compiler with GMP. The [supplement](code/README.md) gives installation details and describes the independent controls.

~~~sh
nice -n 15 uv run --frozen python -I code/verify_scan.py
nice -n 15 uv run --frozen python -I code/verify_scan.py --full
~~~

Both searches use exact integer arithmetic. The finite result would be refuted by any new pair of unequal labels in the stated box that survives the family exclusions. A solution outside the box would not contradict this finite test.

The [source](manuscript/2026-12-15-signed-powers.tex) is self-contained. Use pdfLaTeX twice with shell escape disabled in a temporary build directory.
