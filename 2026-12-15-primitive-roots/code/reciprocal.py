"""Check the rational function lifting criterion and prescribed failures.

The first-order prediction uses the polynomial and its formal derivative
over the integers. The comparison enumerates generators from their actual
powers at each level, independently of the one-digit test. These are
finite controls for the theorems, with no extrapolation to larger primes.
"""

from math import gcd

PRIMES = (3, 5, 7, 11, 13, 17, 19)
DEPTH = 4


def generators(p, k):
    """Enumerate all generators modulo p^k from a full cycle and its exponents."""
    modulus = p**k
    size = (p - 1) * p ** (k - 1)
    for a in range(2, modulus):
        if a % p == 0:
            continue
        powers = [1]
        while (b := powers[-1] * a % modulus) != 1:
            powers.append(b)
        if len(powers) == size:
            return {b for i, b in enumerate(powers) if gcd(i, size) == 1}
    raise AssertionError("No generator found")


def evaluate(coefficients, x):
    """Evaluate an integer polynomial and its derivative by Horner's rule."""
    value = derivative = 0
    for c in reversed(coefficients):
        value, derivative = c + x * value, value + x * derivative
    return value, derivative


def test_formula(p, x, numerator, denominator, levels):
    """Return the forbidden digits, or None for an ineligible starting point."""
    a, da = evaluate(numerator, x)
    b, db = evaluate(denominator, x)
    if b % p == 0 or a * pow(b, -1, p) % p not in levels[p]:
        return None
    constant, remainder = divmod(a ** (p - 1) - b ** (p - 1), p)
    assert remainder == 0
    slope = (p - 1) * (a ** (p - 2) * da - b ** (p - 2) * db) % p
    assert (slope * a * b + da * b - a * db) % p == 0
    if slope:
        forbidden = {-constant * pow(slope, -1, p) % p}
    elif constant % p == 0:
        forbidden = set(range(p))
    else:
        forbidden = set()

    # All levels beyond the first must reject exactly the same digits.
    for modulus, roots in levels.items():
        if modulus == p:
            continue
        actual = set()
        for t in range(p):
            y = x + t * p
            u, _ = evaluate(numerator, y)
            v, _ = evaluate(denominator, y)
            if u * pow(v, -1, modulus) % modulus not in roots:
                actual.add(t)
        assert actual == forbidden, (p, x, numerator, denominator, modulus)
    return forbidden


def check():
    regular = all_fail = all_work = scalar = collisions = 0
    for p in PRIMES:
        levels = {p**k: generators(p, k) for k in range(1, DEPTH + 1)}
        one = (1,)
        # The first three functions are the identity and the two signed sums.
        forms = [
            ((0, 1), one), ((1, 0, 1), (0, 1)), ((-1, 0, 1), (0, 1)),
            ((1, 2, 1), (1, 1)), ((2, 3, 0, -1), (5, 1, 2)),
            ((-2, 0, 3), (2, 0, -1, 1)), ((0, 1 + p * p), one),
        ]
        for x in range(p):
            digits = set()
            for numerator, denominator in forms:
                bad = test_formula(p, x, numerator, denominator, levels)
                if bad is None:
                    continue
                if len(bad) == 1:
                    regular += 1
                    collisions += bool(digits & bad)
                    digits.update(bad)
                elif bad:
                    all_fail += 1
                else:
                    all_work += 1
            if x not in levels[p]:
                continue

            # Stationary at x. Over p² the two maps have the same value mod p
            # but opposite lift behavior. Their difference is a multiple of p.
            teich = x**p % (p * p)
            for shift, expected in [(0, set(range(p))), (p, set())]:
                numerator = (teich + shift + x*x, -2*x, 1)
                assert test_formula(p, x, numerator, one, levels) == expected
                all_fail += int(shift == 0)
                all_work += int(shift != 0)

            # Each singleton is realized by an individual scalar map.
            # Unions of these singletons realize all prescribed digit sets.
            for t in range(p):
                a = (x + p * t) ** (p - 1)
                assert test_formula(p, x, (0, a), one, levels) == {t}
                scalar += 1

    assert all(v > 0 for v in (regular, all_fail, all_work, scalar, collisions))
    print(f"Primes {PRIMES}, levels 1 through {DEPTH}")
    print(f"Regular examples {regular}, repeated obstruction digits {collisions}")
    print(f"Singular all-fail {all_fail}, singular all-work {all_work}")
    print(f"Prescribed singleton exclusions {scalar}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check()
