from pathlib import Path
import subprocess,itertools,collections,random
ROOT=Path(__file__).parent
OUT=ROOT.parents[1]/'.tmp-slide-check'
def run(name,cases):
    exe=OUT/f'1031-{name}.exe'
    subprocess.run(['g++','-std=c++17','-O2',str(ROOT/f'{name}.cpp'),'-o',str(exe)],check=True)
    return subprocess.run([str(exe)],input=str(len(cases))+'\n'+'\n'.join(cases)+'\n',text=True,capture_output=True,check=True).stdout.split()
cases=[];expected=[]
for n in range(1,8):
    for a in itertools.product([-1,1],repeat=n):
        seen={a};q=collections.deque([a]);yes=False
        while q:
            v=q.popleft();yes|=sum(v)==0
            for i in range(n-1):
                w=list(v);w[i]*=-1;w[i+1]*=-1;w=tuple(w)
                if w not in seen:seen.add(w);q.append(w)
        cases.append(f'{n}\n'+ ' '.join(map(str,a)));expected.append('YES' if yes else 'NO')
assert run('A',cases)==expected
cases=[];params=[]
for n in range(1,10):
    for k in range(1,n+1):
        for m in range(1,10):cases.append(f'{n} {k} {m}');params.append((n,k,m))
out=iter(run('B',cases))
for n,k,m in params:
    flag=next(out);assert flag==('YES' if k<=m else 'NO')
    if flag=='YES':
        a=[int(next(out)) for _ in range(n)]
        best=min(r-l for l in range(n) for r in range(l+1,n+1) if sum(a[l:r])%m==0)
        assert best==k
cases=[];expected=[]
for n in range(1,6):
    for a in range(1<<n):
        dist={a:0};q=collections.deque([a])
        while q:
            v=q.popleft()
            for mask in range(1,1<<n):
                if (v&mask).bit_count()%2:
                    w=v^mask
                    if w not in dist:dist[w]=dist[v]+1;q.append(w)
        for b in range(1<<n):
            cases.append(f'{n}\n'+' '.join(str(a>>i&1) for i in range(n))+'\n'+' '.join(str(b>>i&1) for i in range(n)))
            expected.append(str(dist.get(b,-1)))
assert run('C',cases)==expected
random.seed(1031)
def brute_d(a):
    n=len(a);target=sorted(a)
    for k in range(2*n):
        par=list(range(n))
        def find(v):
            while par[v]!=v:v=par[v]
            return v
        for i in range(n):
            for j in range(i):
                if i^j<=k:par[find(i)]=find(j)
        groups=collections.defaultdict(list)
        for i in range(n):groups[find(i)].append(i)
        if all(sorted(a[i] for i in ids)==[target[i] for i in ids] for ids in groups.values()):return k
static=[];dynamic=[];s_exp=[];d_exp=[]
for _ in range(180):
    n=random.randrange(1,13);a=[random.randrange(1,15) for _ in range(n)]
    static.append(f'{n} 0\n'+' '.join(map(str,a)));s_exp.append(str(brute_d(a)))
    row=f'{n} 8\n'+' '.join(map(str,a));d_exp.append(str(brute_d(a)))
    for _ in range(8):
        p=random.randrange(n);x=random.randrange(1,15);a[p]=x
        row+=f'\n{p} {x}';d_exp.append(str(brute_d(a)))
    dynamic.append(row)
assert run('D1',static)==s_exp
assert run('D2',dynamic)==d_exp
params=[(n,k) for n in range(2,23) for k in range(n*n+1)]
out=iter(run('E',[f'{n} {k}' for n,k in params]))
for n,k in params:
    if k%2 or k<2*(n-1) or k>n*n//2:assert next(out)=='-1';continue
    g=[[] for _ in range(n)]
    for _ in range(n-1):
        u,v=int(next(out))-1,int(next(out))-1;g[u].append(v);g[v].append(u)
    total=0
    for s in range(n):
        dist=[-1]*n;dist[s]=0;q=collections.deque([s])
        while q:
            v=q.popleft()
            for u in g[v]:
                if dist[u]<0:dist[u]=dist[v]+1;q.append(u)
        assert min(dist)>=0;total+=dist[(s+1)%n]
    assert total==k,(n,k,total)
cases=[];expected=[]
for n,m in [(1,1),(1,5),(2,2),(2,3),(3,3)]:
    N=n*m
    for mask in range(1<<max(0,N-2)):
        cells=[1]+[(mask>>i)&1 for i in range(N-2)]+([1] if N>1 else [])
        paths=[]
        def dfs(v,path):
            if not cells[v]:return
            path=path|{v}
            if v==N-1:paths.append(path);return
            if v//m+1<n:dfs(v+m,path)
            if v%m+1<m:dfs(v+1,path)
        dfs(0,set())
        freq=collections.Counter(tuple(i for i,p in enumerate(paths) if v in p) for v in range(N))
        expected.append(str(sum(2**c-1 for c in freq.values())%998244353))
        cases.append(f'{n} {m}\n'+'\n'.join(''.join(map(str,cells[i*m:(i+1)*m])) for i in range(n)))
assert run('F',cases)==expected
print('PASS: A exhaustive n<=7; B small constructions; C exhaustive n<=5; D static/dynamic random; E all k for n<=22; F all endpoint-free grids up to 3x3.')
