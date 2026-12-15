# Mathematical checks and remaining limits

## Independent controls

- **Triangle arithmetic.** At 31 the five possible primitive triples have area signs all negative. At 199 the six primitive triples of hypotenuse below 41 have nonsquare areas. Scaling multiplies area by a square. Both boundaries are tested by kernel reduction in the triangle proof.
- **Primitive triangles.** A prime power in the smoothed sum is itself a usable scale. Replacing it with its underlying prime can change the order of the scaled quantity. The [area search](../code/area.csv) tested 6,811,051 primes and the [side-product search](../code/product.csv) tested 5,810,527. These are separate totals with possible overlap. For the cubic filter, tests against direct modular powering include positive examples as well as empty bands. Zero counts alone cannot check that a filter admits every survivor.
- **Local generators.** The prime 17 generates the units modulo 3, but has order 2 modulo 9. The integer 2 has maximal order modulo 21 but order 3 modulo 7. The [subgroup checks](../code/grh/validate.py) test both obstructions. In the proof, the distribution of uniform units is transferred to primes through Lemma 5.2.
- **Lifting.** Two maps can forbid the same digit. The exact family count uses the cardinality of an image set. A zero derivative may forbid all digits or none, distinguished by the offset. The [finite controls](../code/reciprocal.py) compare the prediction with actual orders through level four for odd primes through 19.

The [supplement](../code/README.md) specifies the hypotheses, coverage, exact scripts and checks at excluded primes. The computational checks do not prove the infinite-range character estimates.
