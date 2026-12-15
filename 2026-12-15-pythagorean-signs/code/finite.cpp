// Verify the finite ranges of the Pythagorean sign theorem.
// C++20. All checks use exact integer arithmetic. Compile with assertions enabled.
#ifdef NDEBUG
#error Keep assertions enabled for this computation
#endif
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <set>
#include <string>
#include <tuple>
#include <vector>

namespace {
using U = std::uint64_t;
using W = __uint128_t;
constexpr unsigned H = 10000;
// A surviving prime can need a larger witness than the filtering triangles.
// Keep the two bounds independent. The analytic exclusion uses only H.
constexpr unsigned witness_limit = 1000000;
constexpr unsigned split = H * H;
constexpr U limit = 3000000000000ULL;
constexpr int max_prime = 149;
constexpr int prefix = 15; // through 47
using Triangle = std::array<unsigned, 3>;

std::vector<unsigned> primes, basis;
std::vector<bool> composite(split+1);
bool square[max_prime+1][max_prime+1]{};
std::vector<Triangle> triangles;

void init() {
    composite[0] = composite[1] = true;
    for (unsigned i = 2; i <= split; ++i) if (!composite[i]) {
        if (i <= 2000000) primes.push_back(i);
        if (i <= max_prime) {
            basis.push_back(i);
            for (unsigned j = 1; j < i; ++j) square[i][j*j%i] = true;
        }
        if (i <= H)
            for (unsigned j = i*i; j <= split; j += i) composite[j] = true;
    }
    assert(basis.size()==35 && basis[prefix-1]==47);
    for (unsigned m = 2; m*m <= witness_limit; ++m)
        for (unsigned n = 1; n < m && m*m+n*n <= witness_limit; ++n)
            if (std::gcd(m,n)==1 && (m+n)%2)
                triangles.push_back({m*m-n*n,2*m*n,m*m+n*n});
    std::sort(triangles.begin(),triangles.end(),
              [](auto a,auto b){return std::tie(a[2],a[0]) < std::tie(b[2],b[0]);});
}

// The binary Jacobi algorithm. Inputs in applications to prime p are in [1,p).
int symbol(U a,U p) {
    int s=1;
    while (a) {
        int k=std::countr_zero(a);
        a >>= k;
        if ((k&1) && (p%8==3 || p%8==5)) s=-s;
        if (a%4==3 && p%4==3) s=-s;
        U r=p%a;
        p=a;
        a=r;
    }
    return p==1 ? s : 0;
}

U power(U a,U k,U p) {
    U z=1;
    for (;k;k/=2,a=W(a)*a%p) if (k%2) z=W(z)*a%p;
    return z;
}

bool prime(U p) {
    if (p <= split) return !composite[p];
    assert(p<limit);
    if (p%2==0 || power(2,p-1,p)!=1) return false;
    for (U q:primes) {
        if (q*q>p) return true;
        if (p%q==0) return false;
    }
    std::abort();
}

// Each target contains at least one negative sign. Its three-bit code
// runs from 1 through 7. Bit zero of the coverage mask is never counted.
constexpr unsigned targets=0xfeu;
// A set bit denotes a negative character, starting with the first leg in bit 0.
// Permute the legs and, when it fits, flip all three signs by a common factor.
unsigned signs(U p, U &largest) {
    U k=2;
    while (k<p && symbol(k,p)!=-1) ++k;
    unsigned got=0;
    for (auto [a,b,c]:triangles) {
        if (c>=p) break;
        unsigned bits=(symbol(a,p)<0)+2*(symbol(b,p)<0)+4*(symbol(c,p)<0);
        unsigned swap=(bits&4)+2*(bits&1)+((bits&2)>>1);
        unsigned old=got;
        got |= targets & ((1u<<bits)|(1u<<swap));
        if (k*c<p) {
            unsigned old2=got;
            got |= targets & ((1u<<(bits^7))|(1u<<(swap^7)));
            if (got!=old2) largest=std::max(largest,k*c);
        }
        if (got!=old) largest=std::max<U>(largest,c);
        if (p>=split && got!=old) {
            // Check the character of each side contributing a new sign pattern.
            for (unsigned j=0;j<3;++j) {
                U side=std::array<U,3>{a,b,c}[j];
                assert(power(side,(p-1)/2,p)==((bits>>j&1)?p-1:1));
            }
            if (k*c<p) assert(power(k,(p-1)/2,p)==p-1);
        }
        if (got==targets) break;
    }
    return got;
}

void small() {
    U count=0, largest=0;
    for (unsigned p=2;p<split;++p) if (!composite[p]) {
        unsigned found=signs(p,largest);
        if (p<=100) {
            // For small p independently enumerate every positive integer triple.
            unsigned direct=0;
            for (unsigned c=1;c<p;++c) for (unsigned a=1;a<c;++a)
                for (unsigned b=1;b<c;++b) if (a*a+b*b==c*c) {
                    unsigned bits=(!square[p][a])+2*(!square[p][b])+4*(!square[p][c]);
                    direct |= targets & (1u<<bits);
                }
            assert(found==direct);
            std::cout<<"p "<<p<<" mask "<<found<<'\n';
            if (p>32) assert(found&(1u<<4));
            if (p>50) assert(found&(1u<<7));
            if (p==71) assert(!(found&(1u<<3)));
            if (p>71) assert(found==targets);
        } else if (found!=targets) {
            std::cerr<<"Failed at "<<p<<" mask "<<found<<std::endl;
            std::abort();
        }
        ++count;
    }
    std::cout<<"Below "<<split<<": "<<count<<" primes. Largest witness hypotenuse "
             <<largest<<std::endl;
}

// Record the parity of the valuation at each basis prime. Discard the triple
// if a side has any other prime factor (this only weakens the filter).
bool encode(unsigned a,U &v) {
    v=0;
    for (unsigned i=0;i<basis.size();++i)
        while (a%basis[i]==0) {a/=basis[i]; v^=U(1)<<i;}
    return a==1;
}

// There are three orbits under exchanging the legs and negating all signs:
// equal signs, equal legs opposite the hypotenuse, and unequal legs.
// For each orbit retain the assignments that never exhibit it.
std::vector<U> survivors() {
    std::vector<std::vector<std::pair<U,U>>> constraints(basis.size());
    for (auto [a,b,c]:triangles) {
        if (c>H) break;
        U x,y,z;
        if (!encode(a,x)||!encode(b,y)||!encode(c,z)) continue;
        U u=x^z, v=y^z;
        unsigned i=std::bit_width(u|v);
        constraints[i?i-1:0].emplace_back(u,v);
    }
    std::set<U> total;
    for (unsigned type=0;type<3;++type) {
        std::vector<U> live{0};
        for (unsigned i=0;i<basis.size();++i) {
            std::vector<U> next;
            for (U x:live) for (U t=0;t<2;++t) {
                U y=x|(t<<i);
                bool missing=true;
                for (auto [l,r]:constraints[i]) {
                    unsigned a=std::popcount(y&l)%2,b=std::popcount(y&r)%2;
                    if ((a==b ? a : 2)==type) {missing=false; break;}
                }
                if (missing) next.push_back(y);
            }
            live.swap(next);
        }
        std::cout<<"Assignments missing orbit "<<type<<": "<<live.size()<<std::endl;
        total.insert(live.begin(),live.end());
    }
    return {total.begin(),total.end()};
}

using Residues = std::vector<std::uint32_t>;

// Build one half of the CRT conditions. The residue of p modulo 8 is fixed
// by its class mod 4 and the character of 2. At odd q use quadratic reciprocity.
std::pair<U,Residues> residues(U bits,int p4,bool first,
                               const std::vector<unsigned> &qs) {
    U m=first?8:1;
    unsigned a8=p4==1?((bits&1)?5:1):((bits&1)?3:7);
    Residues v{first?a8:0u};
    for (unsigned q:qs) {
        assert(m*q<(U(1)<<32));
        auto i=std::find(basis.begin(),basis.end(),q)-basis.begin();
        bool negative=((bits>>i)&1)^((q%4==3)&&(p4==3));
        Residues w;
        w.reserve(v.size()*((q-1)/2));
        for (U a:v) for (U z=a;z<m*q;z+=m) {
            unsigned r=z%q;
            if (r && square[q][r]!=negative) w.push_back(z);
        }
        assert(w.size()==v.size()*((q-1)/2));
        v.swap(w);
        m*=q;
    }
    return {m,std::move(v)};
}

void large() {
    auto bad=survivors();
    std::array<std::set<U>,36> partial;
    for (U x:bad) for (unsigned i=prefix;i<=basis.size();++i)
        partial[i].insert(x% (U(1)<<i));
    std::cout<<"Full assignments "<<bad.size()<<", prefixes "<<partial[prefix].size()<<std::endl;
    U passed=0, tested=0, largest=0, visits=0;
    // All q with 3 <= q <= 47 occur on exactly one side. M^{-1} mod N is
    // checked below. Only prefixes which extend to a failed orbit are needed.
    for (int p4:{1,3}) for (U bits:partial[prefix]) {
        auto [M,A]=residues(bits,p4,true,{13,17,19,29,37,43});
        auto [N,B]=residues(bits,p4,false,{3,5,7,11,23,31,41,47});
        constexpr U inv=388618352;
        assert(M==1549901288 && N==1586913405 && (M*inv)%N==1);
        for (auto &b:B) b=U(b)*inv%N;
        std::sort(B.begin(),B.end());
        U before=tested;
        for (U a:A) {
            U start=(a*inv)%N,end=start+(limit-1-a)/M;
            auto visit=[&](U l,U r,U extra) {
                for (auto it=std::lower_bound(B.begin(),B.end(),l);
                     it!=B.end() && *it<=r;++it) {
                    U p=a+(*it+extra-start)*M;
                    assert(p<limit && p%4==U(p4));
                    if (p<split) continue;
                    ++visits;
                    U key=bits;
                    bool ok=true;
                    for (unsigned i=prefix;i<basis.size();++i) {
                        unsigned q=basis[i],t=p%q;
                        if (!t) {ok=false; break;}
                        bool neg=(!square[q][t])^((q%4==3)&&(p4==3));
                        key|=U(neg)<<i;
                        if (!partial[i+1].contains(key)) {ok=false; break;}
                    }
                    if (!ok) continue;
                    ++passed;
                    if (!prime(p)) continue;
                    // Independent Euler criterion check on every prime survivor.
                    for (unsigned i=0;i<basis.size();++i)
                        assert(power(basis[i],(p-1)/2,p)==((key>>i&1)?p-1:1));
                    if (signs(p,largest)!=targets) {
                        std::cerr<<"Failed at "<<p<<std::endl;
                        std::abort();
                    }
                    ++tested;
                }
            };
            visit(start,std::min(end,N-1),0);
            if (end>=N) visit(0,end-N,N);
        }
        std::cout<<"p mod 4 = "<<p4<<" prefix "<<bits
                 <<" surviving primes "<<tested-before<<std::endl;
    }
    std::cout<<"Prefix visits "<<visits<<", complete matches "<<passed
             <<", prime matches "<<tested<<", largest hypotenuse "<<largest<<std::endl;
}
} // namespace

int main(int argc, char** argv) {
    const std::string mode=argc==1?"all":argv[1];
    if (argc>2 || (mode!="all" && mode!="small" && mode!="large")) return 2;
    init();
    if (mode!="large") small();
    if (mode!="small") large();
    std::cout<<"PASS "<<mode<<std::endl;
}
