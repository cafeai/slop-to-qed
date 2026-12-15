# Checks and limitations

**The two signs cannot be treated independently.** In the field of 17 elements each sign separately admits a primitive generator. Direct enumeration gives none in their intersection. The computation checks both orders on one argument.

**Coverage depends on the support.** The cutoff decreases weakly when a support entry grows. The traversal tests the smallest completion at each step. A search restricted to small consecutive integers would not establish the result. The prime list includes the primes below 20 million and the program asserts that the recursion never runs out of entries.

**Probable primes.** A failed strong test eliminates a composite. Every acceptance requires an element of order $q-1$, which itself proves primality. A large surviving integer without a witness aborts the search. Small failures are checked by trial division and exhaustive enumeration. Removing the quadratic filter for the first six support sizes gave the same counts. Direct enumeration up to 20,000 recovered the fourteen odd prime exceptions.

**Extensions.** A separate implementation checks all 2,466 entries with polynomial arithmetic, including every generator in each of the eight negative cases. This checks the recorded fields independently. Both searches share the support traversal, whose completeness depends on the proof in Section 3.

**Limits.** The quick command checks certificates and reported examples. An independent reproduction of the entire prime search requires the [full command](../code/README.md). The manuscript and code are open to correction.
