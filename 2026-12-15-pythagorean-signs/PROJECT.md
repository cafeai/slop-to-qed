# Question and proof strategy

**cafeai · 15 December 2026**

For an odd prime $p$, let $\chi$ denote its quadratic character. Prescribe an ordered vector of three signs with at least one negative entry. Can one find positive integers $A,B,C$ with $A^2+B^2=C^2$, $C<p$, and those signs as the values of $\chi(A),\chi(B),\chi(C)$?

[Theorem 1.1](manuscript/2026-12-15-pythagorean-signs.pdf) classifies these seven patterns. The largest exceptional prime is 71. The two quantitative bounds treat all eight patterns. The legs may be interchanged. The exception table permits a common factor of all three sides. The primitive-triangle result has a different range.

## Two parts of the classification

1. A coprime pair $x,y>0$ with $x+y\le\lfloor\sqrt{(p-1)/650}\rfloor$ gives a slope in the field. The determinant bound gives uniqueness of the lift. Every allowed matrix sends the pair to parameters $r>s>0$ with $r^2+s^2<p$. This keeps the integer equality and avoids an absolute-value sign change at primes congruent to 3 modulo 4.
2. Each matrix contributes seven nonconstant terms after expansion of its sign test. We track their homogeneous factors, including any zero at infinity. The [matrix certificate](code/slope_certificate.py) and [expanded-product calculation](code/expanded_check.py) agree on the selected 40,910 matrices and 452,424 ordered pairs of terms with the same support. For all other pairs the proof uses the classical multiplicative Weil bound.
3. For $p\ge 3\cdot10^{12}$, the lifted-slope fraction exceeds $465/10^6$. The mean squared discrepancy on the full field is below $440/10^6$. Cauchy–Schwarz gives more than $p/10^6$ pairwise nonproportional ordered triangles for each prescribed pattern.
4. The [finite argument](manuscript/finite.tex) checks the seven target patterns at the remaining primes. Quadratic reciprocity and a filter on the signs of 35 small primes leave only 352 primes requiring direct witnesses above $10^8$. Two implementations check the finite ranges. See [reproduction instructions](code/README.md) and [the proof map](verification/CLAIMS.md).

## Why primitivity needs another argument

A common factor can change all three Legendre symbols. Theorem 6.1 gives more than $p/10^{13}$ primitive ordered triangles per pattern for $p\ge10^{27}$. Its proof restricts the input pair to odd first coordinate and even second coordinate, then uses matrices with odd upper-left entry. The parity of the transformed parameters is now known for each matrix. Removing the square of their greatest common divisor preserves the signs. When both parameters are odd, removing the remaining factor two changes them according to the value of the Legendre symbol at two. This determines a separate target for each matrix. The proof bounds repeated supports by counting rational directions and reduced ratios of Gaussian integers. It uses no finite search.

## Building the paper

Run from this topic directory. Use pdfLaTeX with AMS, Latin Modern, geometry, microtype, mathtools, booktabs and hyperref. Keep the [finite section](manuscript/finite.tex) next to the [main source](manuscript/2026-12-15-pythagorean-signs.tex). On platforms other than macOS omit taskpolicy.

~~~sh
out=$(nice -n 15 mktemp -d)
cd manuscript
nice -n 15 taskpolicy -b pdflatex -halt-on-error -interaction=nonstopmode -output-directory="$out" 2026-12-15-pythagorean-signs.tex
nice -n 15 taskpolicy -b pdflatex -halt-on-error -interaction=nonstopmode -output-directory="$out" 2026-12-15-pythagorean-signs.tex
~~~

## Attribution

Codex assisted with the argument, manuscript and programs. Additional AI-assisted review included independent reconstruction of the argument and checks of the finite calculations. Human expert review remains open.
