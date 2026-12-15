# Findings and responses

**15 December 2026 · cafeai**

## Positivity and the slope argument

A congruence need not lift to the required integer equality. For instance, $(2,2,6)$ solves the equation modulo 7 with signs $(+,+,-)$, yet the only integer triangle below 7 up to leg order is $(3,4,5)$, with opposite signs on its legs. Taking absolute values of signed legs can reverse a Legendre symbol when $p\equiv3\pmod4$. The paper constructs positive parameters in the required order before evaluating any signs.

The products used in the second moment have even homogeneous degree. Distinct supports differ in at least one finite root even when the two products behave differently at infinity. Two quadratics sharing one root after reduction would not suffice to identify their supports. Both roots must coincide because no linear factor can meet a quadratic. The bounds on coefficient minors ensure that proportionality would then already hold over the rationals.

## Numerical margin

For the full family of 69,328 candidate matrices, the same-support contribution alone is approximately $0.00047305$. This exceeds the limiting lift fraction $3/(650\pi^2)$, approximately $0.00046764$. It would give no positive lower bound by the proposed second-moment argument.

Capping the number of occurrences of each support at five retains 40,910 matrices. The same-support contribution becomes $452424/40910^2$, approximately $0.00027033$. The full upper bound including the distinct-support terms is less than $0.000440$ at the cutoff and decreases thereafter. The certified lift fraction exceeds $0.000465$. The [two enumerations](../code/README.md) agree on every selected matrix, including order. There is no optimality claim for this family.

## Two different height limits

An initial witness search restricted to the filtering triangles failed at $p=2{,}871{,}842{,}842{,}801$. At that prime the least quadratic nonresidue is 149. The parameters $(75,74)$ give a triangle with unequal leg signs and hypotenuse 11,101. The filter deliberately stops at 10,000. The final direct witness search uses its own bound of 1,000,000 on the unscaled hypotenuse and checks the true size after scaling. Exhausting that search without a required sign would abort the calculation.

For primes exceeding $10^8$ the three-orbit filter leaves 293 assignments on 35 primes. Of these, 292 miss the orbit of equal leg signs opposite the hypotenuse and two miss the unequal-leg orbit. One assignment misses both. The two independent prime searches agree on all 32 prefix counts, with 130 surviving primes congruent to 1 modulo 4 and 222 congruent to 3 modulo 4. See [independent checks](../code/independent/README.md).

## Removing common factors

For primitive triangles the new family makes $r$ odd, so $\gcd(r,s)$ is odd. Dividing the parameters by their greatest common divisor preserves parity. The extra division of the sides by 2 in the odd–odd case can reverse all signs. Section 6 adjusts the target separately for each matrix. The support argument uses the new coefficient bounds, and the Gaussian ratio estimate first sums over $h\le\sqrt5 K$ before extending the harmonic sum to $3K$.
