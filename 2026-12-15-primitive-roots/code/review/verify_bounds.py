"""Rational checks for all analytic cutoffs in Sun 4.3(i)."""

from fractions import Fraction as F
from math import factorial, isqrt, prod

if not __debug__:
    raise RuntimeError("Run the verifier without -O or -OO.")


odd = [p for p in range(3, 101, 2) if all(p % q for q in range(2, isqrt(p) + 1))]


def ok_log_upper(x, bound):
    # The first 151 terms of exp(bound) suffice to show log x < bound.
    return sum(bound**i / factorial(i) for i in range(151)) > x


def omega_bound(hi, R):
    """Rule out R+1 odd prime factors by the smallest possible product."""
    return 2 * prod(odd[: R + 1]) >= hi


def upper_W(R, core):
    """Use the smallest odd primes to maximize the cost of the tail sieve."""
    assert R > core
    delta = 1 - sum(F(1, q) for q in odd[core:R])
    assert delta > 0
    return 2**core * (2 + (R - core - 1) / delta) - 1


# e < 2.72 follows by bounding the tail from 5! onward geometrically.
assert sum(F(1, factorial(i)) for i in range(5)) + F(1, 120) * F(6, 5) < F(272, 100)
assert F(272, 100) ** 18 < 10**8
# In (4) of McGown et al., log x <= log p.
# For large x simplify by increasing the requirement to x >= 10000.
c = F(2, 3) * (1 + F(2, 100) + F(3, 100**3)) * (1 + F(5, 54)) + F(1, 100) * (
    1 + F(2, 18)
)
assert c < F(79, 100)
assert (F(1, 10) + F(6, 100)) / 18 + 2 * F(79, 100) < F(8, 5)

# [lo, hi), nonresidue cutoff, max odd factors, W upper, log lo upper in hundredths.
rows = [
    (10**8, 2 * 10**8, 11, 7, 30, 1843),
    (2 * 10**8, 5 * 10**8, 11, 8, 39, 1912),
    (5 * 10**8, 10**9, 17, 8, 39, 2004),
    (10**9, 2 * 10**9, 23, 8, 39, 2073),
    (2 * 10**9, 5 * 10**9, 31, 8, 39, 2142),
    (5 * 10**9, 10**10, 37, 9, 50, 2234),
    (10**10, 2 * 10**10, 53, 9, 50, 2303),
    (2 * 10**10, 5 * 10**10, 73, 9, 50, 2372),
    (5 * 10**10, 10**11, 113, 9, 50, 2464),
    (10**11, 2 * 10**11, 149, 9, 50, 2533),
    (2 * 10**11, 7 * 10**12, 149, 10, 63, 2603),
    (7 * 10**12, 10**14, 149, 11, 78, 2958),
]
prev = 10**8
for lo, hi, t, R, W, L100 in rows:
    assert prev == lo
    prev = hi
    assert omega_bound(hi, R)
    assert upper_W(R, 1) <= W
    L = F(L100, 100)
    assert ok_log_upper(lo, L)
    assert lo >= 10000 * t * t
    assert lo > (F(8, 5) * W * t * L) ** 2
    print(lo, hi, t, R, W, L100, "pass")
assert prev == 10**14
assert omega_bound(10**23, 16)
print("W for R=16, core 2", float(upper_W(16, 2)))
assert upper_W(16, 2) < 163
L = F(3224, 100)
assert ok_log_upper(10**14, L)
assert 10**14 > (F(8, 5) * 163 * L**3) ** 2
assert 10**14 > 10000 * L**4
L = F(53)
assert ok_log_upper(10**23, L)
assert 10**23 > (F(8, 5) * L**3) ** 4
assert 16**19 < 10**23
assert 2 * prod(odd[:19]) > 16**20
print("Both infinite-tail checks pass.")
