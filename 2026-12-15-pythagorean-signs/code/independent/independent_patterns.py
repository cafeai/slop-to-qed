"""Derive sign assignments from a smooth sieve and a reordered binary search.

Pass an output file path to receive the admissible 35-bit words, one per line.
Bit i is set iff prime i in ascending order has negative quadratic character.
The separate elementary check independently lists the exceptions below 100.
"""

from math import gcd, isqrt
from pathlib import Path
import argparse

BOUND = 10_000
PRIMES = [p for p in range(2, 150)
          if all(p % q for q in range(2, isqrt(p) + 1))]


def smooth_classes():
    """Extend a dictionary of smooth numbers by powers of one prime at a time."""
    masks = {1: 0}
    for i, q in enumerate(PRIMES):
        for v in list(masks):
            while v * q <= BOUND:
                masks[v * q] = masks[v] ^ (1 << i)
                v *= q
    return masks


def triangle_conditions():
    """Each triangle gives two linear parity tests relative to its hypotenuse."""
    masks = smooth_classes()
    triples = set()
    for a in range(2, isqrt(BOUND) + 1):
        for b in range(1, a):
            if gcd(a, b) == 1 and (a - b) % 2 and a*a + b*b <= BOUND:
                triples.add((2*a*b, a*a - b*b, a*a + b*b))
    clauses = set()
    for u, v, w in triples:
        if all(x in masks for x in (u, v, w)):
            clauses.add(tuple(sorted([masks[u] ^ masks[w], masks[v] ^ masks[w]])))
    print("Primitive triples and distinct constraints", len(triples), len(clauses))
    return clauses


def missing_assignments(clauses):
    """Generate words that miss at least one of the three orbits.

    Assign the most frequently used prime first, resolving ties by prime size.
    As soon as the last required bit is known, test the constraint. A triangle
    in the selected orbit excludes every extension of a partial assignment.
    """
    order = sorted([1 << i for i in range(len(PRIMES))],
                   key=lambda b: -sum(bool(b & (x | y)) for x, y in clauses))
    tests = [[] for _ in PRIMES]
    for x, y in sorted(clauses):
        j = max((i for i, b in enumerate(order) if (x | y) & b), default=0)
        tests[j].append((x, y))

    def search(i, word, orbit):
        if i == len(PRIMES):
            yield word
            return
        for extension in (word, word | order[i]):
            for x, y in tests[i]:
                a = (x & extension).bit_count() % 2
                b = (y & extension).bit_count() % 2
                if (a if a == b else 2) == orbit:
                    break
            else:
                yield from search(i + 1, extension, orbit)

    words = set()
    for orbit in range(3):
        failed = set(search(0, 0, orbit))
        print("Missing orbit", orbit, len(failed))
        words.update(failed)
    print("Distinct assignments", len(words))
    print("Prefixes", *sorted({s % (1 << 15) for s in words}))
    return sorted(words)


def small_exceptions():
    """Directly test all integer triples for each odd prime below 100."""
    # Positive symbols set bits here. The seven target codes are 0 through 6.
    results = [[] for _ in range(7)]
    for p in PRIMES[1:]:
        if p > 100:
            break
        tags = set()
        for c in range(1, p):
            for b in range(1, c):
                a = isqrt(c*c - b*b)
                if a*a + b*b == c*c:
                    tags.add(tuple(pow(x, (p - 1)//2, p) == 1 for x in (a, b, c)))
        for i in range(7):
            if tuple(bool(i >> k & 1) for k in range(3)) not in tags:
                results[i].append(p)
    for i, primes in enumerate(results):
        name = "".join("+" if i >> k & 1 else "-" for k in range(3))
        print("Exceptions for", name, *primes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    small_exceptions()
    words = missing_assignments(triangle_conditions())
    args.output.write_text("".join(f"{v}\n" for v in words), encoding="ascii")
