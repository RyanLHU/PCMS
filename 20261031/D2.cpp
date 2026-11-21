#include <bits/stdc++.h>
using namespace std;
struct Node{int mn=INT_MAX,mx=INT_MAX,need=0;};
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int t; cin>>t;
    while(t--){
        int n,q,N=1; cin>>n>>q;
        while(N<n)N*=2;
        vector<Node> tr(2*N); vector<int> len(2*N,1);
        for(int i=0,x;i<n;i++){cin>>x;tr[N+i]={x,x,0};}
        auto pull=[&](int p){
            Node l=tr[2*p],r=tr[2*p+1];
            tr[p]={min(l.mn,r.mn),max(l.mx,r.mx),max(l.need,r.need)};
            if(l.mx>r.mn)tr[p].need=max(tr[p].need,len[p]/2);
        };
        for(int p=N-1;p;p--){len[p]=2*len[2*p];pull(p);}
        cout<<tr[1].need<<'\n';
        while(q--){
            int p,x;cin>>p>>x;p+=N;tr[p]={x,x,0};
            for(p/=2;p;p/=2)pull(p);
            cout<<tr[1].need<<'\n';
        }
    }
}
