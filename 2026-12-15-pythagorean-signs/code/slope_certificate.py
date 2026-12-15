"""Exact finite certificate for prescribed Legendre signs on integer triangles.

Use the pinned uv environment with assertions enabled.  No prime scan is
needed here.  This calculation fixes the finite family of projective maps
used above the large-prime threshold.  All tests use integers or fractions.
"""
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, factorial

NORM = 650
CAP = 5
CUTOFF = 3_000_000_000_000


def projective(*coords):
    """Primitive representative with first nonzero coordinate positive."""
    g = gcd(*coords)
    assert g
    if next(v for v in coords if v) < 0:
        g = -g
    return tuple(v // g for v in coords)


def supports(matrix):
    """Seven nonempty products of the two leg forms and hypotenuse form.

    Each key consists of an unordered list of rational linear factors and
    at most one positive definite quadratic factor.  Scalar factors, including
    2 in the even leg, are deliberately ignored.
    """
    a, b, c, d = matrix
    left = tuple(sorted([projective(a-c,b-d), projective(a+c,b+d)]))
    right = tuple(sorted([projective(a,b), projective(c,d)]))
    quad = projective(a*a+c*c, 2*(a*b+c*d), b*b+d*d)
    both = tuple(sorted(left + right))
    assert len(set(both)) == 4
    assert max(abs(z) for row in both for z in row) <= 50
    assert max(map(abs,quad)) <= 1300
    return ((left, ()), (right, ()), ((), quad), (both, ()),
            (left, quad), (right, quad), (both, quad))


def choose_maps():
    """Order the candidate matrices by rarity, then by row-major tuple."""
    cols = [(a,c) for a in range(1,isqrt(NORM)+1) for c in range(a+1)
            if a*a+c*c <= NORM]
    table = {(a,b,c,d): supports((a,b,c,d))
             for a,c in cols for b,d in cols
             if a*d != b*c and gcd(a,b,c,d) == 1}
    freq = Counter(key for keys in table.values() for key in keys)
    def rank(m):
        return sum(freq[k] for k in table[m]), m
    chosen = []
    counts = Counter()
    for m in sorted(table,key=rank):
        ks = table[m]
        if all(counts[k] < CAP for k in ks):
            counts.update(ks)
            chosen.append(m)
    return len(table), chosen, counts


def check():
    candidates, chosen, counts = choose_maps()
    n = len(chosen)
    b = sum(w*w for w in counts.values())
    print('candidates',candidates,'selected',n,'different supports',len(counts))
    print('multiplicity histogram',sorted(Counter(counts.values()).items()))
    print('ordered support coincidences',b)
    assert (candidates, n, len(counts), b) == (69328,40910,232724,452424)
    assert sum(counts.values()) == 7*n and max(counts.values()) <= CAP
    # Degrees of the three quadratic forms and their four larger products.
    deg = [2,2,2,4,4,4,6]
    cost = sum(i+j-1 for i in deg for j in deg)
    assert cost == 287
    # No accidental proportionality or linear-quadratic incidence modulo p.
    assert max(2*50**2,2*1300**2,2*(2*25*50)**2,4*650**2) < CUTOFF
    # Lower bound for L=floor(sqrt((p-1)/650)) and for L^2 / p.
    ell = isqrt((CUTOFF-1)//NORM)
    assert ell >= 67000 and 651*ell**2 >= 650*(ell+1)**2
    # The partial exponential series ensures log(67000)<12. For L>=67000
    # the functions 1/L and (1+log L)/L decrease. Use pi<22/7.
    assert sum(Fraction(12**i, factorial(i)) for i in range(30)) > 67000
    lower = (3*Fraction(7,22)**2 - Fraction(1+3*13,2*67000))/651
    alpha, beta = Fraction(465,10**6), Fraction(440,10**6)
    assert lower > alpha
    assert Fraction(b,n*n) + Fraction(cost,isqrt(CUTOFF)) < beta
    # Equivalent to (alpha-sqrt(alpha*beta))/8 > 1/10^6.
    offset = Fraction(8,10**6)
    assert alpha > offset and (alpha-offset)**2 > alpha*beta
    print('lift density >',alpha,'variance <',beta)
    print('ordered triangles per sign pattern > p / 1000000')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    check()
