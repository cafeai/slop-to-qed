# Scope and method

Theorem 1.1 gives lower bounds for the smaller of two sign counts as a fraction of the number of generators. It includes an exact list of the fields where one sign can be absent, the largest universal lower bound outside those fields and the two transitions to the quarter bound.

1. Invert the argument to handle degree one, then scale to monic quadratics. Scaling can exchange the two signs.
2. In Lemma 2.1, impose only an initial segment of the prime divisors of q−1 in the character expansion. Delete the exact number of remaining nongenerators. This gives several valid lower bounds for each q.
3. The full expansion suffices in the infinite tail. The partial expansions leave 73 cases at or below 65,536. The calculation uses strict inequalities and exact rational arithmetic.
4. The [direct count](code/count.cpp) and the [independent algorithm](code/independent/README.md) give the same minimum in all these fields. The first uses dilations which preserve the generator set. The second enumerates all monic polynomials by completing the square.

This argument uses the classical Weil bound and no unproved hypothesis. The proof includes explicit computational cases. There is no corresponding Lean proof. See the [computational instructions](code/README.md) and [source notes](verification/SOURCES.md).
