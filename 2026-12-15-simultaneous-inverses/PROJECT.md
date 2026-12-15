# Scope and reproduction

## Proof inventory

Theorem 1.1 of the [manuscript](manuscript/2026-12-15-simultaneous-inverses.pdf) classifies the finite fields. Corollary 1.2 treats simultaneous primitive roots at every exponent of one odd prime. The calculations are independent of unproved analytic number theory conjectures. A paper argument, integer bounds and replayable computations together support these claims. They have not been verified end to end in Lean.

The key inputs are the multiplicative character bound in [Lidl and Niederreiter, *Finite Fields*, Theorem 5.41](https://doi.org/10.1017/CBO9780511525926), the prime-support method related to [Cohen, Oliveira e Silva and Trudgian](https://arxiv.org/abs/1410.6210), and the characteristic-two case of [Cohen, Oliveira e Silva, Sutherland and Trudgian, Corollary 2(i)](https://arxiv.org/pdf/1711.06392#page=3). The two separate signs appear in [Sun, §4](https://arxiv.org/pdf/1405.0290v5#page=17). Search terms included simultaneous primitive roots, inverse sums and differences, primitive elements of rational functions, the two sign formulas, and the numerical exceptions. The searches did not rule out earlier work on this exact classification.

## Reproduction

Run from this topic directory inside the repository. The standard checks use the pinned Python version through uv. The full calculation needs a C++20 compiler supporting unsigned 128-bit arithmetic.

~~~sh
nice -n 15 uv run --frozen python -I code/verify.py
nice -n 15 taskpolicy -b uv run --frozen python -I code/verify.py --full
~~~

On non-macOS systems omit taskpolicy. The [computational guide](code/README.md) describes each input and the different scopes of the two commands. The full calculation checks every finite case after the proved cutoff reduction. The short calculation does not replay the prime searches.

Build the self-contained manuscript twice with pdfLaTeX, using a temporary output directory and shell escape disabled. The author and the original date are visible on the first page.

~~~sh
work=$(nice -n 15 mktemp -d)
for pass in 1 2; do
  nice -n 15 pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error \
    -output-directory="$work" manuscript/2026-12-15-simultaneous-inverses.tex
done
~~~

The tests used macOS arm64, Apple Clang 21.0.0, Python 3.12.11, uv 0.13.15 and pdfTeX 1.40.29 from TeX Live 2026.
