"""Independent direct powers. Verify the small excluded primes without characters."""

from math import isqrt

if not __debug__:
    raise RuntimeError("Run the verifier without -O or -OO.")


def primitive(p):
    """Find generators by their first return time, independent of factorization."""

    def trial(x):
        v = 1
        for i in range(1, p):
            v = v * x % p
            if v == 1:
                return i == p - 1
        raise ArithmeticError((p, x))

    return {v for v in range(1, p) if trial(v)}


def solve(p):
    """Check integer right triangles and both reciprocal maps below p."""
    G = primitive(p)
    T = []
    for x in range(1, p):
        for y in range(x + 1, p):
            z = isqrt(x * x + y * y)
            if z < p and z * z == x * x + y * y:
                T.append((x, y, z))
    prods = [v for v in T if v[0] * v[1] * v[2] % p in G]
    areas = [v for v in T if v[0] * v[1] // 2 % p in G]
    plus = [x for x in G if (x + pow(x, -1, p)) % p in G]
    minus = [x for x in G if (x - pow(x, -1, p)) % p in G]
    return list(map(bool, (prods, areas, plus, minus)))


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
    83,
    89,
    97,
]
assert ps == [n for n in range(2, 100) if all(n % d for d in range(2, isqrt(n) + 1))]
tab = {p: solve(p) for p in ps}
# Exact exceptional primes below 100 for both triangle and reciprocal tests.
exceptions = (
    ("4.2(ii)", {2, 3, 5, 7, 13, 31}),
    ("4.3(i)", {2, 3, 5, 7}),
    ("4.10(i)", {2, 3, 5, 7, 13}),
    ("4.10(ii)", {2, 3, 5, 13, 61}),
)
for i, (title, expected) in enumerate(exceptions):
    missing = [p for p in ps if not tab[p][i]]
    print(title, "no witness below 100 at primes", missing)
    assert set(missing) == expected
