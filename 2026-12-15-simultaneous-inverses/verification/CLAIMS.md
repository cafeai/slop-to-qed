# Claim register

[The manuscript](../manuscript/2026-12-15-simultaneous-inverses.pdf) asks for a single element for both signs. A separate witness for each sign would give a weaker conclusion.

| Result | How to check it | What could refute it |
|---|---|---|
| Theorem 1.1, large odd fields | Lemma 2.1 and Proposition 2.2 give a positive count above a cutoff depending on the prime divisors of $q-1$. | A nontrivial character term that becomes principal, or failure of the indicator inequality |
| Theorem 1.1, remaining odd fields | Section 3, [integer bounds](../code/bounds.py), [traversal](../code/sieve.hpp), [prime table](../code/primes.csv) and [extension certificates](../code/extension.csv) | A missing support, an unchecked modulus or a witness of insufficient order |
| Theorem 1.1, even fields | In characteristic two the signs coincide. Apply [Corollary 2(i)](https://arxiv.org/pdf/1711.06392#page=3) and check orders 2 and 4 directly. | A failure of the one-sign statement in a field of characteristic two larger than four |
| Corollary 1.2 | Section 4 uses first derivatives modulo $p^2$ and a valuation induction. | A vanishing derivative at an admissible residue or a failure to gain one valuation per power |

The claim concerns 24 excluded **field sizes** and 14 excluded **odd primes** for the ring statement. The arithmetic checks are part of the field proof. The argument uses no conjectural input. No end-to-end formalization of this classification is asserted.
