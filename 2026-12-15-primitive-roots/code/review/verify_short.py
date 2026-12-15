"""Exact checks for Sun 4.3(ii) and 4.10. Standard library Python 3.9+."""

from itertools import product
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Run the verifier without -O or -OO.")


def primes(h):
    return [p for p in range(2, h + 1) if all(p % i for i in range(2, isqrt(p) + 1))]


def triangles(h):
    for z in range(1, h + 1):
        for x in range(1, z):
            y = isqrt(z * z - x * x)
            if x < y and x * x + y * y == z * z:
                yield (x, y, z)


def parameters(t):
    x, y, z = t
    assert x * x + y * y == z * z and x * y % 2 == 0
    return x * y // 2, x + y + z


def test_triangles():
    """Check the sign table, the small cases and the sharpness witnesses."""
    candidate = [(6, 8, 10), (5, 12, 13), (16, 30, 34), (9, 40, 41)]
    for signs in product((1, -1), repeat=3):

        def symbol(n):
            v = 1
            for q, sign in zip((2, 3, 5), signs):
                while n % q == 0:
                    n //= q
                    v *= sign
            assert n == 1
            return v

        a, b, c = signs
        i = 0 if a * b == 1 else 1 if a * b * c == 1 else 2 if b == 1 else 3
        assert all(symbol(u) == 1 for u in parameters(candidate[i]))
    print("All 8 sign cases pass.")
    for p in primes(41) + [199]:
        squares = {i * i % p for i in range(1, p)}
        best = next(
            (
                t
                for t in triangles(p - 1)
                if all(u % p in squares for u in parameters(t))
            ),
            None,
        )
        if p > 31:
            print("p", p, "first triangle", best)
            assert best and best[2] <= 41 and (p != 199 or best[2] == 41)
        elif p == 31:
            assert best is None
            print("p 31 has no solution.")


def test_roots():
    # The complete enumeration of group generators via repeated multiplication
    # verifies the base-prime cases independently of the lifting criterion.
    seen = 0
    lifts = 0
    for p in primes(101):
        if p <= 5:
            continue
        gens = set()
        for x in range(1, p):
            if len({pow(x, i, p) for i in range(p - 1)}) == p - 1:
                gens.add(x)
        for sign in (-1, 1):

            def f(y, m):
                return (y + sign * pow(y, -1, m)) % m

            pairs = [x for x in gens if f(x, p) in gens]
            assert bool(pairs) == (p not in ({13, 61} if sign < 0 else {7, 13}))
            for x in pairs:
                seen += 1
                accepted = 0
                for t in range(p):
                    y = x + t * p
                    good = all(pow(u, p - 1, p * p) != 1 for u in (y, f(y, p * p)))
                    if good:
                        accepted += 1
                        lifts += 1
                    if p <= 31:
                        for m in (p * p, p**3, p**4):
                            phi = m // p * (p - 1)
                            direct = all(
                                gcd(u, m) == 1
                                and pow(u, phi, m) == 1
                                and all(
                                    pow(u, phi // r, m) != 1
                                    for r in primes(p)
                                    if phi % r == 0
                                )
                                for u in (y, f(y, m))
                            )
                            assert direct == good
                assert p - 2 <= accepted <= p - 1
    assert (seen, lifts) == (355, 23715)
    print(
        seen,
        "base pairs and",
        lifts,
        "good lifts through p=101. Direct orders through p=31 and exponent 4.",
    )


if __name__ == "__main__":
    test_triangles()
    test_roots()
