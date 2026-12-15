"""Check all arithmetic cutoffs and compare the independent enumerations."""

import csv
from pathlib import Path
import subprocess
from fractions import Fraction

ROOT = Path(__file__).resolve().parent


def rows(path):
    with path.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            yield {k: int(v) for k, v in row.items()}


def main():
    if not __debug__:
        raise SystemExit("Use default assertion settings.")
    subprocess.run(["uv", "run", "--frozen", "python", "-I", "bounds.py"],
                   check=True, cwd=ROOT)
    independent = {r["q"]: r for r in rows(ROOT/"independent"/"shifted.csv")}
    cases = [tuple(map(int, line.split())) for line in (ROOT/"cases.txt").read_text().splitlines()]
    data = list(rows(ROOT/"minima.csv"))
    assert [(r["q"], r["p"]) for r in data] == cases
    assert len(independent) == 187
    exact = {}
    for r in data:
        q, n = r["q"], r["primitive"]
        other = independent[q]
        assert n == other["N"]
        assert min(other["quad_pos"], other["quad_neg"]) == r["minimum"]
        assert min(other["linear_pos"], other["linear_neg"]) >= r["minimum"]
        assert min(r["positive"], r["negative"]) == r["minimum"]
        assert n-2 <= r["positive"] + r["negative"] <= n
        exact[q] = Fraction(r["minimum"], n)
    assert [q for q in exact if exact[q]==0] == [3,5,7,9,11,13,19,25,31]
    assert min((z,q) for q,z in exact.items() if z) == (Fraction(1,12),43)
    assert [q for q,z in exact.items() if z==Fraction(1,12)] == [43]
    assert max(q for q,z in exact.items() if z<Fraction(1,4)) == 103
    assert max(q for q,z in exact.items() if z<=Fraction(1,4)) == 211
    for q,b,c in [(43,19,11),(103,30,1),(211,149,1)]:
        # Check the displayed sharpness examples by direct repeated powering.
        gens = [x for x in range(1,q) if len({pow(x,i,q) for i in range(q-1)}) == q-1]
        signs = [pow(x*x+b*x+c,(q-1)//2,q) for x in gens]
        assert Fraction(signs.count(1),len(gens)) == exact[q]
    print("Both enumerations match in all 73 fields. Endpoints 43, 103 and 211 verified.")


if __name__ == "__main__":
    main()
