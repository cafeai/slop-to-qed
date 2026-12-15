// An extension-field witness is a monic relation for the unknown generator.
// Search in (F_p[T]/h) with h=T^k - sum f_i T^i using power-basis arithmetic.
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

#ifdef NDEBUG
#error Assertions are required for the verification
#endif

using U = std::uint64_t;
using Vector = std::array<U, 12>;
U q, p;
int k;
std::vector<U> factors;
Vector f, one, X;

// Every product before reduction has factors below p < 10^7.
// Reduce after each addition so that 64 bits suffice throughout.
Vector multiply(const Vector& x, const Vector& y) {
    std::array<U,24> a{};
    for (int i=0;i<k;i++) for (int j=0;j<k;j++)
        a[i+j]=(a[i+j]+x[i]*y[j])%p;
    for (int i=2*k-2;i>=k;i--) for (int j=0;j<k;j++)
        a[i-k+j]=(a[i-k+j]+a[i]*f[j])%p;
    Vector result{};
    for(int i=0;i<k;i++)result[i]=a[i];
    return result;
}

Vector power(Vector x, U e) {
    Vector y=one;
    while(e) {
        if (e&1) y=multiply(y,x);
        e>>=1;
        if (e) x=multiply(x,x);
    }
    return y;
}

// The encoded coefficient vector has digits f_0,...,f_{k-1} in base p.
// Exact order q-1 of X proves that all q-1 nonzero elements are units.
bool success(U code) {
    U n=code;
    for(int j=0;j<k;j++){f[j]=n%p;n/=p;}
    if (!f[0]) return false;
    Vector square=multiply(X,X);
    Vector plus=square, minus=square;
    plus[0]=(plus[0]+1)%p;
    minus[0]=(minus[0]+p-1)%p;
    if (plus==Vector{} || minus==Vector{})return false;
    // The only element of order two in a field is -1. This early
    // rejection can never discard a valid witness.
    Vector negOne{};
    negOne[0]=p-1;
    if (power(X,(q-1)/2)!=negOne)return false;
    for (U ell : factors) {
        U e=(q-1)/ell;
        Vector z=power(X,e);
        if (z==one || z==power(plus,e) || z==power(minus,e))return false;
    }
    return power(X,q-1)==one;
}

// A fixed integer sequence samples candidates without relying on any
// randomness assumption. If it fails, the program aborts for large q.
U next() {
    static U state = 0;
    state += 0x9e3779b97f4a7c15ULL;
    U z=state;
    z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
    z=(z^(z>>27))*0x94d049bb133111ebULL;
    return z^(z>>31);
}

int main() {
    one[0]=1;
    X[1]=1;
    std::string line;
    while(std::getline(std::cin,line)) {
        std::istringstream s(line);
        s>>q>>p>>k;
        assert(2<=k && k<=12 && 2<p && p<10000000);
        factors.clear();
        U d=q-1,ell;
        while(s>>ell){
            assert(ell>=2 && d%ell==0);
            factors.push_back(ell);
            while(d%ell==0)d/=ell;
        }
        assert(d==1 && factors.front()==2);
        U code=0;
        for (U i=1;i<(q<=5000?q:200001);i++) {
            U a=q<=5000?i:1+next()%(q-1);
            if(success(a)){code=a;break;}
        }
        if (!code) {
            if (q>5000) {
                std::cerr<<"Unresolved at "<<q<<'\n';
                return 1;
            }
            std::cerr<<"Exception "<<q<<'\n';
        }
        std::cout<<q<<','<<p<<','<<k<<','<<code<<'\n';
    }
}
