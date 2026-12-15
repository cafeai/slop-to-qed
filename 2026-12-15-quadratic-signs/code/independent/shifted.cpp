// Complete independent sign census for the finite cases in the quarter bound.
// Compile as C++20. The field construction and every character test are exact.
#ifdef NDEBUG
#error "Assertions are required."
#endif
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <utility>
#include <vector>

namespace {
using Word = std::uint64_t;
using Wide = __uint128_t;
using Int = std::int64_t;

// Independently remove those q <= 65536 passing the analytic criterion.
// Here m=q-1, n=phi(m), and h counts elements after sieving the first k
// primes. Multiplication by 2m clears the fractions. The strict comparison
// detects every possible equality. The squared terms use 128-bit arithmetic.
bool needs_census(int q) {
    Int m = q-1, z = m, n = m;
    std::vector<int> factors;
    for (int d = 2; d <= z; ++d) {
        if (z%d) continue;
        factors.push_back(d);
        n -= n/d;
        do {z /= d;} while (z%d == 0);
    }
    Int h = m, power = 1;
    for (int d : factors) {
        h -= h/d;
        power *= 2;
        Int left = 3*m*n - 2*(m+2)*h - 4*m;
        Int right = 4*h*(power-1);
        if (left > 0 && Wide(left)*left > Wide(q)*right*right) return false;
    }
    return true;
}

// Elements of F_p[X]/(X^d-A(X)) are coefficient lists with constant term
// first, encoded as base-p integers. We accept A only if multiplication by
// X cycles from 1 through every nonzero element, then returns to 1. In this
// case every nonzero element is invertible and the quotient is a field.
class Field {
    int p, q;
    std::vector<int> powers, squares;

    int multiply_x(int v, int A) const {
        int lead = v / (q/p);
        int lower = (v % (q/p)) * p;
        int result = 0;
        for (int place = 1; place < q; place *= p) {
            result += place * ((lower%p + lead*(A%p))%p);
            A /= p;
            lower /= p;
        }
        return result;
    }

    bool full_cycle(int A) {
        std::vector<bool> seen(q);
        int v = 1;
        for (int i = 0; i < q-1; ++i) {
            if (v == 0 || seen[v]) return false;
            seen[v] = true;
            powers[i] = v;
            v = multiply_x(v, A);
        }
        return v == 1;
    }

public:
    int modulus_code;
    std::vector<int> character, generators;

    Field(int prime, int size) : p(prime), q(size), powers(q-1), squares(q),
                                modulus_code(1), character(q) {
        while (modulus_code < q && !full_cycle(modulus_code)) ++modulus_code;
        assert(modulus_code < q);
        for (int i = 0; i < q-1; ++i) {
            int v = powers[i];
            character[v] = (i%2 == 0 ? 1 : -1);
            squares[v] = powers[(2*i)%(q-1)];
            if (std::gcd(i, q-1) == 1) generators.push_back(v);
        }
    }

    int add(int x, int y) const {
        if (p == q) return (x+y)%p;
        int z = 0;
        for (int place=1; place<q; place*=p) {
            z += place*((x%p + y%p)%p);
            x /= p;
            y /= p;
        }
        return z;
    }

    int neg(int x) const {
        if (p == q) return (p-x)%p;
        int z = 0;
        for (int place=1; place<q; place*=p) {
            z += place*((p-x%p)%p);
            x /= p;
        }
        return z;
    }

    int sq(int x) const { return squares[x]; }
};

struct Minimum {
    int count=65536, b=0, c=0, ties=0;
    void update(int n, int linear, int constant) {
        if (n < count) {
            count = n;
            b = linear;
            c = constant;
            ties = 1;
        } else if (n == count) {
            ++ties;
        }
    }
};

// For each t form the bit set G+t, where G is the primitive set. For each
// nonzero d construct the positive and negative locations of y^2-d. The two
// intersection counts give the signs of (g+t)^2-d for every primitive g.
// The map (t,d) -> (2t,t^2-d) is bijective since p is odd.
void census(int p, int q) {
    assert(q <= 4621);
    // The bit tables have at most 4621 rows, each at most 73 machine words.
    Field F(p,q);
    const int n = static_cast<int>(F.generators.size());
    const int width = (q+63)/64;
    std::vector<Word> shifted(q*width);
    std::array<Minimum,4> best;
    // Columns 0 and 1 refer to positive and negative values of quadratics.
    // Columns 2 and 3 give the two corresponding minima for linear monics.
    int disparity = 0;
    for (int t=0; t<q; ++t) {
        int pos = 0, neg = 0;
        for (int g : F.generators) {
            int y = F.add(g,t);
            shifted[t*width+y/64] |= Word(1) << (y%64);
            pos += (F.character[y] == 1);
            neg += (F.character[y] == -1);
        }
        if (t) {
            best[2].update(pos,1,t);
            best[3].update(neg,1,t);
            disparity = std::max(disparity,std::abs(pos-neg));
        }
    }
    for (int d=1; d<q; ++d) {
        std::vector<Word> positive(width), negative(width);
        int u = F.neg(d);
        for (int y=0; y<q; ++y) {
            int s = F.character[F.add(F.sq(y),u)];
            if (s == 1) positive[y/64] |= Word(1) << (y%64);
            if (s == -1) negative[y/64] |= Word(1) << (y%64);
        }
        for (int t=0; t<q; ++t) {
            int pos=0, neg=0;
            const Word *row = shifted.data() + t*width;
            for (int j=0; j<width; ++j) {
                pos += std::popcount(row[j] & positive[j]);
                neg += std::popcount(row[j] & negative[j]);
            }
            assert(pos+neg <= n && pos+neg+2 >= n);
            int b = F.add(t,t), c = F.add(F.sq(t),u);
            best[0].update(pos,b,c);
            best[1].update(neg,b,c);
            disparity = std::max(disparity,std::abs(pos-neg));
        }
    }
    std::cout << q << ',' << p << ',' << F.modulus_code << ',' << n;
    for (auto s : best)
        std::cout << ',' << s.count << ',' << s.b << ',' << s.c << ',' << s.ties;
    std::cout << ',' << disparity << '\n';
}
} // namespace

int main() {
    // Supplement the analytic cases by all odd prime fields through 1000.
    const int upper = 65536;
    std::vector<bool> composite(upper+1);
    std::vector<std::pair<int,int>> cases;
    int analytic_cases = 0;
    for (int p=2; p<=upper; ++p) if (!composite[p]) {
        for (int v=2*p; v<=upper; v+=p) composite[v]=true;
        if (p == 2) continue;
        for (Int q=p; q<=upper; q*=p) {
            bool test=needs_census(q);
            if (test) ++analytic_cases;
            if (test || (p == q && p<=1000)) cases.emplace_back(q,p);
        }
    }
    std::sort(cases.begin(),cases.end());
    assert(analytic_cases==73 && cases.size()==187 && cases.back().first==4621);
    std::cout << "q,p,A,N,quad_pos,qp_b,qp_c,qp_ties,quad_neg,qn_b,qn_c,qn_ties,"
                 "linear_pos,lp_b,lp_c,lp_ties,linear_neg,ln_b,ln_c,ln_ties,abs_sum_max\n";
    for (auto [q,p] : cases) census(p,q);
}
