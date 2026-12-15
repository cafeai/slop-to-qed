"""Exact rational sign certificate for three-dimensional shell with six frequencies.
All trig arguments are positive and at most 12. Taylor through degree 80
with Lagrange remainder gives a pointwise rigorous enclosure. Uniform signs
of sine on an interval use its 1-Lipschitz property.
"""

from fractions import Fraction as F
from itertools import combinations
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError("Run the verifier without -O or -OO.")


def trig(t, odd):
    """Return the sine (odd) or cosine (even) truncation, exactly."""
    assert 0 <= t <= 12
    return sum((-1) ** (k // 2) * t**k / factorial(k) for k in range(int(odd), 81, 2))


def G(t):
    """Approximate sin(t) − t cos(t), with error at most (1+t) eps."""
    return trig(t, True) - t * trig(t, False)


eps = F(12**81, factorial(81))


def sine_sign(lo, h, s):
    """Enclose sine on [lo,h] by a Taylor bound at its midpoint."""
    mid = (lo + h) / 2
    assert s * trig(mid, True) > eps + (h - lo) / 2


def certify(a, t, s, err=0):
    # G'(t)=t sin(t), so variation in the difference is at most 24 err.
    assert 0 < a < 1 and 0 <= t - err <= t + err <= 12
    val = G(t) - G(a * t)
    assert s * val > 26 * eps + 24 * err + F(1, 10)
    print(
        "a",
        a,
        "x near",
        float(t),
        "F approximately",
        round(float(val), 7),
        "certified sign",
        s,
    )


L, H = F(9, 20), F(1, 2)
X, Y = F(79, 10), F(81, 10)
b = F(isqrt(2 * 10**40), 10**20)
e = F(1, 10**20)
assert b * b < 2 < (b + e) ** 2
# F(a,x)=G(x)-G(ax). Increasing in a,x throughout first rectangle.
sine_sign(X, Y, 1)
sine_sign(L * X, H * Y, -1)
certify(H, X, -1)
certify(L, Y, 1)
certify(L, F(8), -1)
certify(H, F(8), 1)
# => unique continuous x(a) between X and Y with x(L)>8>x(H).
# Prove that F(a,√2 x) decreases in x throughout the rectangle.
# The derivative is 2x[sin(√2 x)−a² sin(a √2 x)].
mid = b * 8
assert trig(mid, True) + eps + b / 10 + Y * e < -(H**2)
certify(L, mid, -1, 8 * e)
certify(H, mid, 1, 8 * e)
# The intermediate value theorem gives a simultaneous root.
# The six weight-two vectors in four coordinates lie in a 3D affine hyperplane.
pts = [tuple(int(i in p) for i in range(4)) for p in combinations(range(4), 2)]
assert len(pts) == 6 and {sum(p) for p in pts} == {2}
assert {sum((x - y) ** 2 for x, y in zip(p, q)) for p, q in combinations(pts, 2)} == {
    2,
    4,
}
print("PASS: two simultaneous zeros for some ratio in (9/20,1/2).")
