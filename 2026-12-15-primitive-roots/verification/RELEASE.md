# Release scope

**15 December 2026 · AI-assisted mathematical draft by cafeai**

The [manuscript](../manuscript/2026-12-15-primitive-roots.pdf) was built from [the accompanying LaTeX](../manuscript/2026-12-15-primitive-roots.tex). Two pdfLaTeX passes produced an A4 AMS article with numbered results and inline bibliography. The final log was checked for unresolved references, missing glyphs and overflow. The pages were rendered and inspected.

## Formal status by named problem

**Sun 4.3(ii) is proved in full in Lean.** [SunTriangles.lean](../../slop/SunTriangles.lean) gives the theorem for every prime above 31 in `Slop.Sun.conjecture_4_3_ii`. The declarations `lower_bound`, `sharp` and `threshold` in the same namespace also establish optimality at 199 and failure at 31. The theorem assumes only primality and the stated cutoff.

**The simultaneous lifting results are complete local theorems.** [Reciprocal.lean](../../slop/Reciprocal.lean) proves `Slop.Reciprocal.simultaneous`, `sharp`, `shifts` and `signed_lifts`. The last takes a specific primitive $x$ modulo $p>5$ for which $x+\varepsilon/x$ is primitive. It proves that at least $p-2$ positive lifts below $p^2$ work at all positive powers. The paper proves the existence cited in Sun 4.10(i) and (ii) by applying the [published prime-field theorem](SOURCES.md) before that step. The Lean file states no global Sun 4.10 conclusion or external existence assumption. [RationalLifts.lean](../../slop/RationalLifts.lean) proves the exact digit criterion and count for eligible polynomial pairs, including the singular cases.

The three modules compiled with trust level zero and warnings treated as errors. The common-generator, area, side-product and nonresidue arguments have no complete named Lean proof in this topic. In particular the GRH-dependent arguments are paper results under an explicit assumption. The combined manuscript is a review draft. The [reproduction guide](../PROJECT.md) and [computations](../code/README.md) give the scope of the finite evidence. No independent human peer review or third-party certification is claimed.
