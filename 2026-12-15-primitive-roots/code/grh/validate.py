"""Finite checks for the common generator argument of Sun 4.1(ii)."""

from fractions import Fraction as F
from itertools import product
from math import comb, factorial, gcd, lcm, prod


def factors(n):
    """Yield distinct prime divisors in increasing order."""
    d = 2
    while d * d <= n:
        if n % d == 0:
            yield d
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        yield n


def order(g, modulus):
    """Find the multiplicative order by exhaustive multiplication."""
    assert gcd(g, modulus) == 1
    a = g % modulus
    o = 1
    while a != 1:
        a = a * g % modulus
        o += 1
    return o


def check_moments(P):
    """Check each subgroup index and the intersection over all failed tests."""
    Q = prod(p * p for p in P)
    phi = prod(p * (p - 1) for p in P)
    events = [(p, ell) for p in P for ell in factors(p * (p - 1))]
    tests = [
        set(pow(u, ell, p * p) for u in range(1, p * p) if u % p) for p, ell in events
    ]
    counts = [0] * (1 << len(events))
    for g in range(1, Q):
        if gcd(g, Q) != 1:
            continue
        m = sum(1 << i for i, (p, ell) in enumerate(events) if g % (p * p) in tests[i])
        counts[m] += 1
        assert (m == 0) == all(order(g, p * p) == p * (p - 1) for p in P)
    assert F(counts[0], phi) == prod(1 - F(1, ell) for p, ell in events)
    # Subset zeta transform. An entry now counts all supersets of its event mask.
    for i in range(len(events)):
        for t in range(len(counts)):
            if not t >> i & 1:
                counts[t] += counts[t ^ (1 << i)]
    for t, count in enumerate(counts):
        assert (
            count * prod(ell for i, (p, ell) in enumerate(events) if t >> i & 1) == phi
        )
    return phi, len(counts)


def minorant(ns, rs, nb):
    """Lower bound using block counts, truncation orders and large factors."""
    Us = [sum((-1) ** i * comb(n, i) for i in range(r + 1)) for n, r in zip(ns, rs)]
    gaps = [comb(n, r) for n, r in zip(ns, rs)]
    return (1 - nb) * prod(Us) - sum(
        d * prod(Us[:j] + Us[j + 1 :]) for j, d in enumerate(gaps)
    )


def main():
    if not __debug__:
        raise RuntimeError("Run the verifier without -O or -OO.")
    # Cross-modulus correlations at 2, 3, 5 and 7. All intersections checked exactly.
    configs = [
        (2, 3, 5, 7),
        (3, 7, 13),
        (2, 5, 11),
        (3, 13, 19),
        (5, 7, 11),
        (2, 3, 7, 13),
    ]
    res = [check_moments(p) for p in configs]
    print(
        sum(r[0] for r in res),
        "units,",
        sum(r[1] for r in res),
        "subgroup indices,",
        len(res),
        "tuples",
    )
    # Hit truncated branches, including nonzero upper tails.
    n_checks = 0
    for rs, ran in [
        ((2, 4, 6), range(12)),
        ((32, 34, 36), [0, 1, 32, 33, 34, 35, 36, 37, 50]),
    ]:
        for ns in product(ran, repeat=3):
            for nb in (0, 1, 2):
                assert minorant(ns, rs, nb) <= int(not any(ns) and nb == 0)
                n_checks += 1
    assert n_checks == 7371
    print(n_checks, "pointwise minorant checks")
    # Explicit counterexamples to weaker tests.
    assert order(17, 3) == 2 and order(17, 9) == 2
    assert order(2, 21) == lcm(2, 6) and order(2, 7) == 3
    assert max(order(g, 8) for g in (1, 3, 5, 7)) == 2
    assert F(sum(pow(g, 2, 9) == 1 for g in range(1, 9) if g % 3), 6) == F(1, 3)
    print(
        "controls hit: mod 3 vs mod 9, maximal order vs common generator, noncyclic mod 8"
    )
    # Lifting to p^5.
    for p in (3, 5, 7, 11, 13, 17):
        for g in range(1, p * p):
            if g % p and order(g, p * p) == p * (p - 1):
                assert (
                    pow(g, (p - 1) * p**3, p**5) != 1
                    and pow(g, (p - 1) * p**4, p**5) == 1
                )
    # Normalization and smallest log parameters.
    assert 140 * F(factorial(3) ** 2, factorial(7)) == 1
    # Bound e by 3, so the tail comparison is rational.
    assert 3**8 * F(3, 8) ** 32 / (1 - F(3, 8) ** 2) < F(1, 100)
    print("lifting mod p^5, weight integral and factorial tail OK")


if __name__ == "__main__":
    main()
