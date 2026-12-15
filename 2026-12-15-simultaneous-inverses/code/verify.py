"""Check arithmetic certificates or regenerate the full simultaneous search.

Run with uv run --frozen python -I verify.py.
Add --full to compile and execute both exhaustive C++20 traversals.
"""
import argparse
import csv
from math import isqrt
import os
from pathlib import Path
import subprocess
import runpy
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
ODD_EXCEPTIONS = {3, 5, 7, 13, 17, 19, 37, 41, 61, 73, 181, 241, 313, 433}


def factors(n):
    """Distinct prime divisors by trial division."""
    d = 2
    while d*d <= n:
        if n % d == 0:
            yield d
            while n % d == 0:
                n //= d
        d = 3 if d == 2 else d+2
    if n > 1:
        yield n


def witness(p, x, divisors):
    """Use ordinary modular inversion and powers on all three values."""
    if not 0 < x < p or pow(x, p-1, p) != 1:
        return False
    inverse = pow(x, -1, p)
    return all(v % p and all(pow(v, (p-1)//d, p) != 1 for d in divisors)
               for v in (x, x+inverse, x-inverse))


def short_checks():
    """Check the cutoff, every extension witness and the small-prime boundary."""
    for name in ('bounds.py', 'check_extensions.py'):
        runpy.run_path(str(ROOT/name), run_name="__main__")
    missing = set()
    for p in range(3, 20001, 2):
        if any(p % a == 0 for a in range(3, isqrt(p)+1, 2)):
            continue
        divisors = list(factors(p-1))
        if not any(witness(p, g, divisors) for g in range(1, p)):
            missing.add(p)
    assert missing == ODD_EXCEPTIONS
    print('Independent direct enumeration through 20000 agreed on', sorted(missing))
    with (ROOT/'primes.csv').open(newline='') as f:
        rows = [{k: int(v) for k, v in row.items()} for row in csv.DictReader(f)]
    assert [row['r'] for row in rows] == list(range(1, 15))
    assert sum(row['integers'] for row in rows) == 26289477
    for row in rows:
        assert row['radicals'] <= row['integers']
        if not row['successful_primes']:
            assert not any(row[k] for k in ('max_witness', 'example', 'max_prime', 'prime_sum'))
            continue
        p = row['example']
        divisors = list(factors(p-1))
        assert len(divisors) == row['r']
        assert witness(p, row['max_witness'], divisors)
        assert row['max_witness'] <= 10000
    print('Recorded prime examples accepted, total successes',
          sum(row['successful_primes'] for row in rows))


def regenerate():
    """Rerun complete searches in a temporary directory without editing source data."""
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        for name, output in (('fields', 'fields.txt'), ('witness', 'extension.csv'),
                             ('prime', 'primes.csv')):
            binary = work/name
            subprocess.run([os.environ.get('CXX', 'c++'), '-std=c++20', '-O3',
                            '-Wall', '-Wextra', str(ROOT/(name+'.cpp')), '-o', str(binary)],
                           check=True)
            path = work/output
            with path.open('wb') as stream:
                data = (work/'fields.txt').read_bytes() if name == 'witness' else None
                subprocess.run([str(binary)], input=data, stdout=stream, check=True)
            assert path.read_bytes() == (ROOT/output).read_bytes(), output
            print('Full output matches', output, flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full', action='store_true', help='regenerate the search tables')
    args = parser.parse_args()
    short_checks()
    if args.full:
        regenerate()
