// Exact enumeration by heap merge of increasing streams, one stream per exponent.
// All native counters are bounded by the input caps. Every power and sum uses GMP.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <queue>
#include <string>
#include <vector>
#include <gmpxx.h>

// A label (base, upper exponent, lower exponent, sign), its signed value and the unsigned lower
// power.
struct Term {
    unsigned long base, exponent, lower;
    int sign;
    mpz_class value, low;
};

// For a fixed m, visit x^m − x^r in decreasing r, then x^m + x^r in increasing r. Consecutive
// base intervals touch only for m = 2.
struct Stream {
    unsigned long x = 1, m, r = 1;
    int s = 1;
    mpz_class current;
    std::vector<mpz_class> powers;
    explicit Stream(unsigned long degree) : m(degree), powers(m + 1) { powers[0] = 1; }
    bool advance(unsigned long cap, const mpz_class &limit) {
        if (x == 1 || (s == 1 && r == m - 1)) {
            ++x;
            if (x >= cap)
                return false;
            for (unsigned long j = 1; j <= m; ++j)
                mpz_mul_ui(powers[j].get_mpz_t(), powers[j - 1].get_mpz_t(), x);
            if (powers[m] >= limit)
                return false;
            s = -1;
            r = m - 1;
        } else if (s == -1 && r == 1) {
            s = 1;
        } else if (s == -1) {
            --r;
        } else {
            ++r;
        }
        if (s == 1)
            current = powers[m] + powers[r];
        else
            current = powers[m] - powers[r];
        return true;
    }
    Term term() const { return Term{x, m, r, s, current, powers[r]}; }
};
struct Greater {
    bool operator()(const Stream *a, const Stream *b) const { return a->current > b->current; }
};

// Remove equal lower powers and the signed square identity z² + sz = (z+s)² − s(z+s).
void emit(const Term &a, const Term &b) {
    if (a.low == b.low)
        return;
    if (a.exponent == 2 * a.lower && b.exponent == 2 * b.lower && a.sign == -b.sign &&
        a.low + a.sign == b.low)
        return;
    std::cout << a.base << ' ' << a.exponent << ' ' << a.lower << ' ' << a.sign << ' ' << b.base
              << ' ' << b.exponent << ' ' << b.lower << ' ' << b.sign << '\n';
}

// Arguments are the exclusive base limit and the number of digits in the power cutoff
// 10^digits. Equality is tested on the signed values.
int main(int argc, char **argv) {
    if (argc != 3)
        return 1;
    const auto cap = std::stoul(argv[1]);
    const auto digits = std::stoul(argv[2]);
    if (cap < 3 || cap > 1000000000ul || digits < 1 || digits > 1000)
        return 1;
    mpz_class limit;
    mpz_ui_pow_ui(limit.get_mpz_t(), 10, digits);
    std::vector<Stream> streams;
    for (unsigned long m = 2; (mpz_class(1) << m) < limit; ++m)
        streams.emplace_back(m);
    std::priority_queue<Stream *, std::vector<Stream *>, Greater> heap;
    for (auto &stream : streams)
        if (stream.advance(cap, limit))
            heap.push(&stream);
    std::vector<Term> prev;
    unsigned long long count = 0, groups = 0, collisions = 0;
    while (!heap.empty()) {
        auto a = heap.top();
        heap.pop();
        ++count;
        if (!prev.empty() && prev.front().value > a->current)
            return 2;
        if (prev.empty() || prev.front().value != a->current) {
            prev.clear();
            ++groups;
        }

        // Keep a square endpoint even if it is the only stream currently at this value. The
        // very next term of that stream can tie it.
        if ((a->m == 2 && a->s == 1) || (!heap.empty() && heap.top()->current == a->current) ||
            !prev.empty()) {
            const auto t = a->term();
            for (const auto &p : prev)
                emit(p, t);
            collisions += prev.size();
            prev.push_back(t);
        }
        if (a->advance(cap, limit))
            heap.push(a);
    }
    std::cerr << "base<" << cap << " power<10^" << digits << " expressions=" << count
              << " groups=" << groups << " unordered_equalities=" << collisions << '\n';
}
