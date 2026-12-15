"""Check all field witnesses by independent polynomial arithmetic.

The basis vectors are tuples, and nested multiplication by T performs
reduction modulo f. No exponentiation or arithmetic from the C++ search
is imported. For a claimed exception we explicitly construct a field,
enumerate all of its generators and test both signs on each of them.
"""
from math import gcd, isqrt
from pathlib import Path

BASE = Path(__file__).resolve().parent
EXCEPTIONS = {9, 25, 49, 81, 121, 169, 289, 961}


def prime(n):
    return n > 1 and all(n % i for i in range(2, isqrt(n)+1))


def check(q, p, k, factors, code):
    """Read h(T) = T^k − sum f_i T^i with f_i the base p digits of code."""
    assert k >= 2 and p**k == q and prime(p) and p > 2
    n = q-1
    for ell in factors:
        assert prime(ell) and n % ell == 0
        while n % ell == 0:
            n //= ell
    assert n == 1
    one = (1,) + (0,) * (k-1)
    z = (0, 1) + (0,) * (k-2)

    def mul(a, b):
        out = (0,) * k
        for digit in reversed(b):
            top = out[-1]
            out = tuple((v + top*w + digit*d) % p
                        for v, w, d in zip((0,)+out[:-1], f, a))
        return out

    def power(x, m):
        result = one
        for bit in bin(m)[2:]:
            result = mul(result, result)
            if bit == '1':
                result = mul(result, x)
        return result

    def primitive(x):
        return power(x, q-1) == one and all(power(x, (q-1)//d) != one for d in factors)

    def plus_minus(a, b, sign):
        return tuple((i + sign*j) % p for i, j in zip(a, b))

    if code:
        assert 0 < code < q and q not in EXCEPTIONS
        f = tuple((code // p**i) % p for i in range(k))
        assert primitive(z)
        inv = power(z, q-2)
        assert mul(inv, z) == one
        assert primitive(plus_minus(z, inv, 1)) and primitive(plus_minus(z, inv, -1))
    else:
        assert q in EXCEPTIONS
        for h in range(1, q):
            f = tuple((h // p**i) % p for i in range(k))
            if primitive(z):
                break
        else:
            raise AssertionError('No field found')
        powers = [one]
        for _ in range(q-2):
            powers.append(mul(powers[-1], z))
        assert len(set(powers)) == q-1 and mul(powers[-1], z) == one
        gens = {a for i, a in enumerate(powers) if gcd(i, q-1) == 1}
        for i, a in enumerate(powers):
            if a in gens:
                assert any(plus_minus(a, powers[-i], s) not in gens for s in (1, -1))


def main():
    data = {}
    for line in (BASE/'fields.txt').read_text().splitlines():
        q, p, k, *factors = map(int, line.split())
        assert q not in data
        data[q] = (p, k, factors)
    failed = set()
    for line in (BASE/'extension.csv').read_text().splitlines():
        q, p, k, code = map(int, line.split(','))
        a, b, factors = data.pop(q)
        assert (p, k) == (a, b)
        check(q, p, k, factors, code)
        if not code:
            failed.add(q)
    assert not data and failed == EXCEPTIONS
    print('All extension certificates accepted. Exceptions:', sorted(failed))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    main()
