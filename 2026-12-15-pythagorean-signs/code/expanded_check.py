"""Second computation, with products of homogeneous polynomials in Z[X,Y].

This implementation retains the coefficient of Y^d at the start and the
coefficient of X^d at the end, even when one is zero. Distinct homogeneous
degrees correspond to different tuple lengths. Hence, unlike a calculation
with affine roots alone, it represents the point at infinity as well.
"""
from collections import Counter
from math import gcd


def multiply(v, w):
    """Convolve coefficients, retaining every place from 0 to deg(vw)."""
    c = [0] * (len(v) + len(w) - 1)
    for i, x in enumerate(v):
        for j, y in enumerate(w):
            c[i+j] += x*y
    return tuple(c)


def normalize(v):
    """Eliminate the scalar by making the content one and fixing the sign."""
    g = gcd(*v)
    assert g > 0
    if next(x for x in v if x) < 0:
        g = -g
    return tuple(x//g for x in v)


def polynomials(m):
    """The entries A, B, C of the triangle, followed by AB, BC, CA, ABC."""
    a,b,c,d = m
    left = (b*b-d*d, 2*(a*b-c*d), a*a-c*c)
    right = (2*b*d, 2*(b*c+a*d), 2*a*c)
    hyp = (b*b+d*d, 2*(a*b+c*d), a*a+c*c)
    ab = multiply(left, right)
    polys = (left, right, hyp, ab, multiply(right,hyp), multiply(hyp,left),
             multiply(ab,hyp))
    result = tuple(map(normalize,polys))
    assert len(set(result)) == 7
    return result


def candidates():
    """Enumerate all four coefficients lexicographically."""
    for a in range(1,26):
        for b in range(1,26):
            for c in range(a+1):
                if a*a+c*c > 650:
                    break
                for d in range(b+1):
                    if b*b+d*d > 650:
                        break
                    if gcd(a,b,c,d) == 1 and a*d != b*c:
                        yield a,b,c,d


def replay():
    """Compute pair counts by adding twice the previous column load plus one."""
    entries = {m: polynomials(m) for m in candidates()}
    freq = Counter(v for vs in entries.values() for v in vs)
    ranked = sorted((sum(map(freq.__getitem__,vs)),m) for m,vs in entries.items())
    load = Counter()
    picked = []
    pairs = 0
    for _,m in ranked:
        keys = entries[m]
        if max(map(load.__getitem__,keys)) == 5:
            continue
        for key in keys:
            pairs += 2*load[key]+1
            load[key] += 1
        picked.append(m)
    print('expanded products',len(entries),len(picked),len(load),pairs)
    print('multiplicity histogram',sorted(Counter(load.values()).items()))
    assert (len(entries),len(picked),len(load),pairs)==(69328,40910,232724,452424)
    return picked


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    selected = replay()
    # The optional cross-check compares all selected matrices in their order.
    import sys
    if '--compare' in sys.argv:
        from slope_certificate import choose_maps
        assert selected == choose_maps()[1]
        print('Selection matches, including order.')
