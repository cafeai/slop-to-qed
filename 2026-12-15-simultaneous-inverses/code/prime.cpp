#include "sieve.hpp"

// A small priority table speeds the search, but cannot affect correctness.
// The quadratic symbols of x, x²+1, x²−1 must be −1, +1, +1 respectively.
// Even if a lookup were to drop a valid witness, the run would abort
// unless another witness passes the full order tests. Never use the
// priority filter when claiming an exception.
struct Priority {
    U modulus;
    bool odd;
    std::vector<signed char> symbols;
    void set(U v) {
        odd=false;
        while (!(v&1)) {
            v/=2;
            odd=!odd;
        }
        modulus=v;
        symbols.resize(v);
        for (U i=0;i<v;i++) {
            U a=i,n=v;
            int sign=1;
            while(a){
                while(!(a&1)){
                    a/=2;
                    if(n%8==3 || n%8==5)sign=-sign;
                }
                if(a%4==3 && n%4==3)sign=-sign;
                U b=n%a;
                n=a;
                a=b;
            }
            symbols[i]=n==1?sign:0;
        }
    }
    int read(U p, int two) const {
        U ix=p%modulus;
        if (ix && p%4==3) ix=modulus-ix;
        return symbols[ix]*(odd?two:1);
    }
};
constexpr U width=320;
Priority hint[width][3];
void initPriorities() {
    for (U x=2;x<width;x++) {
        hint[x][0].set(x);
        hint[x][1].set(x*x+1);
        hint[x][2].set(x*x-1);
    }
}

// Montgomery products in the field candidate using R = 2^64. The modulus
// is odd and <2^61. The unsigned 64-bit Newton steps intentionally wrap.
struct Ring {
    U p, negInv, one, minus;
    explicit Ring(U n) : p(n) {
        U a = 1;
        for (int i=0; i<6; ++i) a *= 2 - p*a;
        assert(a*p == 1);
        negInv = -a;
        one = U((Wide(1)<<64)%p);
        minus = p-one;
    }
    U mul(U a, U b) const {
        Wide z = Wide(a)*b;
        U t = U(z)*negInv;
        U v = U((z + Wide(t)*p)>>64);
        return v < p ? v : v-p;
    }
    U add(U a,U b) const { return a+b < p ? a+b : a+b-p; }
    U power(U x,U m) const {
        U v = one;
        for (;m;m>>=1,x=mul(x,x)) if (m&1) v=mul(v,x);
        return v;
    }
    // A failed strong base test proves compositeness. Passing never counts
    // as evidence of primality in this algorithm.
    bool survives(unsigned a) const {
        if (a>=p) return true;
        U d=p-1;
        while (!(d&1)) d>>=1;
        U v=power(U((Wide(a)*one)%p),d);
        if (v==one || v==minus) return true;
        for (d*=2; d<p-1; d*=2) {
            v=mul(v,v);
            if (v==minus) return true;
        }
        return false;
    }
    bool works(U x) const {
        U xx=mul(x,x), plus=add(xx,one), minusPart=add(xx,minus);
        if (!plus || !minusPart) return false;
        for (int i=0;i<r;i++) {
            U d=(p-1)/q[i];
            U y=power(x,d);
            // Compare powers after clearing the denominator of x±1/x.
            if (y==one || power(plus,d)==y || power(minusPart,d)==y)
                return false;
        }
        // A unit of order p-1 certifies that p itself is prime.
        return power(x,p-1)==one;
    }
};

// The support of p-1 is exactly q[0],...,q[r-1].
void verify(U p) {
    tested++;
    Ring m(p);
    for (unsigned a : {2,3,5,7,11,13}) if (!m.survives(a)) return;
    int two=(p%8==3 || p%8==5)?-1:1;
    U z=m.one;
    for (U x=2; x<p && x<=10000; x++,z=m.add(z,m.one)) {
        if (p>10001 && x<width && (hint[x][0].read(p,two)!=-1 ||
            hint[x][1].read(p,two)!=1 || hint[x][2].read(p,two)!=1)) continue;
        U v=m.add(z,m.one);
        if (m.works(v)) {
            ++accepted;
            checksum+=p;
            maximumPrime=std::max(maximumPrime,p);
            if (x>maximumWitness) maximumWitness=x,witnessModulus=p;
            return;
        }
    }
    // Failure to find a witness is conclusive only after exhausting all
    // residues. Prove primality directly in this short range.
    if (p>10001) {
        std::cerr << "Unresolved candidate " << p << '\n';
        std::abort();
    }
    for (U d=2;d*d<=p;d++) if (p%d==0) return;
    exceptions.push_back(p);
}

int main() {
    initPriorities();
    std::vector<bool> composite(sieveLimit);
    for (U i=2;i<sieveLimit;i++) if (!composite[i]) {
        primes.push_back(i);
        for (U j=i*i;j<sieveLimit;j+=i) composite[j]=true;
    }
    std::cout<<"r,radicals,integers,successful_primes,prime_sum,max_prime,max_witness,example,max_factor\n";
    for (r=1;r<=14;r++) {
        radicals=tested=accepted=maximumWitness=witnessModulus=maximumPrime=lastFactor=0;
        checksum=0;
        walk(0,1,0);
        std::cout<<r<<','<<radicals<<','<<tested<<','<<accepted<<',';
        printInteger(checksum);
        std::cout<<','<<maximumPrime<<','<<maximumWitness<<','<<witnessModulus
                 <<','<<lastFactor<<std::endl;
    }
    std::sort(exceptions.begin(),exceptions.end());
    std::cerr<<"Exceptions:";
    for (U p:exceptions) std::cerr<<' '<<p;
    std::cerr<<'\n';
    const std::vector<U> expected={3,5,7,13,17,19,37,41,61,73,181,241,313,433};
    assert(exceptions==expected);
}
