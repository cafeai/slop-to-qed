"""Check signed equalities for all upper powers <= 10^8 and exact exponent margins."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Run the verifier without -O or -OO.")


def margins():
    # The decimal exponents in the proof are checked as exact fractions.
    d = F(1, 1000)
    assert d + (1 + d) / 42 <= F(".025")
    assert 2 * d + F(1, 42) <= F(".026")
    R = (1 - F(".025") - F(".026")) / 2
    assert R == F(".4745")
    assert R - 2 * F(".01") == F(".4545")
    assert 3 * F(".4545") > 1 + F(".041") + d
    assert R - F(".01") - F(".0001") == F(".4644") > F(1, 3)
    assert R - F(".0003") - F(".0001") >= F(".47")
    assert F(41, 42) - F(1, 2) - 2 * d - F(".000106") > F(".47")
    assert 1 + d - F(".47") - F(".41") == F(".121")
    assert 1 + d - F(".47") + F(".06") == F(".591")
    assert F(".591") * F(3, 2) < F(".999")
    assert F(".41") / 2 > F(".121") + d


def reduced(x, m, r):
    """Absorb the gcd of both exponents into the base."""
    h = gcd(m, r)
    return x**h, m // h, r // h


def check(a, b):
    """Check the common-prime decomposition and the elimination of A."""
    x, m, r, s = a
    y, n, q, t = b
    if x**r == y**q:
        if s == t:
            assert x**m == y**n
            return "coincident"
        assert {x ** (m - r), y ** (n - q)} == {2, 4}
        return "common lower"
    if m == 2 * r and n == 2 * q:
        assert t == -s and y**q == x**r + s
        return "doubled"
    x, m, r = reduced(x, m, r)
    y, n, q = reduced(y, n, q)
    assert m != n and x**m + s * x**r == y**n + t * y**q
    h = gcd(r, q)
    C = 1
    for i in range(2, gcd(x, y) + 1):
        if (
            x % i == 0
            and y % i == 0
            and x % (i ** (q // h)) == y % (i ** (r // h)) == 0
        ):
            C = i
    A = x // C ** (q // h)
    B = y // C ** (r // h)
    assert gcd(A, B) == gcd(A * B, C) == 1
    u = (m - r) * q // h
    v = (n - q) * r // h
    X = A**r
    Y = B**q
    U = A**m * C**u
    V = B**n * C**v
    D = (x ** (m - r) + s) // Y
    assert X != Y and U + s * X == V + t * Y
    assert A ** (m - r) * C**u + s == D * Y and B ** (n - q) * C**v + t == D * X
    assert 2 * X * Y * D <= 3 * min(U, V) and max(U, V) <= 2 * X * Y * D
    assert C ** (u + v) <= 4 * D**2 * X * Y
    delta = (-t) ** u * A ** ((m - r) * v) - (-s) ** v * B ** ((n - q) * u)
    assert delta and delta % D == 0
    if m == 2:
        assert D**2 * B**q - B ** (n - q) * C**n == t * C**q + s * D
        assert gcd(4 * y**n, 4 * t * y**q + 1) == 1
    return "minus" if s == t == -1 else "plus" if s == t == 1 else "mixed"


def main():
    margins()
    bound = 10**8
    vals = defaultdict(list)
    for x in range(2, isqrt(bound) + 1):
        m = 2
        while x**m <= bound:
            for r in range(1, m):
                for s in [-1, 1]:
                    vals[x**m + s * x**r].append((x, m, r, s))
            m += 1
    counts = Counter()
    sample = {}
    # Check both orientations of each collision, including the exceptional families.
    for value, rows in vals.items():
        for a, b in combinations(rows, 2):
            result = check(a, b)
            inverse = check(b, a)
            assert inverse == result
            counts[result] += 1
            sample.setdefault(result, (value, a, b))
    for k in ["coincident", "common lower", "doubled", "minus", "plus", "mixed"]:
        assert counts[k] > 0
        print(k, counts[k], sample[k])
    assert [counts[k] for k in ("minus", "plus", "mixed")] == [15, 9, 18]
    print(
        "checked",
        sum(map(len, vals.values())),
        "labelled expressions,",
        sum(counts.values()),
        "unordered equalities",
    )


if __name__ == "__main__":
    main()
