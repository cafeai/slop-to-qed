"""Finite controls for Fibonacci square classes and character orthogonality."""

import runpy
from math import gcd, prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run the verifier without -O or -OO.")

factors = runpy.run_path(str(Path(__file__).with_name("validate.py")))["factors"]

fib = [0, 1]
for i in range(2, 49):
    fib.append(fib[-1] + fib[-2])
# Each set of primes is a parity vector. Eliminate the largest pivot over F₂.
pivots = {}
seen = set()
simple = []
for i, m in enumerate(fib[1:], 1):
    v = set()
    for p in factors(m):
        s = 0
        while not m % p:
            m //= p
            s += 1
        if s % 2 == 1:
            v.add(p)
        if s == 1 and p not in seen:
            simple.append(i)
        seen.add(p)
    while v and max(v) in pivots:
        v ^= pivots[max(v)]
    if v:
        pivots[max(v)] = v
    if i in (3, 6, 12, 24, 48):
        print(
            "N",
            i,
            "rank",
            len(pivots),
            "indices with a simple first prime",
            len(set(simple)),
        )
    assert len(pivots) >= len(set(simple))
assert len(pivots) == 44
assert fib[3] * fib[6] == 4**2 and fib[12] == 12**2


# All unit classes tested by the quadratic reciprocity formula for small primes.
def jacobi(a, n):
    """Jacobi symbol with odd positive denominator, via quadratic reciprocity."""
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        if a % 4 == n % 4 == 3:
            r = -r
        a, n = n % a, a
    return r if n == 1 else 0


for n in (8, 10):
    prime_support = set(p for t in fib[1 : n + 1] for p in factors(t))
    q = 8 * prod(prime_support - {2})
    patterns = {}
    for a in range(1, q, 2):
        if gcd(a, q) == 1:
            signs = tuple(jacobi(t, a) for t in fib[1 : n + 1])
            patterns[signs] = patterns.get(signs, 0) + 1
            if a > 2 and a < 20000 and list(factors(a)) == [a]:
                assert all(
                    pow(t, (a - 1) // 2, a) == s % a
                    for t, s in zip(fib[1 : n + 1], signs)
                )
    assert len(patterns) == 2 ** (n - 3) and len(set(patterns.values())) == 1
    print(
        len(patterns),
        "equally frequent sign patterns over",
        sum(patterns.values()),
        "unit classes modulo",
        q,
    )
