from pathlib import Path
import base64,re
import textwrap

ROOT=Path(__file__).parent
slides=[]
def add(title,body,topic='overview'):
    slides.append(f'<!-- _class: {topic} -->\n\n## {title}\n\n'+textwrap.dedent(body).strip())
def code(title,src,topic):
    lines=src.strip().splitlines()
    for i in range(0,len(lines),19):
        add(title+(f' · {i//19+1}' if len(lines)>19 else ''),'```cpp\n'+'\n'.join(lines[i:i+19])+'\n```',topic)
def savecpp(name,body):
    src='#include <bits/stdc++.h>\nusing namespace std;\n'+textwrap.dedent(body).strip()+'\n'
    (ROOT/(name+'.cpp')).write_text(src,encoding='utf-8')
    return src

add('Round 1111｜從不變量到支配關係','''
# Codeforces 2247
2026.10.31 · PCMS 競程課程

A → B → C → D1 → D2 → E → F

每題依序：題意 → 提示 → 同一例子的圖解 → 證明 → C++ → 複雜度。

[題目與官方題解](https://codeforces.com/blog/entry/155337)
''','lead')
add('這組題目需要甚麼知識？','''
| 題目 | 核心知識 | 學習目標 |
| --- | --- | --- |
| A Zero Sum | 模 4 不變量、逐位構造 | 必要條件也要證明充分 |
| B Yet Another Constructive | 前綴和、鴿籠原理、週期 | 同時保證存在與不存在 |
| C Inversion of a Subsequence | 奇偶性、分類討論 | 證明最優答案至多 2 |
| D1 / D2 XOR Sorting | 位元、連通分量、線段樹 | 靜態結構延伸至動態維護 |
| E Build a Tree | 邊貢獻、重心、貪心構造 | 把距離和化成深度和 |
| F Paths on a Grid | DAG DP、支配樹、LCA、SCC | 路徑集合的等價分類 |
''')
add('先備與上課路線','''
- A–C：陣列、前綴和、取模、基本證明；建議先自行思考提示。
- D1：二進位與 XOR；D2 再加入線段樹的合併操作。
- E：樹的唯一路徑、子樹大小、貪心的可達範圍。
- F：先懂 DAG、LCA 倍增與 SCC；屬進階延伸。

**每次進入新題會明確更換例子；D1 → D2 沿用同一陣列。**
''')
add('A｜題意與固定例子','''
陣列只含 −1 與 1。一次操作：選相鄰兩格，同時變號。
問能否讓總和為 0；只輸出 YES / NO。

本題全程使用：**[1, 1, 1, 1]**。

```text
下標      1   2   3   4       總和
操作前    1   1   1   1         4
翻 2,3    1  -1  -1   1         0
```
提示：別搜尋所有操作，先觀察一次操作如何改變總和。
''','a')
add('A｜總和的模 4 不變','''
| 選中的兩格 | 變號後 | 總和變化 |
| --- | --- | --- |
| 1, 1 | −1, −1 | −4 |
| 1, −1 | −1, 1 | 0 |
| −1, −1 | 1, 1 | +4 |

所以 **S mod 4 永遠不變**；目標 0 的餘數是 0。

固定例子的 S = 4，通過必要條件；下一頁證明必定可行。
''','a')
add('A｜為何條件也充分？','''
從左至右，令前 n−1 格成為 **1, −1, 1, −1, …**。
第 i 格若不對，就翻 i 與 i+1；不會破壞已固定的前綴。

```text
[1, 1, 1, 1] → 翻 2,3 → [1, -1, -1, 1]
             → 翻 3,4 → [1, -1,  1,-1]
```

前綴和絕對值 ≤ 1，最後一格絕對值 = 1，因此最終 |S| ≤ 2。
又 S 仍被 4 整除，範圍內只有 **0** 符合。故答案恰為 S % 4 == 0。
''','a')
A=savecpp('A',r'''
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int t; cin>>t;
    while(t--){
        int n,s=0,x; cin>>n;
        for(int i=0;i<n;i++){cin>>x; s+=x;}
        cout<<(s%4==0 ? "YES\n" : "NO\n");
    }
}
''')
code('A｜完整 C++17',A,'a')
add('A｜檢查與延伸','''
- 時間 O(n)，額外空間 O(1)；不需要真的執行構造。
- n 為奇數時，奇數個 ±1 的和必為奇數，程式自然輸出 NO。
- [1,1] 的和為 2：即使 n 是偶數，也不一定可行。
- 練習：固定例子的兩次操作為何足以證明可行，卻不是最少操作？

下一題改成正整數陣列：重點從「操作不變」轉到「控制所有短區間」。
''','a')
add('B｜題意與固定例子','''
給 n,k,m，構造 n 個正整數，使「和可被 m 整除的非空連續子陣列」
的**最短長度恰好為 k**。無解輸出 NO。

固定使用 **n=8, k=3, m=5**。

```text
想要：存在長度 3 的合法區間
同時：所有長度 1、2 的區間都不合法
```

提示 1：如果 k > m，前 m 格的前綴和會發生甚麼事？
提示 2：能否讓每個長度 k 的滑動視窗總和都一樣？
''','b')
add('B｜無解來自鴿籠原理','''
若 k > m，因 k ≤ n，可以取前 m 個數。
考慮 **P₀=0, P₁,…,Pₘ** 的模 m 餘數。

```text
m+1 個前綴  →  只有 m 種餘數
          P_l ≡ P_r (mod m), l < r
          P_r − P_l ≡ 0 (mod m)
```

產生長度 r−l ≤ m < k 的合法區間，與最短長度 k 矛盾。
因此 **k ≤ m 是必要條件**。注意一定要包含空前綴 P₀。
''','b')
add('B｜週期構造圖解','''
重複長度 k 的區塊：**[m−k+1, 1, …, 1]**。
本例得到 [3,1,1,3,1,1,3,1]。

```text
下標     0 1 2 3 4 5 6 7
數值     3 1 1 3 1 1 3 1
視窗 ① [3 1 1]             和 = 5
視窗 ②   [1 1 3]           和 = 5
視窗 ③     [1 3 1]         和 = 5
```

長度 1 的和只有 1、3；長度 2 的和只有 2、4。都不是 5 的倍數。
''','b')
add('B｜同時證明兩件事','''
1. 週期為 k，任意 k 個連續位置恰有一個大數 m−k+1。
   故每個長度 k 視窗總和 = m，確實存在合法區間。
2. 任意長度 ℓ < k 的區間至多含一個大數。
   若含大數，和 ≤ m−k+ℓ < m；否則和 = ℓ < k ≤ m。
3. 因所有數皆正，短區間和一定落在 **(0,m)**，不可能整除 m。

邊界：k=1 時每格填 m；k=m 時每格填 1。
時間 O(n)，額外空間 O(1)。
''','b')
B=savecpp('B',r'''
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int t; cin>>t;
    while(t--){
        int n,k; long long m; cin>>n>>k>>m;
        if(k>m){cout<<"NO\n"; continue;}
        cout<<"YES\n";
        for(int i=0;i<n;i++)
            cout<<(i%k==0 ? m-k+1 : 1)<<" \n"[i==n-1];
    }
}
''')
code('B｜完整 C++17',B,'b')
add('C｜題意與固定例子','''
本題換成 0/1 陣列 a,b。一次可以選任意非空子序列，
但所選位置在**操作前的 1 的數量必須為奇數**，再全部翻轉。
求 a 變成 b 的最少操作數，無解為 −1。

固定使用 **a=[1,0,1,0] → b=[0,1,0,1]**。

提示：若只操作一次，哪些位置必須選？
答案：恰好是不同的位置集合 D，不能多翻或少翻任何一格。
''','c')
add('C｜先排除 0 與無解','''
按此順序判斷：

| 條件 | 結果 | 理由 |
| --- | --- | --- |
| a=b | 0 | 已經完成，即使 a 全 0 或 b 全 1 |
| a 全 0 | −1 | 沒有任何奇數和子序列 |
| b 全 1 | −1 | 最後一次翻的位置原本須全 0，和為偶數 |

固定例子不屬於上述情況。不同位置 D={1,2,3,4}，
其中 a 的 1 有兩個，為偶數，所以**不可能只用一次**。
''','c')
add('C｜兩次操作的可視化','''
沿用 a=[1,0,1,0]，目標 b=[0,1,0,1]。

```text
          1  2  3  4       選中的操作前總和
開始      1  0  1  0
選 {1}    ↓                         1（奇）
中間      0  0  1  0
選 {2,3,4}   ↓  ↓  ↓                1（奇）
終點      0  1  0  1
```

一次不行、兩次可行，故最優答案是 **2**。
接著證明這不是只對本例成立。
''','c')
add('C｜兩次上界：D 中有 1','''
設 c 是 D 裡原本為 1 的數量。c 為奇數就直接翻 D，答案 1。

現在 c 為正偶數，所以 c ≥ 2。取 D 中一個 aᵢ=1：

- 第一次只翻 {i}，選中和為 1。
- 第二次翻 D\{i}，這些位置尚未改過，選中和為 c−1，仍為奇數。
- 每個錯誤位置恰好翻一次，其他位置不動，故得到 b。

固定例子 c=2，正是上一頁的 {1} 與 {2,3,4}。
''','c')
add('C｜兩次上界：D 中沒有 1','''
這是新的**證明分支**：所有錯誤位置都要 0→1。
因 a 不全 0，存在一致的 1 位置 q；因 b 不全 1，存在一致的 0 位置 p。

```text
                   D 的每格     p     q
起初                  0        0     1
翻 D∪{p,q}            1        1     0   （所選和 1）
翻 {p,q}              1        0     1   （所選和 1）
```

借用 p,q 再恢復，所有情況都涵蓋。額外位置是為了證明上界，程式不必輸出操作。
''','c')
C=savecpp('C',r'''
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
''')
code('C｜完整 C++17',C,'c')
add('C｜把證明翻成判斷流程','''
```text
a=b？ ─是→ 0
  否
a 全 0 或 b 全 1？ ─是→ -1
  否
D 裡原本的 1 是奇數個？ ─是→ 1
  否 → 2
```

時間 O(n)，空間 O(n)。不要把「所選位置個數為奇數」誤當成合法條件。
下一題更換為正整數排序問題；從此 D1、D2 都使用同一組零基下標。
''','c')
add('D1｜題意與固定例子','''
下標從 **0** 開始。可交換 i,j 的條件是 **i XOR j ≤ k**。
求能把陣列排成非遞減的最小 k。D1 沒有更新（輸入仍有 q=0）。

固定使用 **a=[2,5,3,4,1,6]**。

```text
下標       0   1   2   3   4   5
二進位   000 001 010 011 100 101
數值       2   5   3   4   1   6
```

提示：畫圖，把「允許直接交換」的下標連邊。連通分量內能做到甚麼？
''','d')
add('D1｜交換圖與連通分量','''
沿路交換可以把任意值搬到同一連通分量的任意位置。
事實上，連通圖的邊交換可生成該分量的所有排列。

```text
k=1：  0──1     2──3     4──5
k=2：  0──1             4──5
       │  │
       2──3
k=4：  再接上 0──4、1──5，六點全部連通
```

因此不必規劃每一步排序操作，只要找出值可以在哪些位置之間流動。
''','d')
add('D1｜為何答案是 0 或 2 的冪？','''
對 2ᵇ ≤ k < 2ᵇ⁺¹，合法邊不能改變下標中高於 b 的位元。
因此跨不過長度 **2ᵇ⁺¹** 的對齊區塊邊界。

另一方面，XOR 等於 1,2,…,2ᵇ 的單一位元邊已可連通區塊。
最後一塊即使不完整，也可反覆清除置位走到該塊起點。

所以同一範圍內增加 k 不會改變連通分量；最小可行值只能是左端點。
**已排序則 k=0；否則依序試 1,2,4,8,…。**
''','d')
add('D1｜在固定例子測試區塊','''
| k | 可重排的對齊區塊 | 各塊排序之後 | 可行？ |
| --- | --- | --- | --- |
| 0 | 每格獨立 | 2,5,3,4,1,6 | 否 |
| 1 | [2,5] [3,4] [1,6] | 2,5 / 3,4 / 1,6 | 否 |
| 2 | [2,5,3,4] [1,6] | 2,3,4,5 / 1,6 | 否 |
| 4 | [2,5,3,4,1,6] | 1,2,3,4,5,6 | 是 |

兩個相鄰塊能接起來，恰好需要 **左塊最大值 ≤ 右塊最小值**。
只掃描 min/max 就能檢查，不需要真的排序每一塊。
''','d')
D1=savecpp('D1',r'''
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
''')
code('D1｜完整 C++17',D1,'d')
add('D2｜沿用 D1，加上修改','''
D1 每次檢查 O(n)，總計 O(n log n)。D2 有最多 10⁶ 次單點修改，
不能每次重掃。長度為 2 的冪的對齊區塊，正好就是線段樹節點。

沿用 **[2,5,3,4,1,6]**，再依序：

```text
初始                 [2,5,3,4,1,6] → 4
更新下標 1 為 2      [2,2,3,4,1,6] → 4
更新下標 4 為 5      [2,2,3,4,5,6] → 0
```

修改是永久的；第二次修改從第一次修改後的狀態繼續。
''','d')
add('D2｜每個節點儲存甚麼？','''
節點資訊 **(mn,mx,need)**：最小值、最大值、排好此段所需的最小 k。
葉子只有一個值，need=0。區間長度為 len 時：

```text
                    父節點 [0,8)
                 /                  \
       左 [0,4)                      右 [4,8)
       mn=2,mx=5,need=2              mn=1,mx=∞,need=0
```

先取 need=max(L.need,R.need)。若 L.mx > R.mn，必須跨左右半區，
再取 need=max(need,len/2)。本例根節點得到 **4**。
''','d')
add('D2｜合併公式為何正確？','''
- 若 L.mx ≤ R.mn，左右各自排好就已全段有序，所需 k 是兩子答案最大值。
- 若 L.mx > R.mn，存在跨半區的逆序。任何 k < len/2 都不能跨該界，故不行。
- k=len/2 時整段已連通，必可重排，所以這個下界能達到。

初始左半 [2,5,3,4] 的 need=2；右半 [1,6,∞,∞] 的 need=0。
第一次更新只把左半 need 改成 0，但根的 4>1，根仍為 4。
第二次更新後根的 4≤5，左右 need 都為 0，根變成 **0**。
''','d')
add('D2｜補值與更新路徑','''
把長度補成 2 的冪：本例補成 [2,5,3,4,1,6,∞,∞]。
∞ 比所有合法值大，已在最右側，不會引入新的逆序。

```text
更新 a[4]=5：
[4,5) → [4,6) → [4,8) → [0,8)
   5       (5,6,0)  (5,∞,0)    (2,∞,0)
```

只更新 O(log n) 個祖先；建樹 O(n)，總時間 O(n+q log n)，空間 O(n)。
實作使用 INT_MAX 當 ∞，輸入值最多 10⁹；原始下標不用減 1。
''','d')
D2=savecpp('D2',r'''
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
''')
code('D2｜完整 C++17',D2,'d')
add('E｜題意與固定例子','''
現在換成樹。給 n,k，輸出 n−1 條邊，使環狀標號的距離和為 k：
**dist(1,2)+dist(2,3)+…+dist(n,1)=k**。

固定例子 **n=6, k=14**。距離以邊數計，不能直接把所有數字連成鏈就算完成。

提示順序：
1. 每條邊在 1→2→…→n→1 的整段行走中被穿越幾次？
2. 能否選一個根，讓每一段距離都等於兩端深度和？
3. 先造形狀，再安排標號，會比較容易嗎？
''','e')
add('E｜偶數、下界與上界','''
刪一條邊會把樹分成兩側；環狀行走每次進入一側，必須再離開。
所以每條邊的貢獻為正偶數：**k 偶數，且 k ≥ 2(n−1)**。

選重心作根，每個子樹大小 ≤ ⌊n/2⌋。總距離和 ≤ 2Σdepth。
大小 s 的子樹深度和至多 1+…+s（排成鏈時達到）。
在子樹容量上限下，把大小集中成 ⌊n/2⌋ 與 ⌈n/2⌉−1 最大。

故 **k ≤ ⌊n²/2⌋**。本例可行範圍為 10,12,14,16,18。
下一頁給出可達到所有範圍內偶數的構造。
''','e')
add('E｜為什麼要分兩組？','''
**目的：讓每一段 1→2→…→n→1 都經過根 R。**

若兩點同分支，距離可能小於深度和：本例 d(3,5)=1，但深度和為 3。
所以不能只控制深度，還要安排標號，保證每段距離都等於深度和。

把根以外的點分 A、B 兩組；**組間只能經根相連**，再交替標號：

```text
標號：1 → 2 → 3 → 4 → 5 → 6 → 1
組別：R → B → A → B → A → B → R
```

每段都經根，每個深度被算兩次，故 **k = 2Σdepth**。
一般大小為 c₀=⌊(n−1)/2⌋、c₁=⌈(n−1)/2⌉，剛好容納奇、偶標號。
''','e')
add('E｜逐點選深度的貪心','''
先用星形作基準：深度和 n−1=5；目標 k/2=7，故 **extra=2**。

在每組保存一條目前最深的鏈 path，path[0]=R。
新增頂點時，設鏈最大深度 h：

```text
take = min(extra,h)
新頂點接到 path[take]，深度為 take+1
extra -= take
若延伸了最深鏈，就把新頂點加入 path
```

若剩餘 extra 足夠，就持續延長鏈；第一次不夠時恰好花完剩餘量，
之後都接根。容量 s 的一組最多花 0+1+…+(s−1)，
兩組合計恰好覆蓋星形到上界之間的所有整數額外深度。
''','e')
add('E｜本例的形狀與標號','''
本例暫時頂點的邊：R–A₁、A₁–A₂、R–B₁、B₁–B₂、R–B₃。
把 R 標成 1，兩組交替安排 **B,A,B,A,B → 2,3,4,5,6**。

```text
       5                  A 組：3,5
       │
       3                  B 組：2,4,6
       │
       1──2──4            深度：1:0, 2:1, 3:1,
       │                        4:2, 5:2, 6:1
       6
```

相鄰標號都在不同組，或包含根。因此路徑一定經根，距離等於深度和。
''','e')
add('E｜用同一棵樹驗算','''
| 標號對 | 路徑 | 距離 |
| --- | --- | --- |
| 1→2 | 1–2 | 1 |
| 2→3 | 2–1–3 | 2 |
| 3→4 | 3–1–2–4 | 3 |
| 4→5 | 4–2–1–3–5 | 4 |
| 5→6 | 5–3–1–6 | 3 |
| 6→1 | 6–1 | 1 |

總和 **1+2+3+4+3+1=14**，等於 2Σdepth。
兩組可能各自有多棵接根的分支，但不同組之間的路徑仍必經根。
''','e')
E=savecpp('E',r'''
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
''')
code('E｜完整 C++17：兩組深度構造',E,'e')
add('E｜複雜度與實作檢查','''
- 本課程用兩組交替標號，將一般重心子樹排程簡化成固定順序。
- 每個頂點建一次、標號一次，時間 O(n)，空間 O(n)。
- n² 及 k 必須使用 long long；n=200000 時已超過 int。
- n=2 自然得到唯一一條邊，k 只能為 2。
- 先驗證偶數與上下界，再構造；最後輸出的是標號後的邊。

下一題更換為網格，目標由構造轉成「計算具有相同路徑行為的格子集合」。
''','e')
add('F｜題意與固定網格','''
1 是可通行格、0 是障礙。路徑只能向右或向下，從左上 S 到右下 T。
非空集合 X 是 good：每條完整路徑，只要經過 X 任一格，就必須經過 X 全部。
**集合可以包含障礙格。** 答案取模 998244353。

```text
S  B  #       原始網格 110
D  E  F                111
#  H  T                011
```

全程沿用這個 3×3 例子。提示：給每格列出「哪些完整路徑經過它」。
''','f')
add('F｜列出本例所有完整路徑','''
| 路徑 | 經過的格子 |
| --- | --- |
| P₁ | S,B,E,F,T |
| P₂ | S,B,E,H,T |
| P₃ | S,D,E,F,T |
| P₄ | S,D,E,H,T |

```text
S → B        B 或 D 是前半選擇
↓   ↓
D → E → F    E 是必經瓶頸
    ↓   ↓
    H → T    F 或 H 是後半選擇
```
障礙格不在任何完整路徑；本例沒有額外的不可達可通行格。
''','f')
add('F｜路徑集合就是等價類','''
令 P(v) 為經過格子 v 的完整路徑集合。good 集合內任兩格必有 P(u)=P(v)。

| 格子 | P(v) | 類別大小 |
| --- | --- | --- |
| S,E,T | {P₁,P₂,P₃,P₄} | 3 |
| B / D | {P₁,P₂} / {P₃,P₄} | 各 1 |
| F / H | {P₁,P₃} / {P₂,P₄} | 各 1 |
| 兩個 # | 空集合 | 2 |

大小 c 的類別可貢獻 2ᶜ−1 個非空子集，不能混選不同類別。
本例答案 **(2³−1)+4(2¹−1)+(2²−1)=14**。
''','f')
add('F｜先做雙向可達性','''
### 先找出「沒有任何完整路徑經過」的格子
上一頁按 P(v) 分類；先處理最容易找出的 **P(v)=空集合** 這一類。

| 要檢查什麼？ | 記錄 | 如何計算？（障礙一律為 false） |
| --- | --- | --- |
| S 能走到 v 嗎？ | from[v] | 從 S 往右、往下掃；看上方或左方能否到達 |
| v 能走到 T 嗎？ | to[v] | 從 T 倒著掃；看下方或右方能否走到 T |

**兩項都成立，才能接成 S→v→T：active[v] = from[v] && to[v]。**
只有第一項不夠：走得到 v，仍可能從 v 走不到終點。

本例七個可走格都 active；兩個 # 都不 active，P(v) 都是空集合。
這兩格可選「上方 #」、「下方 #」、「兩格一起」，先計入 **2²−1=3**。

接下來只對七個 active 格子分類；若沒有完整路徑，所有 nm 格都屬空集合類，答案為 2ⁿᵐ−1。
''','f')
add('F｜支配樹：必經的前綴','''
u 支配 v：所有 S→v 路徑都經過 u。
將每格的「最近必經祖先」當父親，就得到以 S 為根的支配樹。

```text
前向支配樹：       S
                / | \
               B  D  E
                    /|\
                   F H T
```

B,D 的父親都是 S；E 有前驅 B,D，所以父親是 **LCA(B,D)=S**。
T 的前驅是 F,H，父親是 **LCA(F,H)=E**。
''','f')
add('F｜為何父親是前驅的 LCA？','''
所有到 v 的路徑最後都從某個前驅進入。
所以 v 的嚴格支配者，正是所有前驅的共同支配祖先。

- 只有一個有效前驅 p：每條路徑都經過 p，父親就是 p。
- 有兩個前驅 p,q：兩條祖先鏈的最近交點是 LCA(p,q)。
- 按列、行順序建立，左與上已處理，LCA 可用倍增即時查詢。

本例 E 的 B 與 D 可以二選一，所以 B、D 都不是 E 的支配者；
共同祖先 S 才是最近必經點。
''','f')
add('F｜反向支配樹與蘊含圖','''
把方向反過來，從 T 建立另一棵支配樹。
它描述所有 v→T 路徑上必經的格子：本例 S 的反向父親是 E，E 的是 T。

對每格 v，連邊到它的前向父親與反向父親。
**v→u 的意思：經過 v 的完整路徑，必然也經過 u。**

```text
S ⇄ E ⇄ T     （兩個方向都有蘊含）
B → S,E       D → S,E
F → E,T       H → E,T
```

S,E,T 互相可達，恰好是一個 SCC；其他 active 格子各自成類。
''','f')
add('F｜SCC：把互相可達的點分成一組','''
### SCC＝強連通分量（Strongly Connected Component）
在有方向的圖中，把**沿箭頭能互相到達的點，盡可能放進同一組**。
「到達」可以走多條邊，不必有直接相連的箭頭；單獨一點也可以成一組。

```text
本例的蘊含圖：S ⇄ E ⇄ T
S 能經 E 到 T；T 也能經 E 回 S → {S,E,T} 是同一個 SCC
```

**這是「必經關係」的箭頭，不是網格允許行走的方向。**
S→E 表示「經過 S 的完整路徑一定經過 E」，不是允許從 S 一步走到 E。

### 為什麼這樣分組能用來計數？
沿箭頭 u→v，代表經過 u 就必經 v；若能互相到達，兩格便總是一起出現，P(u)=P(v)。
反過來，若兩個 active 格總是一起出現，較早的格必在較晚者的前向父鏈，較晚者必在較早者的反向父鏈，所以也能互相到達。

因此 **SCC 正好找出 active 格子的等價類**；下一頁用 {S,E,T} 算出 7 個非空選法。

<!-- 證明補充：若 u 在 v 之前而某條 S→v 前綴避開 u，接上 v→T 就違反 P(u)=P(v)。同理，任何 u→T 後綴都必經 v。只連最近父親即可，其他必經祖先可由父鏈到達。 -->
''','f')
add('F｜完整演算法與成本','''
1. 雙向 DP，分離 active 與空集合類別，先加 2ᶻ−1。
2. 正向、反向各建支配樹；每格加入最多兩條蘊含邊。
3. 求蘊含圖 SCC，每個大小 c 貢獻 2ᶜ−1。

令 V=nm。倍增建樹 O(V log V)，SCC O(V)，空間 O(V log V)。
本例 z=2，SCC 大小 3,1,1,1,1，結果再次得到 **14**。

接下來的完整程式分成 LCA、可達性、支配邊、迭代 SCC 四部分。
使用顯式堆疊，避免 10⁶ 格深鏈造成遞迴堆疊溢位。
''','f')
F=savecpp('F',r'''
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
''')
code('F｜完整 C++17（依序接續）',F,'f')
add('總結｜遇到新題時先問甚麼？','''
| 題目 | 可帶走的提問 |
| --- | --- |
| A | 一次操作改變了甚麼？哪些餘數保持不變？ |
| B | 怎樣排除所有更短區間？前綴餘數是否必然重複？ |
| C | 一次操作是否唯一？能否證明很小的答案上界？ |
| D1 → D2 | 可交換圖的連通分量是甚麼？其資訊能否合併？ |
| E | 能否把全域距離轉成每條邊或每個深度的貢獻？ |
| F | 能否用等價類取代枚舉集合？誰是路徑必經點？ |
''')
add('練習與來源','''
- A：不用執行操作，判斷 [−1,−1,−1,−1]。（YES）
- B：本例若改成 k=6,m=5，為甚麼任何構造都失敗？
- C：固定例子若只翻兩個 0，為甚麼操作不合法？
- D2：沿用兩次更新，說出根答案 4→4→0 的原因。
- E：用本例深度驗證每個標號恰好在距離和中出現兩次。
- F：本例為甚麼 {B,F} 不合法，而 {S,T} 合法？

[官方題解與提示](https://codeforces.com/blog/entry/155337) · [完整題目集](https://codeforces.com/contest/2247/problems)

題意與方法參考官方資料；本課程重新編寫證明、圖解與 C++。E 使用兩組深度貪心，F 使用 active 子圖與迭代 SCC。
''')

# The teaching layout and diagrams are kept separate from solution sources.
from lesson_visuals import revise
slides, css = revise(slides, ROOT)
front='---\nmarp: true\ntheme: default\npaginate: true\nmath: katex\nsize: 16:9\n---\n\n<style>\n'+css+'\n</style>\n\n'
(ROOT/'20261031 Codeforces Round 1111.md').write_text(front+'\n\n---\n\n'.join(slides)+'\n',encoding='utf-8')
print('Created',len(slides),'slides, diagrams, interactive examples and 7 C++ files')
