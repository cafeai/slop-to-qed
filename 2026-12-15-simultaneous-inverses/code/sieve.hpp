// Exhaustive finite verification of the joint signed reciprocal theorem.
// All cutoffs are rounded upward with integer arithmetic. Compile as C++20.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

#ifdef NDEBUG
#error Assertions are required for the verification
#endif

using U = std::uint64_t;
using Wide = __uint128_t;
constexpr U scale = 10000000;
constexpr U sieveLimit = 20000000;

std::vector<U> primes;
std::array<U, 14> q;
int r;
U radicals, tested, accepted, maximumWitness, witnessModulus, maximumPrime, lastFactor;
Wide checksum;
std::vector<U> exceptions;

void printInteger(Wide a) {
    if (a >= 10) printInteger(a / 10);
    std::cout << unsigned(a % 10);
}

// Prefix of distinct prime factors completed with the smallest possible tail.
// Round each reciprocal upward, hence the positive sieve denominator downward.
// The untruncated expansion supplies a fallback for every r.
U bound() {
    U W = U(1) << (3*r), tail = 0;
    for (int j = 3*r-1; j >= 0; --j) {
        tail += (scale + q[j/3] - 1) / q[j/3];
        if (tail >= scale) break;
        U delta = scale - tail;
        U top = U(3*r-j-1)*scale;
        Wide cost = Wide(1) << j;
        cost = 2*cost + (cost * top + delta - 1) / delta;
        if (cost < W) W = U(cost);
    }
    Wide cut = Wide(4*W+1) * (4*W+1);
    assert(cut < (Wide(1) << 61));
    return U(cut);
}

// The prime and extension checks process the same candidate list.
void verify(U candidate);

// Add all possible extra powers of the given factors by unique factorization.
void powers(int i,U n,U cap) {
    if (i==r) {
        verify(n+1);
        return;
    }
    do {
        powers(i+1,n,cap);
        if (n>cap/q[i]) break;
        n*=q[i];
    } while (true);
}

// Traverse the increasing prime supports. Once the minimal completion
// exceeds its threshold, monotonicity excludes this and every larger choice.
void walk(int i,U d,int from) {
    for (int j=from;;++j) {
        assert(j+r-i<=int(primes.size()));
        for (int k=i;k<r;k++) q[k]=primes[j+k-i];
        U cap=bound(), room=cap/d;
        for (int k=i;k<r;k++) room/=q[k];
        if (!room) return;
        U next=d*q[i];
        if (i+1==r) {
            radicals++;
            lastFactor=std::max(lastFactor,q[i]);
            powers(0,next,cap);
        } else {
            walk(i+1,next,j+1);
        }
        if (i==0) return; // p is odd
    }
}

