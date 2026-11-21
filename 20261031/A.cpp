#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int t; cin>>t;
    while(t--){
        int n,s=0,x; cin>>n;
        for(int i=0;i<n;i++){cin>>x; s+=x;}
        cout<<(s%4==0 ? "YES\n" : "NO\n");
    }
}
