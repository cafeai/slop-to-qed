"""Verify signed-power equalities and the two independent range computations.

The default verifies the published data and recomputes the smaller box with
direct integer arithmetic. With --full, build both C++ programs in a temporary
directory and recompute both boxes. No source files are modified.
"""

import argparse
import csv
import os
import re
import subprocess
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
# Inclusive base cap, power cutoff exponent, stream counts, interval counts.
BOXES = (
    (52_999, 20, (767_808, 706_667, 63_452), (172_785, 1_094_809, 63_452)),
    (
        1_000_000,
        100,
        (295_064_590, 293_555_468, 1_586_081),
        (16_577_434, 113_468_763, 1_586_081),
    ),
)


def records(name, fields):
    """Read a table with a fixed schema and no duplicate rows."""
    with (ROOT / name).open(newline="") as handle:
        reader = csv.reader(handle)
        assert next(reader) == fields.split(), name
        data = [tuple(map(int, row)) for row in reader]
    assert data and len(data) == len(set(data)), name
    assert all(len(row) == len(fields.split()) for row in data)
    return data


def base_for(z):
    """Return the least possible base, allowing a positive exponent of one."""
    return next(
        x for x in range(2, z + 1) if z in {x**e for e in range(1, z.bit_length() + 1)}
    )


def classify(rows):
    """Map one signed equality to both positive values of the right hand side."""
    pairs = set()
    for a, b in rows:
        x, m, r, s = a
        y, n, q, t = b
        assert a < b and 2 <= x <= 52_999 and 2 <= y <= 52_999
        assert 1 <= r < m and 1 <= q < n and s in (-1, 1) and t in (-1, 1)
        assert max(x**m, y**n) < 10**20
        assert x**m + s * x**r == y**n + t * y**q
        assert x**r != y**q
        assert not (m == 2 * r and n == 2 * q and t == -s and y**q == x**r + s)
        for c in [abs(x**m - y**n), abs(x**m - t * y**q)]:
            assert c > 0
            pairs.add((*sorted((x, y)), c))
    # Scott–Styer, Theorem 1. The infinite (2,4) family is absent.
    higher = {(2, 3, c) for c in (1, 5, 7, 11, 13)} | {(3, 4, 13), (2, 5, 3)}
    assert not any((x, y) == (2, 4) for x, y, c in pairs)
    # Removing the higher-multiplicity cases must precede root reduction.
    raw = pairs - higher
    reduced = {(*sorted((base_for(x), base_for(y))), c) for x, y, c in raw}
    assert (len(pairs), len(raw), len(reduced)) == (75, 69, 58)
    assert reduced == set(records("classes.csv", "first_root second_root c"))
    print(
        f"{len(pairs)} triples, {len(pairs&higher)} with >2 solutions, "
        f"{len(raw)} unordered, {2*len(raw)} ordered, {len(reduced)} root labels"
    )


def count(cap, digits):
    """Count labels independently by binary search on the maximum allowed base."""
    N = 10**digits
    total = 0
    m = 2
    while 2**m < N:
        low, high = 2, cap + 1
        while high > low + 1:
            z = (low + high) // 2
            if z**m < N:
                low = z
            else:
                high = z
        total += 2 * (m - 1) * (low - 1)
        m += 1
    return total


def brute(cap, digits):
    """Reference range only. Group by integer value without stream ordering."""
    vals = defaultdict(list)
    for x in range(2, cap + 1):
        m = 2
        while x**m < 10**digits:
            for r in range(1, m):
                for s in (-1, 1):
                    vals[x**m + s * x**r].append((x, m, r, s))
            m += 1
    out = set()
    number = 0
    for points in vals.values():
        for a, b in combinations(points, 2):
            x, m, r, _ = a
            y, n, q, _ = b
            number += 1
            if x**r == y**q or (m == 2 * r and n == 2 * q):
                continue
            out.add(tuple(sorted([a, b])))
    return out, (sum(map(len, vals.values())), len(vals), number)


def compile_scanners(folder):
    """Use a 64-bit GCC or Clang C++17 toolchain with GMP and its C++ bindings."""
    prefix = os.environ.get("GMP_PREFIX")
    if prefix is None and Path("/opt/homebrew/include/gmpxx.h").is_file():
        prefix = "/opt/homebrew"
    extra = ["-isystem", f"{prefix}/include", f"-L{prefix}/lib"] if prefix else []
    for name in ("collision_scan", "interval_scan"):
        cmd = [
            os.environ.get("CXX", "c++"),
            "-std=c++17",
            "-O3",
            "-Wall",
            "-Wextra",
            "-UNDEBUG",
            *extra,
            str(ROOT / f"{name}.cpp"),
            "-lgmpxx",
            "-lgmp",
            "-o",
            str(folder / name),
        ]
        subprocess.run(cmd, check=True, cwd=folder)


def compare(folder, name, cap, digits, counts, rows):
    """Verify the reported range, all witnesses and exact aggregate counts."""
    stream = name == "collision_scan"
    limit = cap + 1 if stream else cap
    prefix = f"base<{'' if stream else '='}{limit} power<10^{digits} "
    labels = ("expressions", "groups") if stream else ("intervals", "overlaps")
    expected = (
        prefix
        + f"{labels[0]}={counts[0]} {labels[1]}={counts[1]} unordered_equalities={counts[2]}"
    )
    proc = subprocess.run(
        [str(folder / name), str(limit), str(digits)],
        text=True,
        check=True,
        capture_output=True,
        cwd=folder,
    )
    assert proc.stderr.strip() == expected, proc.stderr
    found = []
    for line in proc.stdout.splitlines():
        assert re.fullmatch(r"[0-9 -]+", line)
        v = tuple(map(int, line.split()))
        assert len(v) == 8
        found.append(tuple(sorted((v[:4], v[4:]))))
    assert len(found) == len(rows) and set(found) == rows, name
    print(name, expected, flush=True)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O or -OO.")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--full", action="store_true", help="also run both scanners over both boxes"
    )
    mode.add_argument(
        "--reference",
        action="store_true",
        help="also run both scanners on the smaller box",
    )
    args = parser.parse_args()
    rows = {(v[:4], v[4:]) for v in records("collisions.csv", "x m r s y n q t")}
    assert len(rows) == 42
    classify(rows)
    for cap, digits, totals, alternate in BOXES:
        assert count(cap, digits) == totals[0] and totals[-1] == alternate[-1]
    cap, digits, totals, _ = BOXES[0]
    assert (rows, totals) == brute(cap, digits)
    print("All 42 exceptions match the direct reference calculation.", flush=True)
    for script in ("controls", "certificate_check", "compare14", "representations"):
        subprocess.run(["uv", "run", "--frozen", "python", "-I", str(ROOT / f"{script}.py")], check=True)
    if args.full or args.reference:
        with TemporaryDirectory() as d:
            folder = Path(d)
            compile_scanners(folder)
            for cap, digits, totals, alternate in BOXES if args.full else BOXES[:1]:
                compare(folder, "collision_scan", cap, digits, totals, rows)
                compare(folder, "interval_scan", cap, digits, alternate, rows)
    else:
        print(
            "Checked the reference box and the data tables. Use --full for a new extended scan."
        )


if __name__ == "__main__":
    main()
