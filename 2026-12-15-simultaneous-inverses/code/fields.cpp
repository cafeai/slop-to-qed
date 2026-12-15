#include "sieve.hpp"

// For q=p^k with k>=3 the prime p is below 2^21 because q<=2^61.
// Precompute these powers and use an exact square test at exponent two.
#include <cmath>
#include <unordered_map>
std::unordered_map<U,U> high;
void initialize() {
    constexpr U limit=U(1)<<61;
    for(U p:primes) {
        if(p==2) continue;
        if(p>(U(1)<<21)) break;
        for(U v=p*p*p;v<limit;) {
            high[v]=p;
            if(v>limit/p)break;
            v*=p;
        }
    }
}
void verify(U a) {
    tested++;
    U p=0,k=0;
    auto it=high.find(a);
    if(it!=high.end()) {
        p=it->second;
        for(U n=a;n>1;n/=p)k++;
    } else {
        if(a%8!=1)return;
        U b=U(std::sqrt(double(a)));
        while(b*b>a)b--;
        while((b+1)*(b+1)<=a)b++;
        if(b*b!=a)return;
        for(U d:primes) {
            if(d*d>b)break;
            if(b%d==0)return;
        }
        p=b;k=2;
    }
    assert(p>=3 && k>=2);
    std::cout<<a<<' '<<p<<' '<<k;
    for(int j=0;j<r;j++)std::cout<<' '<<q[j];
    std::cout<<'\n';
}
int main() {
    std::vector<bool> composite(sieveLimit);
    for (U i=2;i<sieveLimit;i++) if (!composite[i]) {
        primes.push_back(i);
        for (U j=i*i;j<sieveLimit;j+=i) composite[j]=true;
    }
    initialize();
    for(r=1;r<=14;r++) {
        walk(0,1,0);
        std::cerr<<"r="<<r<<" cumulative candidates="<<tested<<"\n";
    }
}
