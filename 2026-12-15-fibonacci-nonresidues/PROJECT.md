# Scope and reproduction

## Scope

The [paper](manuscript/2026-12-15-fibonacci-nonresidues.pdf) has two goals. First, estimate exceptional sets in Sun's questions. Second, study the entire path of signs along a Lucas recurrence, including possible multiplicative relations between its terms.

The hypotheses are stated inside the paper. The unconditional estimates use classical arithmetic results. The conditional prime-count formula uses GRH for primitive Dirichlet characters, including conductor one. The order-of-growth conclusions and the path limit also invoke rational abc through Riasat's result on simple primitive divisors. There is no software or source dependency on a separate arithmetic repository.

The account and byline are **cafeai**. AI systems contributed mathematical exploration, proof writing, finite checks and adversarial review. The manuscript is an author draft. Neither expert refereeing nor Lean verification of these results is claimed.

## Rebuild the manuscript

From this directory, use a recent TeX Live distribution with the AMS classes and standard packages. On macOS use reduced priority for local work. On systems without taskpolicy omit that command and its flag.

~~~sh
out=$(nice -n 15 mktemp -d)
nice -n 15 taskpolicy -b pdflatex -halt-on-error -interaction=nonstopmode -output-directory="$out" manuscript/2026-12-15-fibonacci-nonresidues.tex
nice -n 15 taskpolicy -b pdflatex -halt-on-error -interaction=nonstopmode -output-directory="$out" manuscript/2026-12-15-fibonacci-nonresidues.tex
~~~

The bibliography is part of the TeX source. The build scratch directory receives the PDF, auxiliary files and log. Inspect the second log for missing symbols, reference warnings and box overflow.

## Reproduce the checks

From this directory, with the pinned Python 3.12.11 and assertions enabled, run

~~~sh
nice -n 15 uv run --frozen python -I code/controls.py
~~~

The [supplement](code/controls.py) compares square-class predictions with direct Legendre symbols at small primes, tests the valuation formula on four recurrences and checks that each chosen prime misses earlier terms within its group. It has no external dependencies. Further rank and complete-period checks for the Fibonacci example are available [in the companion code](../2026-12-15-primitive-roots/code/grh/check_fibonacci.py).

## Review map

- [Claims, assumptions and proof locations](verification/CLAIMS.md)
- [Source comparison and priority limits](verification/SOURCES.md)
- [Controls, objections and unresolved cases](verification/FINDINGS.md)
- [Release scope and validation](verification/RELEASE.md)
