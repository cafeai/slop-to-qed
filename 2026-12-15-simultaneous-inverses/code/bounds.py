"""Exact cutoff comparisons for 15 or more distinct prime divisors.

For the short range, compare the rationally optimized cutoff with the
primorial. For the infinite tail compare the full character expansion
with the primorial at 100 and bound the growth factor by 64.
"""
from fractions import Fraction
from math import ceil, isqrt, prod


def prime(q):
    return q > 1 and all(q % d for d in range(2, isqrt(q)+1))


PRIMES = [q for q in range(2, 600) if prime(q)]


def cutoff(r):
    """Worst case for r factors, using the r smallest primes."""
    tests = [q for q in PRIMES[:r] for _ in range(3)]
    mass = 2**(3*r)
    delta = Fraction(1)
    for j in reversed(range(3*r)):
        delta -= Fraction(1, tests[j])
        if delta <= 0:
            break
        mass = min(mass, 2**j * (2 + (3*r-j-1)/delta))
    return (4*mass+1)**2


def rounded_cutoff(r):
    """Recompute the monotone integer majorant using exact rational quotients."""
    tests = [q for q in PRIMES[:r] for _ in range(3)]
    scale = 10**7
    costs = [2**(3*r)]
    for j in range(3*r):
        tail = sum(ceil(Fraction(scale, q)) for q in tests[j:])
        if tail < scale:
            delta = Fraction(scale - tail, scale)
            costs.append(ceil(2**j * (2 + (3*r - j - 1)/delta)))
    return (4*min(costs)+1)**2


def main():
    maximum, row = max((rounded_cutoff(r), r) for r in range(1, 15))
    assert row == 14 and maximum == 48_160_083_133_759_249 and maximum < 2**56
    print('Largest rounded cutoff', maximum, 'at', row, 'prime factors.')

    assert len(PRIMES) >= 101
    for r in range(15, 101):
        assert cutoff(r) < prod(PRIMES[:r])
    assert (4*8**100+1)**2 < prod(PRIMES[:100])
    assert PRIMES[100] > 64
    print('Primorial comparisons passed from 15 through 100 and for the infinite tail.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    main()
