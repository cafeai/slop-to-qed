// Sun 4.2(ii), finite checks. C++20 with assertions enabled.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <string>
using namespace std;
using U = uint64_t;
using I = int64_t;
using Z = __int128_t;
constexpr int H = 100000000;
constexpr U HI = 4000000000000ULL;
vector<bool> composite(H + 1);
vector<int> primes;
bool allowed[150][150][150];
vector<int> lines[150];
U power(U a, U n, U p) {
    U x = 1;
    if (p < (1ULL << 32)) {
        while (n) {
            if (n & 1)
                x = x * a % p;
            a = a * a % p;
            n >>= 1;
        }
    } else {
        while (n) {
            if (n & 1)
                x = Z(x) * a % p;
            a = Z(a) * a % p;
            n >>= 1;
        }
    }
    return x;
}

// Build the trial divisors and projective residue lines. A line with zero norm modulo q cannot
// contain a candidate prime larger than q.
void init() {
    composite[1] = composite[0] = true;
    for (int q = 2; q <= H; q++)
        if (!composite[q]) {
            if (q <= 2000000)
                primes.push_back(q);
            if (U(q) * q <= H)
                for (int j = q * q; j <= H; j += q)
                    composite[j] = true;
            if (q >= 5 && q <= 149) {
                // p = a^2 + 243 b^2, L=2a and M=6b.
                // (t^2-1)a = 3 t(t^2-9)b (mod q).
                lines[q].push_back(-1); // b=0
                for (int a = 0; a < q; a++) {
                    if ((a * a + 243) % q == 0)
                        continue;
                    for (int t = 0; t < q; t++) {
                        if (((t * t - 1) * a - 3 * t * (t * t - 9)) % q == 0) {
                            lines[q].push_back(a);
                            break;
                        }
                    }
                }
                for (int u : lines[q]) {
                    for (int b = 1; b < q; b++) {
                        if (u == -1)
                            allowed[q][b][0] = true;
                        else
                            allowed[q][u * b % q][b] = true;
                    }
                }
            }
        }
}

// The Fermat test removes composites only. Exact trial division then reaches every candidate’s
// square root.
bool isprime(U p) {
    if (p <= H)
        return !composite[p];
    if (power(2, p - 1, p) != 1)
        return false;
    for (U q : primes) {
        if (q * q > p)
            return true;
        if (p % q == 0)
            return false;
    }
    assert(p < HI);
    return true;
}
U countp = 0, largest = 0, worst = 0;

// Factor p−1 and test the order of the product of all three sides. Multiplication by k³
// preserves the cube obstruction when 3 divides p−1.
void certify(U p) {
    U z = p - 1, exps[20];
    int size = 0;
    for (U q : primes) {
        if (q * q > z || (z <= H && !composite[z]))
            break;
        if (z % q == 0) {
            exps[size++] = (p - 1) / q;
            do
                z /= q;
            while (z % q == 0);
        }
    }
    if (z > 1)
        exps[size++] = (p - 1) / z;
    auto primitive = [&](U v) {
        if (v == 0)
            return false;
        for (int i = 0; i < size; i++)
            if (power(v, exps[i], p) == 1)
                return false;
        return true;
    };
    for (U m = 2; m <= 160; m++)
        for (U n = 1; n < m; n++) {
            U h = m * m + n * n;
            if (h >= p)
                break;
            U A = 2 * m * n * (m * m - n * n) * h % p;
            if (p % 3 == 1 && power(A, (p - 1) / 3, p) == 1)
                continue;
            for (U k = 1; k <= 256 && k * h < p; k++) {
                U val = Z(A) * k * k * k % p;
                if (primitive(val)) {
                    countp++;
                    if (k * h > largest) {
                        largest = k * h;
                        worst = p;
                    }
                    return;
                }
            }
        }
    cerr << "FAILED " << p << endl;
    abort();
}
void report(U lo, U hi, int t) {
    cout << "[" << lo << "," << hi << ") t=" << t << " primes=" << countp
         << " largest_hypotenuse=" << largest << " at_p=" << worst << endl;
    countp = largest = worst = 0;
}
void small() {
    for (int p = 17; p < H; p++)
        if (!composite[p] && p != 31)
            certify(p);
    report(17, H, 0);
}

// Coordinates for the positive form x² + 243y². Signed 128-bit intermediates keep the dot
// products and determinant bounds exact.
struct V {
    Z x, y;
};
V operator+(V u, V v) { return {u.x + v.x, u.y + v.y}; }
V operator*(Z k, V u) { return {k * u.x, k * u.y}; }
Z dot(V u, V v) { return u.x * v.x + 243 * u.y * v.y; }
Z norm2(V u) { return dot(u, u); }
Z det(V u, V v) { return u.x * v.y - u.y * v.x; }
Z nearest(Z n, Z d) { return n < 0 ? -((-n + d / 2) / d) : (n + d / 2) / d; }
U lo, hi;
int cutoff, t;
U lattices = 0;
vector<U> got;

// For each norm prime in the requested interval, compare projective filtering with direct
// modular powering before recording or testing a witness.
void candidate(V v, U p) {
    if (v.x < 0)
        v = (-1) * v;
    if (v.x <= 0 || v.y <= 0 || p % 6 != 1 || p < lo || p >= hi)
        return;
    U a = v.x, b = v.y;
    for (int q : primes) {
        if (q > t)
            break;
        if (q > cutoff && !allowed[q][a % q][b % q])
            return;
    }
    if (!isprime(p))
        return;
    // Check the entire prefilter on every surviving prime by Euler's test.
    for (int q : primes) {
        if (q > t)
            break;
        assert(power(q, (p - 1) / 3, p) == 1);
    }
    if (hi <= H)
        got.push_back(p);
    else
        certify(p);
}

// Reduce the lattice basis for this norm. For w = i u + j v, the identity h Q(w) = (ih + jc)² +
// 243 j² D² bounds the row index j.
void ellipse(I R, I C, I F) {
    // a = C b (mod R), b = 0 (mod F)
    V u = {R, 0}, v = {Z(C) * F % R, F};
    Z D = Z(R) * F;
    assert(det(u, v) == D);
    for (;;) {
        if (norm2(v) < norm2(u))
            swap(u, v);
        Z c = dot(u, v), h = norm2(u);
        if (-h <= 2 * c && 2 * c <= h)
            break;
        v = v + (-nearest(c, h)) * u;
    }
    assert(det(u, v) == D || det(u, v) == -D);
    lattices++;
    Z h = norm2(u), c = dot(u, v);
    // j=0 permits only i=+/-1 for a prime norm.
    if (h < hi)
        candidate(u, U(h));
    // Signs of both coordinates can be reversed to arrange j>0.
    for (Z j = 1; j * j * 243 * D * D < Z(hi) * h; j++) {

        // At fixed j the norm is convex in i. Starting nearest its minimum permits outward
        // scans on both sides.
        Z i = nearest(-j * c, h);
        V middle = (i * u) + (j * v);
        for (V w = middle; norm2(w) < hi; w = w + u)
            candidate(w, U(norm2(w)));
        for (V w = middle + (-1) * u; norm2(w) < hi; w = w + (-1) * u)
            candidate(w, U(norm2(w)));
    }
}

// Intersect one projective line per prime up to the wheel cutoff. The running slope modulo R is
// extended by the Chinese remainder theorem.
void visit(int idx, I R, I C, I F) {
    int q = primes[idx];
    if (q > cutoff) {
        ellipse(R, C, F);
        return;
    }
    // F is the product of primes prescribing the line b=0.
    // R is the product of primes prescribing a finite slope a/b.
    for (int r : lines[q]) {
        if (r == -1)
            visit(idx + 1, R, C, F * q);
        else {
            I x = C;
            while (x % q != r)
                x += R;
            assert(x < R * q);
            visit(idx + 1, R * q, x, F);
        }
    }
}

// On small control intervals compare the entire sorted candidate set with a separate direct
// sieve. On full intervals certify the surviving primes.
void check(U low, U high, int threshold, int wheel) {
    lo = low;
    hi = high;
    t = threshold;
    cutoff = wheel;
    lattices = 0;
    got.clear();
    assert(150 < lo && lo < hi && hi <= HI && cutoff <= t && cutoff <= 29 && t <= 149);
    visit(2, 1, 0, 1);
    if (hi <= H) {
        vector<U> want;
        for (U p = lo; p < hi; p++)
            if (!composite[p] && p % 3 == 1) {
                bool yes = true;
                for (int q : primes) {
                    if (q > t)
                        break;
                    if (power(q, (p - 1) / 3, p) != 1) {
                        yes = false;
                        break;
                    }
                }
                if (yes)
                    want.push_back(p);
            }
        sort(got.begin(), got.end());
        assert(want == got);
        cout << "Euler comparison [" << lo << "," << hi << ") t=" << t << " wheel=" << cutoff
             << " primes=" << got.size() << " matched" << endl;
    } else {
        cout << "lattices=" << lattices << " wheel=" << cutoff << " ";
        report(lo, hi, t);
    }
}

// Each call specifies the included lower endpoint, excluded upper endpoint, least-noncube
// cutoff, and last prime used to build the lattice.
void large() {
    check(100000000, 500000000, 11, 11);
    check(500000000, 1000000000, 17, 17);
    check(1000000000, 2000000000, 23, 23);
    check(2000000000, 5000000000, 31, 23);
    check(5000000000, 10000000000, 37, 23);
    check(10000000000, 20000000000, 53, 23);
    check(20000000000, 50000000000, 73, 23);
    check(50000000000, 100000000000, 113, 23);
    check(100000000000, HI, 149, 29);
}
int main(int argc, char **argv) {
    const string mode = argc == 1 ? "all" : argv[1];
    if (mode != "all" && mode != "small" && mode != "large")
        abort();
    init();
    if (mode != "small") {
        check(151, 2000000, 11, 11);
        check(151, 2000000, 17, 17);
        check(151, 2000000, 23, 23);
        check(151, 2000000, 37, 29);
        check(151, 2000000, 149, 29);
        large();
    }
    if (mode != "large")
        small();
}
