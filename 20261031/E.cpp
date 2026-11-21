#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int t;cin>>t;
    while(t--){
        long long n,k;cin>>n>>k;
        if(k%2 || k<2*(n-1) || k>n*n/2){cout<<-1<<'\n';continue;}
        long long extra=k/2-(n-1);
        vector<int> group[2]; vector<pair<int,int>> edges;
        int id=1;
        for(int g=0;g<2;g++){
            int cnt=(g==0 ? (n-1)/2 : n/2);
            vector<int> path(1,0);
            for(int j=0;j<cnt;j++){
                int take=min<long long>(extra,path.size()-1);
                int v=id++;group[g].push_back(v);
                edges.push_back({path[take],v});extra-=take;
                if(take==(int)path.size()-1)path.push_back(v);
            }
        }
        vector<int> label(n);label[0]=1;
        int pos[2]={0,0};
        for(int x=2;x<=n;x++){
            int g=(x%2==0 ? 1 : 0);
            label[group[g][pos[g]++]]=x;
        }
        for(auto [u,v]:edges)cout<<label[u]<<' '<<label[v]<<'\n';
    }
}
