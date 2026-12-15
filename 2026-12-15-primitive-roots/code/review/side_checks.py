"""Controls for the cubic-residue filter and the low-prime identities."""

import math

if not __debug__:
    raise RuntimeError("Run the verifier without -O or -OO.")


T = [
    (3, 4, 5),
    (5, 12, 13),
    (8, 15, 17),
    (7, 24, 25),
    (33, 56, 65),
    (16, 63, 65),
    (36, 77, 85),
]
# Three displayed identities give a noncube side product for small least noncubes.
for a, b, c in T:
    assert a * a + b * b == c * c
for p, exponents, r in [
    (2, (2, 0, 2, 2, 2, 1, 1), 3087564480000),
    (3, (1, 1, 0, 1, 0, 2, 0), 655200),
    (5, (2, 2, 2, 1, 2, 2, 1), 481660058880000),
]:
    assert math.prod(math.prod(t) ** e for t, e in zip(T, exponents)) == p * r**3
    print("Identity", p, "cube root of quotient", r)


def prime(p):
    return p >= 2 and all(p % q for q in range(2, math.isqrt(p) + 1))


qs = [q for q in range(5, 150) if prime(q)]
# Include positive controls at all wheel cutoffs, especially 29.
for p, t in [
    (293148241, 11),
    (662247769, 17),
    (1231211809, 23),
    (2434451881, 31),
    (9235936249, 37),
    (14510591857, 53),
]:
    assert p % 3 == 1 and prime(p)
    assert all(pow(q, (p - 1) // 3, p) == 1 for q in [2, 3] + [r for r in qs if r <= t])
    # Recover the norm coordinates without using the C++ lattice enumeration.
    pairs = []
    for b in range(1, math.isqrt(p // 243) + 1):
        a = math.isqrt(p - 243 * b * b)
        if a * a + 243 * b * b == p:
            pairs.append((a, b))
    assert len(pairs) == 1
    a, b = pairs[0]
    nr = []
    for q in qs:
        cubic = pow(q, (p - 1) // 3, p) == 1
        by_slope = any(
            ((z * z - 1) * 2 * a - z * (z - 3) * (z + 3) * 6 * b) % q == 0
            for z in range(q)
        )
        assert cubic == by_slope
        if not cubic:
            nr.append(q)
    assert nr and nr[0] > t
    print(p, "norm coordinates", a, b, "first noncube", nr[0])
