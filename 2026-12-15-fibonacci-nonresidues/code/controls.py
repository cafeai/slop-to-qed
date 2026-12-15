"""Exact small controls for the arithmetic in the Fibonacci / Lucas manuscript.

Run with CPython 3.11+ and assertions enabled. No external packages are used.
Finite controls check algebraic identities, not estimates or limiting laws.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, prod


def factors(n):
    """Prime exponents of a positive integer, by trial division."""
    assert n >= 1
    result = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            result[d] = result.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        result[n] = 1
    return result


def primes_through(n):
    return [p for p in range(2, n + 1) if all(p % j for j in range(2, isqrt(p) + 1))]


def lucas(u, v, n, modulus=None):
    """First-kind terms from index zero through n, optionally reduced."""
    seq = [0, 1]
    while len(seq) <= n:
        t = u * seq[-1] - v * seq[-2]
        seq.append(t % modulus if modulus else t)
    return seq


def compatible_signs(seq):
    """Compute the F_2 span of columns of the valuation parity matrix."""
    columns = defaultdict(int)
    for i, a in enumerate(seq):
        assert a > 0
        for p, power in factors(a).items():
            if power % 2 == 1:
                columns[p] |= 1 << i
    span = {0}
    for vector in columns.values():
        span |= {pattern ^ vector for pattern in span}
    return span


def prime_signs(seq, bound):
    """Direct Euler test, bit one means negative. Exclude divisors of the modulus."""
    out = set()
    for p in primes_through(bound):
        if p == 2 or any(a % p == 0 for a in seq):
            continue
        residues = [pow(a, (p - 1) // 2, p) for a in seq]
        assert set(residues) <= {1, p - 1}
        out.add(sum(1 << i for i, value in enumerate(residues) if value == p - 1))
    return out


def check_patterns():
    fib = lucas(1, -1, 25)
    # These dependencies prevent unrestricted sign patterns for the first 12 terms.
    assert fib[3] * fib[6] == 4**2 and fib[12] == 12**2
    odd_prime_fib = [fib[q] for q in primes_through(19) if q > 2]
    mersenne = [2**q - 1 for q in primes_through(17)]
    for seq in (odd_prime_fib, mersenne):
        assert all(gcd(a, b) == 1 for a, b in combinations(seq, 2))
        assert all(isqrt(a) ** 2 != a for a in seq)
    for name, seq, rank in (
        ("Fibonacci prefix", fib[1:13], 8),
        ("odd prime Fibonacci indices", odd_prime_fib, 7),
        ("Mersenne prime indices", mersenne, 7),
    ):
        permitted = compatible_signs(seq)
        assert len(permitted) == 2**rank
        # Realizing all small patterns gives a positive control, not a bound on C_*.
        assert prime_signs(seq, 50_000) == permitted
        print(f"{name}: {len(permitted)} compatible patterns, all attained by 50000")


def layer(n):
    """Return the removed part s and rough complement d of Section 5."""
    powers = factors(n)
    r = prod(Fraction(q, q - 1) for q in powers)
    s = 1
    for q in sorted(powers):
        if r <= 2:
            break
        r *= Fraction(q - 1, q)
        s *= q**powers[q]
    return s, n // s


def check_layers(u, v, d_max=24, limit=10_000):
    """Apply the transfer test to every suitable d <= 24, including good n.

    We never assume a numerical value for the unspecified d_0 in Lemma 5.1.
    Instead we find the required prime at d by direct factorization.
    """
    terms = lucas(u, v, d_max)
    excluded = 2 * v * (u * u - 4 * v)
    witness = {}
    appeared = set()
    for d in range(1, d_max + 1):
        valuations = factors(abs(terms[d]))
        for ell, exponent in valuations.items():
            if exponent == 1 and ell not in appeared and excluded % ell:
                witness[d] = ell
                break
        appeared.update(valuations)
    layers = defaultdict(list)
    for n in range(2, limit + 1):
        s, d = layer(n)
        if s == 1 or d not in witness:
            continue
        P = max(factors(s))
        assert d > P and gcd(s, d) == 1 and min(factors(d)) > P
        ratio = prod(Fraction(q, q - 1) for q in factors(d))
        assert 2 * Fraction(P - 1, P) < ratio <= 2
        ell = witness[d]
        assert ell >= 2 * d - 1 and s % ell != 0
        layers[s].append((n, ell))
    residues = {ell: lucas(u, v, limit, ell**2) for ell in set(witness.values())}
    for s, rows in layers.items():
        for i, (n, ell) in enumerate(rows):
            d = n // s
            expected = s * pow(-v * terms[d - 1], s - 1, ell**2) * terms[d]
            observed = residues[ell][n]
            assert observed == expected % (ell**2)
            assert observed % ell == 0 and observed != 0
            assert all(residues[ell][m] % ell != 0 for m, _ in rows[:i])
    assert len(layers) > 1 and max(map(len, layers.values())) > 1
    print(f"(u,v)=({u},{v}): {len(layers)} layers, {sum(map(len, layers.values()))} pivots")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_patterns()
    for parameters in ((1, -1), (3, 2), (1, 2), (-1, -1)):
        check_layers(*parameters)
