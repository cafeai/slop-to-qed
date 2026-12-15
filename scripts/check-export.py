"""Check that the selected results are actual theorems in the Lean export.

The kernel checks the proofs. This separate check connects the named statements
in the repository and their axiom reports to the objects handed to the kernel.
Run through scripts/check-proofs.sh with the frozen uv environment.
"""

import json
from pathlib import Path
import re
import sys


def audit(report, export):
    expected = (Path(__file__).parent / "theorems.txt").read_text().splitlines()
    if len(set(expected)) != 16 or len(expected) != 16:
        raise ValueError("Expected 16 distinct publication declarations")
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    reported = []
    for line in report.read_text().splitlines():
        if "depends on axioms:" in line:
            match = re.fullmatch(r"'([^']+)' depends on axioms: \[(.*)\]", line)
            if not match or set(match[2].split(", ")) != allowed:
                raise ValueError(f"Unexpected axiom report {line}")
            reported.append(match[1])
    if sorted(reported) != sorted(expected):
        raise ValueError("Source axiom reports differ from the selected declarations")

    # Resolve the segment table without loading the expression graph into memory.
    names = {0: ""}
    theorems, axioms = set(), set()
    with export.open("rb") as stream:
        meta = json.loads(next(stream))["meta"]
        if meta["format"]["version"] != "3.1.0":
            raise ValueError("Review the name and declaration format before upgrading")
        for raw in stream:
            if not raw.startswith((b'{"in":', b'{"thm":', b'{"axiom":')):
                continue
            entry = json.loads(raw)
            if "in" in entry:
                part = entry.get("str") or entry["num"]
                prefix = names[part["pre"]]
                leaf = str(part.get("str", part.get("i")))
                names[entry["in"]] = f"{prefix}.{leaf}" if prefix else leaf
            elif "thm" in entry:
                theorem = entry["thm"]
                if "value" in theorem:
                    theorems.add(names[theorem["name"]])
            else:
                axioms.add(names[entry["axiom"]["name"]])
    if missing := set(expected) - theorems:
        raise ValueError(f"Missing proof terms for {sorted(missing)}")
    if axioms != allowed:
        raise ValueError(f"Unexpected exported axioms {sorted(axioms)}")
    print(f"Verified names and proof terms for {len(expected)} selected theorems.")
    print("Exported axioms", sorted(axioms))


if __name__ == "__main__":
    audit(Path(sys.argv[1]), Path(sys.argv[2]))
