// Count ideals of Q times an h-element chain. Compile with g++ -O3 -std=c++17.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
using M = unsigned __int128;
vector<M> ideals, down;
int n;
void generate(int i, M forced) {
    while (i>=0 && ((forced>>i)&1)) --i;
    if (i<0) {ideals.push_back(forced); return;}
    generate(i-1,forced);
    generate(i-1,forced|down[i]);
}
void print(M x) {
    if(x>=10) print(x/10);
    cout << char('0'+x%10);
}
int main(){
    int height;
    while(cin>>n>>height) {
        assert(n>0 && n<=127 && height>0);
        down.assign(n,0); ideals.clear();
        for(int i=0;i<n;++i) {
            int j;
            while(cin>>j && j>=0){
                assert(j<=i);
                down[i]|= M(1)<<j;
            }
            assert(down[i]>>i==1);
        }
        generate(n-1,0);
        assert(is_sorted(ideals.begin(),ideals.end()));
        size_t N=ideals.size();
        vector<M> f(N,1);
        for(int step=1;step<height;++step) {
            for(int j=0;j<n;++j) {
                M bit=M(1)<<j;
                size_t k=0;
                for(size_t i=0;i<N;++i) {
                    if(!(ideals[i]&bit)) continue;
                    M v=ideals[i]^bit;
                    while(ideals[k]<v) ++k;
                    if(ideals[k]==v){
                        M w=f[i]+f[k]; assert(w>=f[i]); f[i]=w;
                    }
                }
            }
        }
        M result=0;
        for(M x:f){M w=x+result;assert(w>=result);result=w;}
        cout<<N<<" ";print(result);cout<<endl;
    }
}
