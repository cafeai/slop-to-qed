// Exact count of the two signs of every monic separable quadratic on generators.
// Compile with C++20 and feed cases.txt on standard input. No floating point.
#ifdef NDEBUG
#error Assertions must be enabled
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <tuple>
#include <vector>

using namespace std;
namespace {
struct Field {
    const int p,q;
    int degree = 1;
    array<int,4> reduction{};
    vector<int> gens;
    int radical = 1;
    vector<int> powers;
    vector<int> logs;
    vector<int> chi;

    // Digits in base p give coefficients in increasing degree.
    int add(int x,int y) const {
        if (degree==1) return (x+y)%p;
        int acc=0, place=1;
        for(int i=0;i<degree;++i,place*=p) {
            acc+=place*((x%p+y%p)%p);
            x/=p;
            y/=p;
        }
        return acc;
    }

    // Multiply representatives, using T^degree = reduction(T).
    int product(int x,int y) const {
        if(degree==1)return x*y%p;
        array<int,7> r{};
        for(int i=0;i<degree;++i,x/=p) {
            int z=y;
            for(int j=0;j<degree;++j,z/=p)
                r[i+j]=(r[i+j]+(x%p)*(z%p))%p;
        }
        for(int i=2*degree-2;i>=degree;--i)
            for(int j=0;j<degree;++j)
                r[i-degree+j]=(r[i-degree+j]+r[i]*reduction[j])%p;
        int result=0;
        for(int i=degree-1;i>=0;--i)result=result*p+r[i];
        return result;
    }

    Field(int q_,int p_):p(p_),q(q_),logs(q,-1),chi(q) {
        assert(3<=p && p<=q && q<=4621);
        for(int j=2;j*j<=p;++j)assert(p%j!=0);
        int n=p;
        while(n<q){n*=p; ++degree;}
        assert(n==q && degree<=4);
        if (degree==2) {
            // Least positive nonsquare in the prime subfield.
            vector<bool> square(p);
            for(int j=0;j<p;++j)square[j*j%p]=true;
            while(square[reduction[0]])++reduction[0];
        } else if(degree==3) {
            assert(p==3);
            reduction={1,1,0,0};
        } else if(degree==4) {
            assert(p==3);
            reduction={1,2,0,0};
        }
        // A complete cycle certifies the field and its generator, including
        // the asserted properties of the reduction polynomial.
        for(int g=1;g<q;++g) {
            int t=1;
            powers.clear();
            do {
                powers.push_back(t);
                t=product(t,g);
            } while(t!=1 && (int)powers.size()<q-1);
            if(t==1 && (int)powers.size()==q-1)break;
        }
        assert((int)powers.size()==q-1);
        for(int i=0;i<q-1;++i) {
            int x=powers[i];
            assert(x>0 && x<q && logs[x]==-1);
            logs[x]=i;
            chi[x]=(i%2 ? -1 : 1);
            if(gcd(i,q-1)==1)gens.push_back(x);
        }
        for(int j=2,u=q-1;j<=u;++j) if(u%j==0) {
            radical*=j;
            while(u%j==0)u/=j;
        }
    }

    void count() const {
        // Row z contains the signs of z+c for c ranging over the field.
        vector<int8_t> table(q*q);
        vector<int> minus(q);
        for(int z=0;z<q;++z)for(int c=0;c<q;++c) {
            const int y=add(z,c);
            table[z*q+c]=chi[y];
            if(!y)minus[z]=c;
        }
        // For b=0 or one representative of each nonzero coset under
        // multiplication by radical-th powers, count all c in one pass.
        vector<int> sums(q),zeros(q);
        auto best=tuple(q,0,0,0,0);
        for(int h=-1;h<radical;++h) {
            const int b=h<0 ? 0 : powers[h];
            fill(sums.begin(),sums.end(),0);
            fill(zeros.begin(),zeros.end(),0);
            for (int x:gens) {
                int z=add(product(x,x),product(b,x));
                ++zeros[minus[z]];
                const int8_t* row=&table[q*z];
                for(int c=0;c<q;++c)sums[c]+=row[c];
            }
            for(int c=0;c<q;++c) {
                if(product(b,b)==product(4%p,c))continue;
                int nonzero=int(gens.size())-zeros[c];
                assert(zeros[c]<=2 && abs(sums[c])<=nonzero && (nonzero+sums[c])%2==0);
                int pos=(nonzero+sums[c])/2,neg=nonzero-pos;
                best=min(best,tuple(min(pos,neg),b,c,pos,neg));
            }
        }
        auto [v,b,c,i,j]=best;
        cout<<q<<','<<p<<','<<gens.size()<<','<<v<<','<<b<<','<<c<<','<<i<<','<<j<<endl;
    }
};
} // namespace

int main() {
    int q=0,p=0,count=0;
    cout<<"q,p,primitive,minimum,b,c,positive,negative"<<endl;
    while(cin>>q>>p) {
        Field(q,p).count();
        ++count;
    }
    assert(cin.eof() && count==73);
}
