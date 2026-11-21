#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int t; cin>>t;
    while(t--){
        int n,q; cin>>n>>q; vector<int>a(n);
        for(int &x:a)cin>>x;
        if(is_sorted(a.begin(),a.end())){cout<<0<<'\n';continue;}
        for(int k=1;;k*=2){
            int prev=INT_MIN; bool ok=true;
            for(int l=0;l<n;l+=2*k){
                int lo=INT_MAX,hi=INT_MIN;
                for(int i=l;i<min(n,l+2*k);i++)
                    lo=min(lo,a[i]),hi=max(hi,a[i]);
                if(prev>lo)ok=false;
                prev=hi;
            }
            if(ok){cout<<k<<'\n';break;}
        }
    }
}
