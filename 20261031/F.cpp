#include <bits/stdc++.h>
using namespace std;
struct Dom{
    int L; vector<vector<int>> up; vector<int> depth;
    Dom(int n,int root):L(1),depth(n){
        while((1<<L)<=n)L++;
        up.assign(L,vector<int>(n,root));
    }
    void add(int v,int p){
        depth[v]=depth[p]+1;up[0][v]=p;
        for(int j=1;j<L;j++)up[j][v]=up[j-1][up[j-1][v]];
    }
    int lca(int a,int b){
        if(depth[a]<depth[b])swap(a,b);
        int d=depth[a]-depth[b];
        for(int j=0;j<L;j++)if(d>>j&1)a=up[j][a];
        if(a==b)return a;
        for(int j=L-1;j>=0;j--)if(up[j][a]!=up[j][b])
            a=up[j][a],b=up[j][b];
        return up[0][a];
    }
};
const int MOD=998244353;
void solve(){
    int n,m;cin>>n>>m;int N=n*m;
    vector<string>s(n);for(auto &r:s)cin>>r;
    vector<char>from(N),to(N),active(N);
    for(int i=0;i<n;i++)for(int j=0;j<m;j++){
        int v=i*m+j;
        from[v]=s[i][j]=='1' && (v==0 ||
            (i && from[v-m]) || (j && from[v-1]));
    }
    for(int i=n-1;i>=0;i--)for(int j=m-1;j>=0;j--){
        int v=i*m+j;
        to[v]=s[i][j]=='1' && (v==N-1 ||
            (i+1<n && to[v+m]) || (j+1<m && to[v+1]));
    }
    int z=0;vector<int>pow2(N+1,1);
    for(int v=0;v<N;v++){
        active[v]=from[v]&&to[v];z+=!active[v];
        pow2[v+1]=2LL*pow2[v]%MOD;
    }
    vector<vector<int>>g(N),rg(N);
    auto edge=[&](int v,int p){g[v].push_back(p);rg[p].push_back(v);};
    for(int rev=0;rev<2;rev++){
        int root=rev?N-1:0;Dom dom(N,root);
        for(int step=0;step<N;step++){
            int v=rev?N-1-step:step;
            if(!active[v] || v==root)continue;
            int i=v/m,j=v%m,p=-1;
            auto use=[&](int u){
                if(active[u])p=(p==-1?u:dom.lca(p,u));
            };
            if(!rev){if(i)use(v-m);if(j)use(v-1);}
            else{if(i+1<n)use(v+m);if(j+1<m)use(v+1);}
            dom.add(v,p);edge(v,p);
        }
    }
    vector<char>seen(N);vector<int>order;
    for(int root=0;root<N;root++)if(active[root]&&!seen[root]){
        vector<pair<int,int>>st;st.push_back({root,0});seen[root]=1;
        while(!st.empty()){
            int v=st.back().first;
            int &it=st.back().second;
            if(it==(int)g[v].size()){order.push_back(v);st.pop_back();}
            else{
                int u=g[v][it++];
                if(!seen[u]){seen[u]=1;st.push_back({u,0});}
            }
        }
    }
    fill(seen.begin(),seen.end(),0);
    long long ans=pow2[z]-1;
    reverse(order.begin(),order.end());
    for(int root:order)if(!seen[root]){
        int cnt=0;vector<int>st(1,root);seen[root]=1;
        while(!st.empty()){
            int v=st.back();st.pop_back();cnt++;
            for(int u:rg[v])if(!seen[u]){seen[u]=1;st.push_back(u);}
        }
        ans=(ans+pow2[cnt]-1)%MOD;
    }
    cout<<ans<<'\n';
}
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    int t;cin>>t;while(t--)solve();
}
