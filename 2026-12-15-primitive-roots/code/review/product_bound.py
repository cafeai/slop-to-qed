"""Exact triangle identities and supplementary cutoffs for Sun 4.2(ii)."""

from fractions import Fraction as F
from math import factorial, prod

if not __debug__:
    raise RuntimeError("Run the verifier without -O or -OO.")

# Raise the seven products to the powers in each row and extract an exact cube.
triples = [
    (3, 4, 5),
    (5, 12, 13),
    (8, 15, 17),
    (7, 24, 25),
    (33, 56, 65),
    (16, 63, 65),
    (36, 77, 85),
]
assert all(x * x + y * y == z * z for x, y, z in triples)
for q, row in zip(
    (2, 3, 5), [(2, 0, 2, 2, 2, 1, 1), (1, 1, 0, 1, 0, 2, 0), (2, 2, 2, 1, 2, 2, 1)]
):
    v = prod(prod(t) ** e for t, e in zip(triples, row))
    a, b = 0, v + 1
    while b - a > 1:
        m = (a + b) // 2
        if q * m**3 <= v:
            a = m
        else:
            b = m
    assert q * a**3 == v
    print("factor", q, "cube root of quotient", a)
ps = [
    2,
    3,
    5,
    7,
    11,
    13,
    17,
    19,
    23,
    29,
    31,
    37,
    41,
    43,
    47,
    53,
    59,
    61,
    67,
    71,
    73,
    79,
]


def check(lo, hi, r, core, logbound):
    """Bound the normalized character mass when 3 does not divide p−1."""
    assert prod(ps[: r + 1]) >= hi
    other = [q for q in ps if q != 3]
    delta = 1 - sum(F(1, q) for q in other[core:r])
    assert delta > 0
    W = 2**core * (2 + (r - core - 1) / delta) - 1
    L = F(logbound)
    assert sum(L**i / factorial(i) for i in range(120)) > lo
    assert lo > 5 * (F(8, 5) * L * W) ** 2
    print(lo, hi, "core", core, "r", r, "W", float(W))


# The three ranges use the ordinary triangle (3,4,5), so h=5.
check(10**8, 10**9, 9, 2, 19)
check(10**9, 10**14, 12, 2, 21)
check(10**14, 10**23, 17, 3, 33)
assert prod(ps[:20]) > 16**20 and 16**19 < 10**23
# For the cube case use h ≤ ((log p)^4 + 25) / 2 at the two left endpoints.
lo = 4 * 10**12
assert prod(ps[:12]) > lo
assert sum(F(30) ** i / factorial(i) for i in range(100)) > 7 * 10**12
assert lo > 10000 * F(30**4 + 25, 2)
assert lo > (F(8, 5) * 63 * 30) ** 2 * F(30**4 + 25, 2)
assert 7 * 10**12 > (F(8, 5) * 78 * 30) ** 2 * F(30**4 + 25, 2)
print("PASS")
