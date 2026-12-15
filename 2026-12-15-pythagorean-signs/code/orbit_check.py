"""Independent checks for the small exception table and sign-assignment filter.

The C++ search is still required for actual primes in the remaining ranges.
The ordering of the sign masks here uses the first leg as the low bit.
"""
from itertools import product
from math import gcd, isqrt


def primes(bound):
    """An independent short prime list, using trial division."""
    return [p for p in range(2,bound+1)
            if all(p % d for d in range(2,isqrt(p)+1))]


def small_exception_table():
    """Inspect every ordered leg pair and use Euler's criterion on the sides."""
    missing = {''.join(t): [] for t in product('+-', repeat=3) if '-' in t}
    for p in primes(100):
        if p == 2:
            continue
        found = set()
        for x in range(1,p):
            for y in range(1,p):
                h = isqrt(x*x+y*y)
                if h < p and h*h == x*x+y*y:
                    found.add(''.join('+' if pow(v,(p-1)//2,p)==1 else '-'
                                      for v in (x,y,h)))
        for pattern in missing.keys()-found:
            missing[pattern].append(p)
    return missing


def orbit_filter():
    """Compute every assignment missing one orbit by a depth-first search."""
    primes_used = primes(149)
    # Build all 149-smooth values and their parity masks by multiplication.
    # Iterating the multiplier in increasing order includes every prime power.
    support = {1: 0}
    for i,p in enumerate(primes_used):
        for j in range(1,10000//p+1):
            if j in support:
                support[j*p] = support[j] ^ (1<<i)

    # Two masks store the signs of the legs relative to the hypotenuse.
    # Enforce a constraint as soon as its last required sign becomes known.
    constraints = [[] for _ in primes_used]
    for m in range(2,101):
        for n in range(1,m):
            if gcd(m,n)!=1 or (m+n)%2==0:
                continue
            a,b,c = m*m-n*n, 2*m*n, m*m+n*n
            if c <= 10000 and all(v in support for v in (a,b,c)):
                x,y,z = (support[v] for v in (a,b,c))
                u,v = x^z, y^z
                index = max(0,max(u,v).bit_length()-1)
                constraints[index].append((u,v))

    # Branch on the next bit. Unlike three separate searches, this keeps a
    # single tree and prunes exactly when all three orbits have been found.
    misses = [set(),set(),set()]
    def search(k,sig,seen):
        if k == len(primes_used):
            for j in range(3):
                if j not in seen:
                    misses[j].add(sig)
            return
        for candidate in (sig,sig|(1<<k)):
            new = seen.copy()
            for u,v in constraints[k]:
                bit1 = (u&candidate).bit_count()%2
                bit2 = (v&candidate).bit_count()%2
                new.add(2 if bit1 != bit2 else bit1)
            if len(new) < 3:
                search(k+1,candidate,new)

    search(0,0,set())
    union = set().union(*misses)
    prefixes = sorted({x%(1<<15) for x in union})
    print('Missing by orbit',list(map(len,misses)),'union',len(union))
    print('Prefixes',prefixes)
    assert list(map(len,misses)) == [0,292,2] and len(union) == 293
    assert prefixes == [0,1,2,8,16,128,256,1024,8192,10934,10935,16384,
                        26987,26991,31955,32467]


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    table = small_exception_table()
    for pattern,ps in sorted(table.items()):
        print(pattern,*ps)
    assert len(table) == 7 and max(max(row) for row in table.values()) == 71
    assert table['++-'] == [3,5,7,11,17,19,29,31]
    assert table['+-+'] == table['-++'] == [3,5,7,11,13]
    assert table['+--'] == table['-+-'] == [3,5,11,13]
    assert table['--+'] == [3,5,7,11,23,29,31,67,71]
    assert table['---'] == [3,5,7,13,17,19,23,31,41,43,47]
    orbit_filter()
