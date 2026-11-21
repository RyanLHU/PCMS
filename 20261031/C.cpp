#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int t; cin>>t;
    while(t--){
        int n; cin>>n; vector<int>a(n),b(n);
        for(int &x:a)cin>>x;
        for(int &x:b)cin>>x;
        if(a==b){cout<<0<<'\n'; continue;}
        int sa=0,sb=0,c=0;
        for(int i=0;i<n;i++){
            sa+=a[i]; sb+=b[i];
            if(a[i]!=b[i])c+=a[i];
        }
        if(sa==0 || sb==n)cout<<-1<<'\n';
        else cout<<(c%2 ? 1 : 2)<<'\n';
    }
}
