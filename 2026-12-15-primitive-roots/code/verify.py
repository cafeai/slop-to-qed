"""Run the arithmetic controls and optionally rebuild the finite prime searches.

The default checks the proof inequalities and all recorded extreme examples.
Use --full for a fresh enumeration of every required prime. Section numbers
follow Zhi-Wei Sun, arXiv:1405.0290v5.
"""

import argparse
import csv
import os
import re
import subprocess
from math import isqrt
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
CONTROLS = (
    "review/verify_bounds.py",
    "review/product_bound.py",
    "review/side_checks.py",
    "review/boundaries.py",
    "review/verify_short.py",
    "reciprocal.py",
    "review/signs.py",
    "grh/validate.py",
    "grh/check_fibonacci.py",
)


def data(stem):
    """Read integer data, omitting blank fields for inapplicable quantities."""
    with (ROOT / f"{stem}.csv").open(newline="") as handle:
        rows = csv.reader(handle)
        next(rows)
        return [tuple(int(cell) for cell in row if cell) for row in rows]


def factors(n):
    """Distinct prime factors by trial division, independent of the C++ tables."""
    q = 2
    while q * q <= n:
        if not n % q:
            yield q
            while not n % q:
                n //= q
        q += 1 if q == 2 else 2
    if n > 1:
        yield n


def order_test(p):
    """Verify primality, then test generators by excluding all maximal subgroups."""
    assert list(factors(p)) == [p], p
    exps = [(p - 1) // q for q in factors(p - 1)]
    return lambda v: v % p != 0 and all(pow(v, e, p) != 1 for e in exps)


def triangle_examples(rows, product):
    """Recover each example from its hypotenuse without using the m,n,k search."""
    limit = 4 * 10**12 if product else 10**14
    assert sum(r[3] for r in rows) == (5_810_527 if product else 6_811_051)
    bounds = [
        17 if product else 11,
        10**8,
        5 * 10**8,
        10**9,
        2 * 10**9,
        5 * 10**9,
        10**10,
        2 * 10**10,
        5 * 10**10,
        10**11,
        limit,
    ]
    assert [r[:2] for r in rows] == list(zip(bounds, bounds[1:]))
    assert [r[2] for r in rows] == [0, 11, 17, 23, 31, 37, 53, 73, 113, 149]
    for lo, hi, t, n, h, p, *_ in rows:
        if not n:
            assert h == p == 0
            continue
        assert lo <= p < hi and 0 < h < p
        generates = order_test(p)
        if t:
            e = 3 if product else 2
            assert (p - 1) % e == 0 and all(
                pow(x, (p - 1) // e, p) == 1 for x in range(2, t + 1)
            )
        for a in range(1, h):
            b = isqrt(h * h - a * a)
            if b <= a:
                break
            if a * a + b * b == h * h and generates(
                a * b * h if product else a * b // 2
            ):
                break
        assert (
            a < b
            and a * a + b * b == h * h
            and generates(a * b * h if product else a * b // 2)
        ), (h, p)
    print(
        "Checked the interval partition and triangle examples for",
        "4.2(ii)." if product else "4.3(i).",
    )


def compile_run(source, directory):
    """Keep executables outside the source tree. Assertions remain enabled."""
    out = directory / source.stem
    compiler = os.environ.get("CXX", "c++")
    print("Building and running", source.name, flush=True)
    subprocess.run(
        [
            compiler,
            "-std=c++20",
            "-O3",
            "-Wall",
            "-Wextra",
            "-UNDEBUG",
            str(source),
            "-o",
            str(out),
        ],
        check=True,
        cwd=directory,
    )
    report = subprocess.check_output([str(out)], text=True, cwd=directory)
    print(report, flush=True)
    return report.splitlines()


def digits(line):
    return tuple(map(int, re.findall(r"[0-9]+", line)))


def compare(rows, expected):
    """Reject missing, additional, or unequal records."""
    assert len(rows) == len(expected), (len(rows), len(expected))
    for observed, target in zip(rows, expected):
        assert observed == target, (observed, target)


def triangle_row(line):
    # Prefixes, when present, describe the lattice count or filter size.
    v = digits(line)
    return v[-6:] + v[:-6]


def enumerate_section(part, tmp):
    if part == "area":
        lines = compile_run(ROOT / "review/triangles.cpp", tmp)
        compare(list(map(triangle_row, lines)), data(part))
    elif part == "product":
        source = ROOT / "review/side_product.cpp"
        lines = compile_run(source, tmp)
        # In each small control the executable compares the full sets of primes.
        controls = [
            (151, 2_000_000, t, w, n)
            for t, w, n in [
                (11, 11, 254),
                (17, 17, 20),
                (23, 23, 0),
                (37, 29, 0),
                (149, 29, 0),
            ]
        ]
        compare(list(map(digits, lines[:5])), controls)
        compare(sorted(map(triangle_row, lines[5:])), data(part))
        # Re-run two positive bands with different lattice cutoffs. Replace
        # only the driver, leaving the computation functions unchanged.
        prefix, marker, _ = source.read_text().partition("int main(")
        assert marker
        extra = tmp / "wheel.cpp"
        extra.write_text(
            prefix
            + """int main() {
    init();
    check(10000000000,20000000000,53,29);
    check(1000000000,2000000000,23,17);
}
"""
        )
        crossed = list(map(triangle_row, compile_run(extra, tmp)))
        compare(
            crossed, [(*data(part)[6][:6], 184320, 29), (*data(part)[3][:6], 384, 17)]
        )


def main():
    if not __debug__:
        raise RuntimeError("Run without -O or -OO.")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--full", action="store_true", help="rerun both triangle searches")
    mode.add_argument(
        "--section",
        choices=["area", "product"],
        help="recompute one search",
    )
    args = parser.parse_args()
    for control in CONTROLS:
        print(control, flush=True)
        subprocess.run(
            ["uv", "run", "--frozen", "python", "-I", str(ROOT / control)], check=True, cwd=ROOT
        )
    triangle_examples(data("area"), False)
    triangle_examples(data("product"), True)
    if not (args.full or args.section):
        print("Short controls passed. Use --full to recompute every table.")
        return
    with TemporaryDirectory() as d:
        for part in ["product", "area"] if args.full else [args.section]:
            enumerate_section(part, Path(d))
    print("The selected C++ searches match all recorded rows.")


if __name__ == "__main__":
    main()
