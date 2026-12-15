// Alternate exact scan. Sweep one closed interval per leading power, then solve
// the signed lower-power equation by two pointers for overlapping intervals.
#include <algorithm>
#include <iostream>
#include <queue>
#include <numeric>
#include <vector>
#include <gmpxx.h>

// For each (x,m), enclose both signs and every allowed lower power in [H − x^(m−1), H +
// x^(m−1)], where H = x^m.
struct Interval {
    unsigned long x, m;
    mpz_class lo, hi, H;
    Interval(unsigned long degree) : x(1), m(degree) {}
    bool advance(unsigned long maxbase, const mpz_class &limit) {
        if (++x > maxbase)
            return false;
        mpz_class tail;
        mpz_ui_pow_ui(tail.get_mpz_t(), x, m - 1);
        H = tail * x;
        if (H >= limit)
            return false;
        lo = H - tail;
        hi = H + tail;
        return true;
    }
    mpz_class value(int j) const {
        // The index runs from 1-m through -1 and then +1 through m-1.
        mpz_class tail;
        mpz_ui_pow_ui(tail.get_mpz_t(), x, std::abs(j));
        if (j < 0)
            tail = -tail;
        return H + tail;
    }
    static int next(int j) { return j == -1 ? 1 : j + 1; }
};
struct Earlier {
    bool operator()(const Interval *a, const Interval *b) const { return a->lo > b->lo; }
};
unsigned long long total = 0;
bool feasible(const Interval &a, const Interval &b) {
    // Strip all primes shared with a.x out of b.x. The remaining factor c of
    // b.x must then divide a.x^(a.m-r) ± 1 because it divides the common value.
    auto c = b.x;
    while (true) {
        auto divisor = std::gcd(c, a.x);
        if (divisor == 1)
            break;
        c /= divisor;
    }
    if (c == 1)
        return true;
    auto residue = 1ul;
    for (auto h = 1ul; h < a.m; h++) {
        residue = residue * a.x % c;
        if (residue == 1 || residue == c - 1)
            return true;
    }
    return false;
}

// Apply the modular necessary condition in each direction. Within each interval, advance the
// smaller signed value, advancing both after a match.
void compare(const Interval &a, const Interval &b) {
    if (!feasible(a, b) || !feasible(b, a))
        return;
    int i = 1 - static_cast<int>(a.m), j = 1 - static_cast<int>(b.m);
    mpz_class u = a.lo, v = b.lo;
    while (true) {
        int comparison = mpz_cmp(u.get_mpz_t(), v.get_mpz_t());
        if (comparison == 0) {
            ++total;
            // Exclude the two proved families independently, using signed gaps.
            if (abs(a.H - u) != abs(b.H - v) &&
                (a.m != 2ul * std::abs(i) || b.m != 2ul * std::abs(j))) {
                std::cout << a.x << ' ' << a.m << ' ' << std::abs(i) << ' ' << (i < 0 ? -1 : 1)
                          << ' ' << b.x << ' ' << b.m << ' ' << std::abs(j) << ' '
                          << (j < 0 ? -1 : 1) << '\n';
            }
        }
        if (comparison <= 0) {
            i = a.next(i);
            if (i == static_cast<int>(a.m))
                break;
            u = a.value(i);
        }
        if (comparison >= 0) {
            j = b.next(j);
            if (j == static_cast<int>(b.m))
                break;
            v = b.value(j);
        }
    }
}

// Arguments are the inclusive base limit and the exponent of the strict power cutoff 10^digits.
// Use a separate heap for the left endpoints.
int main(int argc, char **argv) {
    static_assert(sizeof(unsigned long) >= 8);
    if (argc != 3)
        return 1;
    unsigned long cap = std::stoul(argv[1]), digits = std::stoul(argv[2]);
    if (cap < 2 || cap > 1000000000ul || digits == 0 || digits > 1000)
        return 1;
    mpz_class limit;
    mpz_ui_pow_ui(limit.get_mpz_t(), 10, digits);
    std::vector<Interval> intervals;
    for (unsigned long i = 2; i < mpz_sizeinbase(limit.get_mpz_t(), 2); ++i)
        intervals.emplace_back(i);
    std::priority_queue<Interval *, std::vector<Interval *>, Earlier> heap;
    for (auto &I : intervals)
        if (I.advance(cap, limit))
            heap.push(&I);
    std::vector<Interval> live;
    unsigned long long pairs = 0, swept = 0;
    while (!heap.empty()) {
        auto I = heap.top();
        heap.pop();
        ++swept;

        // Discard a previous interval only when its right endpoint is strictly smaller. Equal
        // endpoints can contribute a collision.
        live.erase(std::remove_if(live.begin(), live.end(),
                                  [&](const Interval &J) { return J.hi < I->lo; }),
                   live.end());
        for (const auto &J : live) {
            ++pairs;
            compare(*I, J);
        }
        live.push_back(*I);
        if (I->advance(cap, limit))
            heap.push(I);
    }
    std::cerr << "base<=" << cap << " power<10^" << digits << " intervals=" << swept
              << " overlaps=" << pairs << " unordered_equalities=" << total << '\n';
}
