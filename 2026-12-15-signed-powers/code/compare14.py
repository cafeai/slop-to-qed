"""Match the 42 records against the 14 representatives on Scott and Styer's website."""

import csv
from collections import defaultdict
from pathlib import Path

# The 2006 JNT supplement lists the triples after square substitution and rearrangement.
# https://homepage.villanova.edu/robert.styer/ReeseScott/indexReese.htm
SEED = {
    (3, 13, 10),
    (2, 91, 89),
    (2, 5, 7),
    (6, 15, 9),
    (5, 279, 284),
    (30, 4930, 4900),
    (3, 6, 1215),
    (2, 6, 40),
    (5, 15, 250),
    (2, 11, 7),
    (2, 40, 1536),
    (3, 5, 2),
    (3, 6, 27),
    (21, 98, 343),
}
HIGHER = {(2, 3, c) for c in (1, 5, 7, 11, 13)} | {(3, 4, 13), (2, 5, 3)}


def canonical(high, low, sign):
    """Identify z²+s z and (z+s)²−s(z+s) by choosing the lesser description."""
    original = (high, low, sign)
    if low**2 == high and low + sign >= 2:
        return min(original, ((low + sign) ** 2, low + sign, -sign))
    return original


def main():
    if not __debug__:
        raise RuntimeError("Run without -O or -OO.")
    groups = defaultdict(set)
    with Path(__file__).with_name("collisions.csv").open(newline="") as source:
        rows = csv.reader(source)
        assert next(rows) == "x m r s y n q t".split()
        for v in rows:
            x, m, r, s, y, n, q, t = map(int, v)
            a, b, c, d = x**m, x**r, y**n, y**q
            assert a + s * b == c + t * d
            key = tuple(sorted((canonical(a, b, s), canonical(c, d, t))))
            for k in (abs(a - c), abs(a - t * d)):
                groups[key].add((*sorted([x, y]), k))
    for key in sorted(groups):
        picked = groups[key] & SEED
        higher = groups[key] & HIGHER
        assert picked or higher
        print(key, "published" if picked else "multiple", sorted(picked or higher))
    assert len(groups) == 25
    assert set().union(*groups.values()) & SEED == SEED
    assert sum(bool(v & SEED) for v in groups.values()) == 14
    assert all(len(v & SEED) <= 1 for v in groups.values())
    print("25 groups. Exactly one match to each of the 14 published representatives.")
    print("Each other group meets a listed case with more than two representations.")


if __name__ == "__main__":
    main()
