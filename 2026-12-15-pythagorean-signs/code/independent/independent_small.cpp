// Independent witness search for primes from 101 through 99,999,999.
// This program uses direct modular powers, a segmented sieve, and the
// Berggren tree. Only the existence of witnesses is inferred from the tree.
#ifdef NDEBUG
#error "Enable assertions to run the verification."
#endif

#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <utility>
#include <iostream>
#include <tuple>
#include <vector>

namespace {
using U = std::uint64_t;
using I = std::int64_t;
constexpr U first = 101, last = 100000000, segment = 500000;
constexpr I max_height = 1000000;
struct Triangle {
    I x, y, z;
};
std::vector<Triangle> pool;

// Each child has a strictly larger hypotenuse. Check the resulting
// integer triple directly before it is admitted to the witness pool.
void make_pool() {
    pool.push_back({3, 4, 5});
    for (std::size_t i = 0; i < pool.size(); ++i) {
        auto [x, y, z] = pool[i];
        assert(0 < x && x < z && 0 < y && y < z);
        assert(x*x + y*y == z*z);
        for (auto [a,b] : std::array<std::pair<I,I>,3>{{{x,-y}, {x,y}, {-x,y}}}) {
            Triangle child{a + 2*b + 2*z, 2*a + b + 2*z, 2*a + 2*b + 3*z};
            assert(child.z > z);
            if (child.z <= max_height) pool.push_back(child);
        }
    }
    std::sort(pool.begin(), pool.end(), [](Triangle a, Triangle b) {
        return std::tie(a.z, a.x) < std::tie(b.z, b.x);
    });
}

bool negative(U n, U p) {
    assert(n > 0 && n < p);
    U x = n, y = 1;
    for (U k = (p-1)/2; k; k /= 2) {
        if (k%2) y = y*x % p;
        x = x*x % p;
    }
    assert(y == 1 || y == p-1);
    return y == p-1;
}

// Each side is tested by Euler's criterion, with the values for small
// sides reused within one prime. The first nonresidue negates all signs.
U witness(U p) {
    static std::array<U,2048> stamp{};
    static std::array<bool,2048> cache{};
    auto neg = [p](U n) {
        if (n >= stamp.size()) return negative(n, p);
        if (stamp[n] != p) {
            stamp[n] = p;
            cache[n] = negative(n, p);
        }
        return cache[n];
    };
    U k = 2;
    while (k < p && !neg(k)) ++k;
    assert(k < p);
    // Only patterns with a nonresidue enter the finite classification.
    constexpr unsigned required = 0xfeu;
    unsigned mask = 0;
    for (auto [x,y,z] : pool) {
        if (U(z) >= p) break;
        const bool a = neg(x), b = neg(y), c = neg(z);
        unsigned i = a + 2*b + 4*c, j = b + 2*a + 4*c;
        mask |= required & ((1u<<i) | (1u<<j));
        if (mask == required) return z;
        if (k*z < p) {
            mask |= required & ((1u<<(7-i)) | (1u<<(7-j)));
            if (mask == required) return k*z;
        }
    }
    std::cerr << "No complete witness set at p = " << p << std::endl;
    std::abort();
}

// Independently generate tiny sieving primes by trial division. For each
// segment mark all their multiples starting with the prime square at least.
std::vector<U> sieving_primes() {
    std::vector<U> primes;
    for (U q = 2; q*q < last; ++q) {
        bool ok = true;
        for (U j = 2; j*j <= q; ++j) if (q%j == 0) ok = false;
        if (ok) primes.push_back(q);
    }
    return primes;
}
} // namespace

int main() {
    make_pool();
    auto primes = sieving_primes();
    U count = 0, checksum = 0;
    std::vector<unsigned char> tab(segment);
    for (U l = first; l < last; l += segment) {
        const U r = std::min(l + segment, last);
        std::fill(tab.begin(), tab.end(), 1);
        for (U q : primes) {
            if (q*q >= r) break;
            const U begin = std::max(q*q, ((l+q-1)/q)*q);
            for (U n = begin; n < r; n += q) tab[n-l] = 0;
        }
        for (U p = l; p < r; ++p) if (tab[p-l]) {
            assert(witness(p) < p);
            ++count;
            checksum += p;
        }
    }
    assert(count == 5761430);
    std::cout << "Primes checked " << count << ", sum " << checksum << std::endl;
}
