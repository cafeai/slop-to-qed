// Independent verification of the large finite range in the Legendre-sign problem.
// The input is a list of 35-bit masks emitted by independent_patterns.py.
// All residue prefixes are checked by adding CRT idempotents and scanning
// sorted arrays in opposite directions. The witness test uses Euler's criterion.
#ifdef NDEBUG
#error "Enable assertions to run the verification."
#endif

#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>

namespace {
using U = std::uint64_t;
using W = __uint128_t;
constexpr U lo = 100000000, hi = 3000000000000ULL;
constexpr unsigned prefix = 15, width = 35;
std::vector<int> basis;
U modulus = 8;
bool nonresidue[150][150]{};
std::array<std::set<U>, width + 1> masks;
std::vector<U> survivors;
U total_pairs = 0, total_matches = 0;

U power(U a, U k, U p) {
    U result = 1;
    while (k) {
        if (k & 1) result = W(result) * a % p;
        a = W(a) * a % p;
        k >>= 1;
    }
    return result;
}

// Use the Fermat test only for rejection, then divide by every odd candidate.
bool prime(U n) {
    if (!(n & 1) || power(2, n - 1, n) != 1) return false;
    for (U q = 3; q*q <= n; q += 2) {
        if (n % q == 0) return false;
    }
    return true;
}

bool positive(U x, U p) {
    U result = power(x, (p - 1)/2, p);
    assert(result == 1 || result == p - 1);
    return result == 1;
}

// Either p is a prime in the search range or it is an odd integer with
// specified classes modulo 4 and the basis prime. The branch for 2 uses p mod 8.
bool negative(U p, unsigned i) {
    if (i == 0) return p%8 == 3 || p%8 == 5;
    U q = basis[i];
    assert(p%q);
    return nonresidue[q][p%q] ^ ((q%4 == 3) && (p%4 == 3));
}

void setup(const char *filename) {
    for (int n = 2; n <= 149; ++n) {
        bool ok = true;
        for (int q = 2; q < n; ++q) if (n%q == 0) ok = false;
        if (ok) basis.push_back(n);
    }
    assert(basis.size() == width && basis[prefix - 1] == 47);
    for (unsigned i = 1; i < prefix; ++i) modulus *= basis[i];
    assert(modulus < (U(1) << 62));
    for (int q : basis) if (q > 2) {
        for (int x = 1; x < q; ++x) nonresidue[q][x] = !positive(x, q);
    }

    std::ifstream in(filename);
    assert(in);
    U word;
    while (in >> word) {
        assert(word < (U(1) << width));
        for (unsigned i = prefix; i <= width; ++i)
            masks[i].insert(word % (U(1) << i));
    }
    assert(in.eof());
    assert(masks[width].size() == 293 && masks[prefix].size() == 16);
}

// Use the same total modulus D for both halves. For each local modulus M
// (8 or an odd prime), the coefficient e = 1 mod M, e = 0 mod D/M, inserts
// exactly one local residue. Since the omitted components stay zero, the
// two halves are combined by addition modulo D, without division.
std::vector<U> half(const std::vector<int> &primes, U word, U four) {
    std::vector<U> out{0};
    for (int q : primes) {
        U m = q == 2 ? 8 : q;
        U e = modulus/m;
        while (e%m != 1) e += modulus/m;
        assert(e < modulus && e % (modulus/m) == 0);
        std::vector<U> old;
        old.swap(out);
        out.reserve(old.size() * (q == 2 ? 1 : (q - 1)/2));
        unsigned i = std::find(basis.begin(), basis.end(), q) - basis.begin();
        assert(i < prefix);
        for (U r = 1; r < m; ++r) {
            if (q == 2 && r%4 != four) continue;
            U representative = r;
            if (q != 2) while (representative%4 != four) representative += q;
            if (negative(representative, i) != bool((word >> i) & 1)) continue;
            U term = W(e) * r % modulus;
            for (U prev : old) out.push_back((prev + term) % modulus);
        }
        assert(out.size() == old.size() * (q == 2 ? 1 : (q - 1)/2));
    }
    std::sort(out.begin(), out.end());
    assert(std::adjacent_find(out.begin(), out.end()) == out.end());
    return out;
}

// Search by row of Euclid parameters, without an orientation, parity or gcd
// restriction. Simultaneously check both leg orders and a common sign flip.
// Exhaustion of the search budget is an assertion failure.
void witness(U p) {
    U k = 2;
    while (k < p && positive(k, p)) ++k;
    assert(k < p);
    // Encode the seven nonempty sets of negative sides by 1,...,7.
    std::array<bool, 7> got{};
    auto mark = [&](unsigned code) { if (code) got[code-1] = true; };
    for (U x = 2; x <= 1000; ++x) {
        for (U y = 1; y < x; ++y) {
            U a = 2*x*y, b = x*x - y*y, c = x*x + y*y;
            assert(a*a + b*b == c*c && c < p);
            unsigned i = (!positive(a,p)) + 2*(!positive(b,p)) + 4*(!positive(c,p));
            unsigned j = 2*(i%2) + ((i>>1)%2) + (i&4);
            mark(i); mark(j);
            if (k*c < p) { mark(7-i); mark(7-j); }
        }
        if (std::all_of(got.begin(), got.end(), [](bool b){ return b; })) return;
    }
    assert(false);
}

void check(U pref, U four) {
    // This differs from the split in finite.cpp. The two disjoint groups
    // have 2,286,144 and 2,277,000 permitted vectors in some order.
    auto a = half({11,13,23,31,41,47}, pref, four);
    auto b = half({2,3,5,7,17,19,29,37,43}, pref, four);
    assert(a.size() * b.size() == U(2286144)*U(2277000));
    U pairs = 0, matched = 0;
    const auto before = survivors.size();
    // With u,v in [0,D), u+v is in [0,2D). The two target intervals are
    // [lo,hi) and [D+lo,D+hi). As u increases, both bounds on v decrease.
    for (U offset : {U(0), modulus}) {
        std::size_t low = b.size(), high = b.size();
        for (U u : a) {
            while (low > 0 && u + b[low-1] >= offset + lo) --low;
            while (high > 0 && u + b[high-1] >= offset + hi) --high;
            for (std::size_t k = low; k < high; ++k) {
                U n = u + b[k] - offset;
                assert(lo <= n && n < hi && n%4 == four);
                ++pairs;
                U word = pref;
                unsigned i = prefix;
                for (; i < width; ++i) {
                    if (!(n % basis[i])) break;
                    word += U(negative(n, i)) << i;
                    if (!masks[i+1].contains(word)) break;
                }
                if (i < width) continue;
                ++matched;
                if (!prime(n)) continue;
                for (unsigned j = 0; j < width; ++j)
                    assert(positive(basis[j], n) != bool((word >> j) & 1));
                survivors.push_back(n);
                witness(n);
            }
        }
    }
    total_pairs += pairs;
    total_matches += matched;
    std::cout << "p mod 4 = " << four << " prefix " << pref
              << " surviving primes " << survivors.size() - before << std::endl;
}
} // namespace

int main(int argc, char **argv) {
    if (argc < 2 || argc > 3) return 2;
    setup(argv[1]);
    for (U four : {1,3}) for (U pref : masks[prefix]) check(pref, four);
    std::sort(survivors.begin(), survivors.end());
    assert(std::adjacent_find(survivors.begin(), survivors.end()) == survivors.end());
    std::cout << "Prefix visits " << total_pairs << ", complete matches " << total_matches
              << ", prime matches " << survivors.size() << std::endl;
    assert(total_pairs == 203038513 && total_matches == 192134 && survivors.size() == 352);
    if (argc == 3) {
        std::ofstream out(argv[2]);
        for (U p : survivors) out << p << '\n';
        out.close();
        assert(out);
    }
}
