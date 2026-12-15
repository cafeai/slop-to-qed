"""All-nonresidue Pythagorean triples for primes above 50 (Sun, OEIS A260911)."""

from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Run the verifier without -O or -OO.")


def primes(bound):
    return [
        p for p in range(2, bound + 1) if all(p % d for d in range(2, isqrt(p) + 1))
    ]


def triples(bound):
    for m in range(2, isqrt(bound) + 1):
        for n in range(1, m):
            if m * m + n * n <= bound and gcd(m, n) == 1 and (m + n) % 2:
                yield (m * m - n * n, 2 * m * n, m * m + n * n)


P = primes(41)


def mask(x):
    """Encode odd valuations at the first 13 primes if the remaining part is square."""
    out = 0
    for i, p in enumerate(P):
        while x % p == 0:
            out ^= 1 << i
            x //= p
    return out if isqrt(x) ** 2 == x else None


catalogue = []
for t in sorted(triples(533), key=lambda v: v[2]):
    v = [mask(u) for u in t]
    if None not in v:
        catalogue.append((v, t))

# Bit i equals one precisely when the sign assigned to prime i is negative.
minus = mono = 0
for s in range(2 ** len(P)):

    def color(v):
        return (s & v).bit_count() % 2

    options = [
        (t[2], color(c))
        for (a, b, c), t in catalogue
        if color(a) == color(b) == color(c)
    ]
    if not options:
        raise AssertionError(s)
    mono = max(mono, min(h for h, _ in options))
    if s & 7:
        q = next(p for i, p in enumerate(P) if s >> i & 1)
        minus = max(minus, min(h * (1 if bit else q) for h, bit in options))
print(
    "Assignments",
    2 ** len(P),
    "monochromatic bound",
    mono,
    "all-nonresidue bound when the least nonresidue is at most 5",
    minus,
)
assert (mono, minus) == (533, 1599)

# A common scale preserves equality of the signs. The least useful scale
# for a monochromatic primitive triple is either 1 or the least nonresidue.
ts = sorted(triples(2665), key=lambda t: t[2])
examples = []
for p in primes(2665):
    if p <= 50:
        continue
    squares = {x * x % p for x in range(1, p)}
    n = next(y for y in range(1, p) if y not in squares)
    assert n * (n - 1) < p
    minimum = p
    for a, b, c in ts:
        if c >= minimum:
            break
        if (a in squares) == (b in squares) == (c in squares):
            k = n if c in squares else 1
            if k * c < minimum:
                assert (k * a) ** 2 + (k * b) ** 2 == (k * c) ** 2
                assert all(0 < k * x < p and k * x not in squares for x in (a, b, c))
                minimum = k * c
    assert minimum < p and minimum <= max(1599, 5 * n)
    examples.append((minimum, p))
assert len(examples) == 371 and max(examples) == (195, 641)
print("Primes tested for 50 < p <= 2665", len(examples))
print("Largest least hypotenuse and an attaining prime", max(examples))
