"""Exact sieve for the quarter bound. Run with Python 3.10+."""

from fractions import Fraction
from math import isqrt, prod
from pathlib import Path

END = 65536


def prime_factors(n):
    """Distinct factors in increasing order."""
    out = []
    d = 2
    while d*d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def sufficient(q):
    """Check each initial segment as the exact part of inclusion-exclusion."""
    m = q-1
    ps = prime_factors(m)
    phi = prod(Fraction(r-1, r) for r in ps) * m
    for k in range(1, len(ps)+1):
        theta = prod(Fraction(r-1, r) for r in ps[:k])
        # Twice the lower bound for either count, less phi/2, is L - R sqrt(q).
        left = theta*(m-2) - 2 - 2*(theta*m-phi) - phi/2
        right = 2*theta*(2**k-1)
        if left > 0 and left**2 > q*right**2:
            return True
    return False


def cases():
    """Enumerate all odd prime powers through the analytic cutoff."""
    for p in range(3, END+1, 2):
        if any(p % r == 0 for r in range(3, isqrt(p)+1, 2)):
            continue
        q = p
        while q <= END:
            if not sufficient(q):
                yield (q, p)
            q *= p


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use the default Python assertion settings.')
    assert prod([2, 3, 5, 7, 11, 13, 17]) > 16*4**7
    rows = sorted(cases())
    assert len(rows) == 73 and rows[-1][0] == 4621
    output = ''.join(f'{q} {p}\n' for q, p in rows)
    if output != Path(__file__).with_name('cases.txt').read_text():
        raise SystemExit('The case list differs from the exact inequalities.')
    print('73 prime powers require the finite test.')
