// Integer checks for the primitive-area problem, Sun 4.3(i).
// Build with assertions enabled. No dependence on external primality software.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <utility>
#include <string>
#include <numeric>
using namespace std;
using U = uint64_t;
using I = int64_t;
using W = __uint128_t;
constexpr int H = 100000000;
constexpr U B = 100000000000000ULL;
vector<int> primes;
vector<bool> composite(H + 1);
bool squares[160][160];

// Compute primality through 10⁸, trial divisors through 10⁷ and all nonzero square residues
// modulo the small sieve primes.
void init() {
    composite[0] = composite[1] = true;
    for (int i = 2; i <= H; i++)
        if (!composite[i]) {
            if (i <= 10000000)
                primes.push_back(i);
            if (U(i) * i <= H)
                for (int j = i * i; j <= H; j += i)
                    composite[j] = true;
            if (i < 160)
                for (int j = 1; j < i; j++)
                    squares[i][j * j % i] = true;
        }
}

// For each candidate below B the prime table reaches its square root.
bool isprime(U n) {
    if (n <= H)
        return !composite[n];
    for (U q : primes) {
        if (q * q > n)
            return true;
        if (n % q == 0)
            return false;
    }
    assert(n < B);
    return true;
}
U power(U a, U k, U p) {
    U x = 1;
    if (p < (1ULL << 32)) {
        while (k) {
            if (k & 1)
                x = x * a % p;
            a = a * a % p;
            k >>= 1;
        }
    } else {
        while (k) {
            if (k & 1)
                x = W(x) * a % p;
            a = W(a) * a % p;
            k >>= 1;
        }
    }
    return x;
}
U checked = 0, highest = 0, who = 0;

// Order p−1 is equivalent to failure of each prime-divisor exponent test. Scaling multiplies
// the area by a square, so an initially square area can be discarded.
void certify(U p) {
    U rem = p - 1;
    vector<U> exps;
    for (U q : primes) {
        if (q * q > rem)
            break;
        if (rem % q == 0) {
            exps.push_back((p - 1) / q);
            while (rem % q == 0)
                rem /= q;
        }
    }
    if (rem > 1)
        exps.push_back((p - 1) / rem);
    auto primitive = [&](U v) {
        if (v % p == 0)
            return false;
        for (U e : exps)
            if (power(v % p, e, p) == 1)
                return false;
        return true;
    };
    // m,n,k give k*(m^2-n^2, 2mn, m^2+n^2).
    for (U m = 2; m <= 200; m++)
        for (U n = 1; n < m; n++) {
            U h = m * m + n * n;
            if (h >= p)
                break;
            U a = m * n * (m * m - n * n);
            if (power(a % p, (p - 1) / 2, p) != p - 1)
                continue;
            for (U k = 1; k <= 128 && k * h < p; k++) {
                if (primitive(a * k * k)) {
                    ++checked;
                    if (h * k > highest) {
                        highest = h * k;
                        who = p;
                    }
                    return;
                }
            }
        }
    cerr << "UNRESOLVED " << p << endl;
    abort();
}
void summary(U lo, U hi, int t) {
    cout << "[" << lo << "," << hi << ") t=" << t << " primes_checked=" << checked
         << " largest_witness_hypotenuse=" << highest << " at_p=" << who << endl;
    checked = highest = who = 0;
}

// Half-open bands with the required lower bound on the first quadratic nonresidue. The final
// entry terminates the table.
using Interval = pair<U, int>;
vector<Interval> bands = {{100000000, 11},     {500000000, 17},
                          {1000000000, 23},    {2000000000, 31},
                          {5000000000, 37},    {10000000000, 53},
                          {20000000000, 73},   {50000000000, 113},
                          {100000000000, 149}, {B, 0}};
// u = p for p=1 mod 8, -p for p=7 mod 8.
// Quadratic reciprocity gives (q/p)=(u/q) for odd q.
bool pass(U p, int sg, int lower, int upper) {
    for (int q : primes) {
        if (q > upper)
            break;
        if (q > lower) {
            int r = p % q;
            if (!squares[q][sg == 1 ? r : (q - r) % q])
                return false;
        }
    }
    return true;
}

// Check the initial interval without residue conditions. On the next five bands first sieve the
// classes modulo 8·3·5·7·11.
void small() {
    for (int p = 11; p < H; p++)
        if (!composite[p])
            certify(p);
    summary(11, H, 0);
    for (int i = 0; i < 5; i++) {
        U lo = bands[i].first, hi = bands[i + 1].first;
        int t = bands[i].second;
        const U d = 8 * 3 * 5 * 7 * 11;
        for (int sg : {1, -1})
            for (U a = (sg == 1 ? 1 : 7); a < d; a += 8) {
                if (!pass(a, sg, 2, 11))
                    continue;
                U base = lo + ((d + a - lo % d) % d);
                for (U p = base; p < hi; p += d)
                    if (pass(p, sg, 11, t) && isprime(p))
                        certify(p);
            }
        summary(lo, hi, t);
    }
}
// Enumerate all valid residues p modulo an odd squarefree product,
// optionally with the mod 8 sign condition.
pair<U, vector<uint32_t>> residues(int sg, bool eight, vector<int> qs) {
    U d = eight ? 8 : 1;
    vector<uint32_t> a = {eight ? uint32_t(sg == 1 ? 1 : 7) : 0};
    for (int q : qs) {
        vector<uint32_t> b;
        b.reserve(a.size() * ((q - 1) / 2));
        for (U v : a)
            for (U w = v; w < d * q; w += d) {
                if (squares[q][sg == 1 ? (w % q) : ((q - w % q) % q)])
                    b.push_back(w);
            }
        assert(b.size() == a.size() * ((q - 1) / 2));
        a.swap(b);
        d *= q;
        assert(d < (1ULL << 32));
    }
    return {d, std::move(a)};
}
U tot[4] = {}, maxhyp[4] = {}, mp[4] = {}, cnt[4] = {};

// Split the congruences through 47 into coprime moduli. Restrict the primorial progression by
// binary search in the other residue list.
void large(int sg) {
    auto [M, A] = residues(sg, true, {13, 17, 19, 29, 37, 43});
    auto [N, C] = residues(sg, false, {3, 5, 7, 11, 23, 31, 41, 47});
    assert(M == 1549901288 && N == 1586913405);
    // Extended Euclidean algorithm, positive inverse of M modulo N.
    I a = M, b = N, x = 1, y = 0;
    while (b) {
        I h = a / b;
        a -= h * b;
        swap(a, b);
        x -= h * y;
        swap(x, y);
    }
    U inv = (x + I(N)) % I(N);
    assert(inv * M % N == 1);
    for (auto &v : C)
        v = (v * inv) % N;
    sort(C.begin(), C.end());
    // p = r + kM, 0 <= k <= floor((B-1-r)/M). Then
    // (r/M + k) mod N must belong to the sorted set C.
    for (U r : A) {
        U start = (r * inv) % N, last = start + (B - 1 - r) / M;
        auto scan = [&](U lo, U hi, U offset) {
            for (auto it = lower_bound(C.begin(), C.end(), lo); it != C.end() && *it <= hi;
                 it++) {
                U k = *it + offset - start;
                U p = r + k * M;
                assert(p < B);
                if (p < bands[5].first)
                    continue;
                int i = p < bands[6].first   ? 0
                        : p < bands[7].first ? 1
                        : p < bands[8].first ? 2
                                             : 3;
                if (!pass(p, sg, 47, bands[5 + i].second))
                    continue;
                ++cnt[i];

                // A Fermat test only rejects candidates. Every survivor still undergoes exact
                // trial division.
                if (power(2, p - 1, p) == 1 && isprime(p)) {
                    certify(p);
                    tot[i] += checked;
                    if (highest > maxhyp[i]) {
                        maxhyp[i] = highest;
                        mp[i] = who;
                    }
                    checked = highest = who = 0;
                }
            }
        };
        scan(start, min(last, N - 1), 0);
        if (last >= N)
            scan(0, last - N, N);
    }
}

// Run all bands by default. Arguments small and large split the computation at 10¹⁰.
int main(int argc, char **argv) {
    init();
    if (argc == 1 || string(argv[1]) == "small")
        small();
    if (argc == 2 && string(argv[1]) == "small")
        return 0;
    if (argc != 1 && (argc != 2 || string(argv[1]) != "large"))
        abort();
    large(1);
    large(-1);
    for (int i = 0; i < 4; i++) {
        cout << "After congruence filter: " << cnt[i] << " integers. ";
        checked = tot[i];
        highest = maxhyp[i];
        who = mp[i];
        summary(bands[5 + i].first, bands[6 + i].first, bands[5 + i].second);
    }
}
