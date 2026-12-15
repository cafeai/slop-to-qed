# Mathematical checks and remaining limits

## Bounds and exceptional patterns

**Unbounded exponents.** The reduction controls a height after common factors are cancelled. When the residual base $B$ is one, bounding $W$ does not directly give $n\le\log_2 W$. Instead $A,C\ge2$ and the auxiliary exponents satisfy $q\le mu$ and $n-q\le v$, giving $n\le(1+\log_2 W)\log_2 W$.

**Asymmetric case.** At $m=2$ one has $u=q$, $v=n-q$ and $C^q\le W^{0.06}$. Completing the square gives $y^q\ge W^{0.47}$. In the final elimination the right side has magnitude at most $W^{0.122}$, while the left is divisible by an integer at least $W^{0.205}$. Both sides must vanish.

**Degenerate marks.** A shared nonzero critical value would invalidate the separate divisions in §3. The degree reduction and the critical-value modulus test exclude it. The two polynomial divisibilities preserve prime support even when several factors vanish at the same prime, after clearing the fixed denominators. [Example 3.4](../code/certificate_check.py) checks the degree-43 example at $(x,y)=(4,2)$ by exact coefficient arithmetic.

## Finite comparison

The [stream merge](../code/collision_scan.cpp) retains the touching endpoints when the leading exponent is two. The [interval sweep](../code/interval_scan.cpp) independently tests overlapping intervals and applies a necessary congruence in both directions. They agree on all [42 labelled rows](../code/collisions.csv) outside the families in both ranges. The larger range contained 295,064,590 expressions and 1,586,081 unordered equalities.

A direct recount checks the order of the identifications. Both positive values of $c$ from a single equality must be considered. For example, $35=8+27=32+3$ is a different right-hand side from 5. The latter has four solutions for bases 2 and 3. Removing a triple with higher multiplicity does not exclude its companion value.

The 75 unordered triples give 69 after six higher-multiplicity cases are removed. Taking least roots of the bases then yields [58 image labels](../code/classes.csv). The triple $(3,16,13)$ has two representations, whereas its label $(2,3,13)$ has three. Reversing the order of the operations changes the count. The [additional comparison](../code/compare14.py) gives 25 groups, of which 14 meet the published representatives and 11 meet higher-multiplicity cases.

No global completeness assertion for the 14 representatives is made.
