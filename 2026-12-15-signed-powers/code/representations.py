"""Recount sign-equation solutions for the base pairs in the collision table."""

from collections import defaultdict
from csv import reader
from itertools import combinations
from math import gcd, prod
from pathlib import Path


def powers(a):
    """Yield all (exponent, power) pairs inside the larger box."""
    e, x = 1, a
    while x < 10**100:
        yield e, x
        e, x = e + 1, x * a


def root(a):
    """Recover the smallest root from the gcd of all prime exponents."""
    valuations = {}
    p = 2
    while p * p <= a:
        while a % p == 0:
            a //= p
            valuations[p] = valuations.get(p, 0) + 1
        p += 1
    if a > 1:
        valuations[a] = 1
    d = gcd(*valuations.values())
    return prod(p ** (e // d) for p, e in valuations.items())


def eligible(i, j):
    """The two exponent pairs must avoid the exceptional configurations."""
    e, f, A, B = i
    g, h, C, D = j
    return (
        e != g
        and f != h
        and min(A, C) != min(B, D)
        and not (max(e, g) == 2 * min(e, g) and max(f, h) == 2 * min(f, h))
    )


def data(name):
    with Path(__file__).with_name(name).open(newline="") as handle:
        source = reader(handle)
        next(source)
        for line in source:
            yield tuple(map(int, line))


def main():
    if not __debug__:
        raise RuntimeError("Run without -O or -OO.")
    pairs = {tuple(sorted((x, y))) for x, m, r, s, y, n, q, t in data("collisions.csv")}
    assert all(a < b for a, b in pairs)
    seen = {}
    for a, b in sorted(pairs):
        sols = defaultdict(list)
        # Collect actual exponent pairs before removing any exceptional families.
        for e, x in powers(a):
            for f, y in powers(b):
                for c in (x + y, abs(x - y)):
                    if c:
                        sols[c].append((e, f, x, y))
        for c, v in sols.items():
            if any(eligible(i, j) for i, j in combinations(v, 2)):
                seen[a, b, c] = sorted((i, j) for i, j, x, y in v)
    assert len(seen) == 75
    higher = {k for k, v in seen.items() if len(v) > 2}
    assert higher == {(2, 3, k) for k in [1, 5, 11, 13]} | {(3, 4, 13), (2, 5, 3)}
    raw = {k for k, v in seen.items() if len(v) == 2}
    assert len(raw) == 69
    images = {(*sorted((root(a), root(b))), c) for a, b, c in raw}
    assert images == set(data("classes.csv")) and len(images) == 58
    # This label has three solutions. One of its lifts has only two.
    assert images & higher == {(2, 3, 13)}
    assert seen[3, 16, 13] == [(1, 1), (5, 2)] and seen[2, 3, 13] == [
        (2, 2),
        (4, 1),
        (8, 5),
    ]
    print("Direct enumeration on candidate bases. Counts apply inside the larger box.")
    for k, v in sorted(seen.items()):
        print(k, len(v), v)
    print("75 triples with eligible pairs, 6 with >2 solutions, 69 with exactly two.")
    print("58 root labels. The only label with three solutions is (2,3,13).")


if __name__ == "__main__":
    main()
