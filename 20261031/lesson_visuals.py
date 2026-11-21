"""Teaching layouts, reproducible vector figures and offline step animations."""
import base64
import html
import json
import re
from pathlib import Path

BLUE='#2462b6'; TEAL='#087c85'; PURPLE='#7150a6'; RED='#b74e40'; ORANGE='#a75b16'; INK='#28374b'
def text(x,y,s,size=22,color=INK,anchor='middle'):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{html.escape(str(s))}</text>'
def rect(x,y,w,h,fill='#eaf2ff',stroke='none',radius=10):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
def line(x,y,a,b,color='#a8b7cb',width=3,arrow=False):
    return f'<path d="M{x},{y} L{a},{b}" fill="none" stroke="{color}" stroke-width="{width}"'+(' marker-end="url(#arrow)"' if arrow else '')+'/>'
def circle(x,y,label,color=BLUE,r=25):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'+text(x,y+8,label,23,'white')
def svg(body,w=560,h=360):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L0,6 L7,3Z" fill="#899bb4"/></marker></defs><rect width="100%" height="100%" rx="14" fill="#f1f5fa"/><g font-family="Noto Sans TC,Microsoft JhengHei,sans-serif">{body}</g></svg>'
def arr(values,y=80,selected=(),label='',color=BLUE,x=45,step=65):
    out=text(28,y-20,label,19,INK,'start') if label else ''
    for i,v in enumerate(values):
        xx=x+i*step
        out+=rect(xx,y,step-8,52,color if i in selected else 'white')+text(xx+(step-8)/2,y+34,v,25,'white' if i in selected else INK)
    return out

def arrays_figure(rows,notes,color=BLUE):
    body=''
    for i,(vals,sel,label) in enumerate(rows):
        body+=arr(vals,50+i*98,sel,label,color,x=105)
    body+=text(280,344,notes,20,color)
    return svg(body)

def xor_figure():
    body=''
    for row,k in enumerate([1,2,4]):
        y=60+row*106
        body+=text(28,y+8,'k='+str(k),19,TEAL,'start')
        for start in range(0,6,2*k):
            count=min(2*k,6-start)
            body+=rect(115+start*67-28,y-33,count*67-9,66,'#e5f3f3')
        for i in range(6):
            for j in range(i+1,6):
                if i^j in [1,2,4] and i^j<=k:
                    a,b=115+i*67,115+j*67
                    body+=f'<path d="M{a},{y} Q{(a+b)/2},{y-55} {b},{y}" fill="none" stroke="#8bbcbc" stroke-width="2"/>'
        for i in range(6):body+=circle(115+i*67,y,i,TEAL,19)
        body+=text(310,y+47,['三個分量，每塊長 2','兩個分量，每塊長 4','六個下標都連通'][row],19,TEAL)
    return svg(body)

def segtree(state=0):
    # The same permanent updates as in the text: index 1->2, then index 4->5.
    values=[[2,5,3,4,1,6,'∞','∞'],[2,2,3,4,1,6,'∞','∞'],[2,2,3,4,5,6,'∞','∞']][state]
    body=text(280,28,['初始：根 need = 4','a[1] ← 2：根 need = 4','a[4] ← 5：根 need = 0'][state],21,TEAL)
    pts={1:(280,73),2:(145,163),3:(415,163)}
    for a,b in [(1,2),(1,3)]:body+=line(*pts[a],*pts[b],TEAL)
    root=['(1,∞,4)','(1,∞,4)','(2,∞,0)'][state]
    for p,label,span in [(1,root,'[0,8)'),(2,['(2,5,2)','(2,4,0)','(2,4,0)'][state],'[0,4)'),(3,['(1,∞,0)','(1,∞,0)','(5,∞,0)'][state],'[4,8)')]:
        x,y=pts[p]; body+=rect(x-90,y-23,180,51,'white',TEAL)+text(x,y+10,label,22,TEAL)+text(x,y-32,span,18)
    body+=arr(values,255,([1] if state==1 else [4] if state==2 else []),'葉子：下標 0…7',TEAL,x=24,step=65)
    body+=text(280,337,'節點標記順序：(mn, mx, need)',19,TEAL)
    return svg(body)

TREE_POS={1:(275,70),3:(125,155),5:(65,265),2:(400,155),4:(465,265),6:(275,265)}
TREE_EDGES=[(1,3),(3,5),(1,2),(2,4),(1,6)]
TREE_PATHS=[[1,2],[2,1,3],[3,1,2,4],[4,2,1,3,5],[5,3,1,6],[6,1]]
def tree_figure(path=None):
    body=text(280,28,'A 組：3,5     ｜     B 組：2,4,6',20)
    edges=set(tuple(sorted(e)) for e in zip(path or [],(path or [])[1:]))
    for u,v in TREE_EDGES:
        body+=line(*TREE_POS[u],*TREE_POS[v],ORANGE if tuple(sorted((u,v))) in edges else '#adbbce',7 if tuple(sorted((u,v))) in edges else 3)
    for v,(x,y) in TREE_POS.items():body+=circle(x,y,v,INK if v==1 else RED if v in [3,5] else TEAL)
    body+=text(280,335,('路徑 '+' → '.join(map(str,path))+f'：距離 {len(path)-1}') if path else '深度總和 7；相鄰標號的路徑都經過根 1',19,ORANGE if path else INK)
    return svg(body)

GRID_POS={ch:(140+c*135,65+r*108) for r,row in enumerate(['SB#','DEF','#HT']) for c,ch in enumerate(row) if ch!='#'}
GRID_EDGES=[('S','B'),('S','D'),('B','E'),('D','E'),('E','F'),('E','H'),('F','T'),('H','T')]
GRID_PATHS=[list('SBEFT'),list('SBEHT'),list('SDEFT'),list('SDEHT')]
def grid_figure(path=None,classes=False):
    body=''
    for u,v in GRID_EDGES:
        hit=path and (u,v) in list(zip(path,path[1:]))
        body+=line(*GRID_POS[u],*GRID_POS[v],ORANGE if hit else '#a4b2c8',7 if hit else 3,not hit)
    for x,y in [(410,65),(140,281)]:
        body+=rect(x-26,y-26,52,52,'#dde3ed')+text(x,y+8,'#',24,'#6e7d91')
    for ch,(x,y) in GRID_POS.items():
        color=PURPLE if classes and ch in 'SET' else TEAL if path and ch in path else BLUE
        body+=circle(x,y,ch,color)
    body+=text(280,341,'紫色 S,E,T：同一等價類' if classes else '只能向右或向下；# 是障礙格',19,PURPLE if classes else INK)
    return svg(body)

def dom_figure(reverse=False):
    root='T' if reverse else 'S';mid='E'
    pts={root:(280,60),mid:(365,175)}
    for ch,x in zip(('F','H') if reverse else ('B','D'),[90,205]):pts[ch]=(x,175)
    for ch,x in zip(('S','B','D') if reverse else ('F','H','T'),[255,365,475]):pts[ch]=(x,290)
    body=text(280,27,'反向：到 T 的必經點' if reverse else '前向：從 S 的必經點',20,PURPLE)
    for ch in pts:
        if ch==root:continue
        parent=root if pts[ch][1]==175 else mid
        body+=line(*pts[parent],*pts[ch],PURPLE,3,True)
    for ch,(x,y) in pts.items():body+=circle(x,y,ch,PURPLE)
    return svg(body)

def implication_figure():
    body=rect(95,43,370,85,'#eee6f8',PURPLE)+text(280,30,'同一 SCC：三格互相蘊含',21,PURPLE)
    for ch,x in [('S',160),('E',280),('T',400)]:body+=circle(x,85,ch,PURPLE)
    body+=text(220,93,'⇄',30,PURPLE)+text(340,93,'⇄',30,PURPLE)
    for ch,x in [('B',100),('D',220),('F',340),('H',460)]:
        body+=circle(x,235,ch,BLUE)+line(x,208,280,131,BLUE,2,True)
    body+=text(280,305,'B、D、F、H 都無法由 S,E,T 返回',20)
    body+=text(280,337,'因此各自形成大小 1 的 SCC',20)
    return svg(body)

def prefix_figure():
    vals=[0,3,4,0,3,4,0,3,4]
    body=text(280,35,'本例 Pᵢ mod 5：相隔 3 格才重複',21,ORANGE)
    for i,v in enumerate(vals):
        x=40+i*59
        body+=text(x,95,'P'+str(i),18)+circle(x,148,v,[ORANGE,TEAL,PURPLE][i%3],22)
    body+=line(40,205,217,205,ORANGE,4)+text(130,242,'P₃ − P₀ = 5',23,ORANGE)
    body+=text(280,303,'相鄰 1、2 個位置的前綴餘數不同',21)
    body+=text(280,337,'區間和可整除 m ⇔ 兩端前綴餘數相同',20)
    return svg(body)

def build_assets(root):
    figs=root/'20261031-figures';figs.mkdir(exist_ok=True)
    assets={
        'a-flip':arrays_figure([([1,1,1,1],[1,2],'開始：S = 4'),([1,-1,-1,1],[1,2],'翻相鄰 2,3：S = 0'),([1,-1,1,-1],[2,3],'再翻 3,4：S = 0')],'變號兩格；模 4 餘數始終不變'),
        'b-window':svg(arr([3,1,1,3,1,1,3,1],78,[0,1,2],color=ORANGE,x=24,step=65)+arr([3,1,1,3,1,1,3,1],196,[1,2,3],color=ORANGE,x=24,step=65)+text(280,48,'週期 k = 3：每個長度 3 的視窗都有一個 3',21,ORANGE)+text(280,306,'3+1+1 = 1+1+3 = 5',24,ORANGE)+text(280,340,'長度 1、2 的區間和都在 (0,5)',20)),
        'b-prefix':prefix_figure(),
        'c-flip':arrays_figure([([1,0,1,0],[0],'第一次選 {1}：選中和 1'),([0,0,1,0],[1,2,3],'第二次選 {2,3,4}：選中和 1'),([0,1,0,1],[],'目標 b：所有錯誤位置恰翻一次')],'合法性要看操作前的 1 的數量',PURPLE),
        'c-borrow':arrays_figure([([0,0,1],[0,1,2],'代表三類：D 中一格、p、q'),([1,1,0],[1,2],'第一次：D ∪ {p,q}'),([1,0,1],[],'第二次：{p,q}，借用位置恢復')],'D 可含多格；它們原本全是 0',PURPLE),
        'c-operation':arrays_figure([
            ([1,0,1,0],[0,1,3],'起點 a：選位置 {1,2,4}'),
            ([0,1,1,1],[0,1,3],'翻轉後：1→0，0→1'),
            ([0,1,0,1],[],'目標 b：第 3 格仍不同')],
            '合法：選中和 1；非法：只選兩個 0',PURPLE),
        'd-swap':svg(
            arr([2,5,3,4,1,6],50,[0,1],'開始：先交換下標 (0,1)',TEAL,x=24,step=85)+
            arr([5,2,3,4,1,6],150,[0,4],'再交換下標 (0,4)',TEAL,x=24,step=85)+
            arr([1,2,3,4,5,6],250,[],'完成：非遞減',TEAL,x=24,step=85)+
            text(280,340,'每次都滿足 i XOR j ≤ 4',21,TEAL)),
        'e-small':svg(
            text(140,35,'星形：中心 1',22,RED)+text(420,35,'鏈：1–3–2–4',22,TEAL)+
            line(140,125,65,215,RED)+line(140,125,140,250,RED)+line(140,125,215,215,RED)+
            circle(140,125,1,RED)+circle(65,215,2,RED)+circle(140,250,3,RED)+circle(215,215,4,RED)+
            line(420,90,420,150,TEAL)+line(420,150,420,210,TEAL)+line(420,210,420,270,TEAL)+
            circle(420,90,1,TEAL)+circle(420,150,3,TEAL)+circle(420,210,2,TEAL)+circle(420,270,4,TEAL)+
            text(140,335,'1+2+2+1 = 6',22,RED)+text(420,335,'2+1+2+3 = 8',22,TEAL)),
        'd-components':xor_figure(),'d-tree':segtree(),'e-tree':tree_figure(),
        'f-grid':grid_figure(),'f-classes':grid_figure(classes=True),
        'f-dom':dom_figure(),'f-reverse':dom_figure(True),'f-scc':implication_figure(),
    }
    for name,data in assets.items():(figs/(name+'.svg')).write_text(data)
    return assets

ANIM_STYLE='''*{box-sizing:border-box}body{margin:0;padding:12px;background:#f1f5fa;color:#28374b;font:18px "Noto Sans TC","Microsoft JhengHei",sans-serif}svg{display:block;width:100%;height:auto;max-height:315px}nav{display:flex;gap:8px;align-items:center;justify-content:center;margin:8px 0}button{border:1px solid #a9b9ce;background:white;color:#25456e;padding:7px 14px;border-radius:6px;font:inherit;cursor:pointer}button:focus-visible{outline:3px solid #2462b6}#note{min-height:48px;text-align:center;line-height:1.45;margin:8px}#count{font-size:16px}h1{font-size:24px;margin:8px;text-align:center}'''
def animation_doc(title,frames,notes):
    payload=json.dumps({'frames':frames,'notes':notes},ensure_ascii=False).replace('</','<\\/')
    return '<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+html.escape(title)+'</title><style>'+ANIM_STYLE+'</style><h1>'+html.escape(title)+'</h1><div id="frame"></div><nav><button id="prev" aria-label="上一步">← 上一步</button><button id="play">播放</button><button id="next" aria-label="下一步">下一步 →</button><button id="reset">重播</button><span id="count"></span></nav><p id="note" aria-live="polite"></p><script>const data='+payload+''';let index=0,timer=null;function draw(){document.querySelector('#frame').innerHTML=data.frames[index];document.querySelector('#note').textContent=data.notes[index];document.querySelector('#count').textContent=(index+1)+' / '+data.frames.length;document.querySelector('#prev').disabled=index===0;document.querySelector('#next').disabled=index===data.frames.length-1}function stop(){clearInterval(timer);timer=null;document.querySelector('#play').textContent='播放'}function step(d){stop();index=Math.max(0,Math.min(data.frames.length-1,index+d));draw()}document.querySelector('#prev').onclick=()=>step(-1);document.querySelector('#next').onclick=()=>step(1);document.querySelector('#reset').onclick=()=>{stop();index=0;draw()};document.querySelector('#play').onclick=()=>{if(timer){stop();return}if(index===data.frames.length-1)index=0;draw();document.querySelector('#play').textContent='暫停';timer=setInterval(()=>{index++;draw();if(index===data.frames.length-1)stop()},1800)};document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()});draw();</script></html>'''

def make_animations(root):
    examples={
      'a':('A｜相鄰翻轉與固定前綴',[
          svg(arr(v,125,sel,color=BLUE,x=140)+text(280,80,lab,23,BLUE)+text(280,250,'S = '+str(sum(v))+'；S mod 4 = 0',24))
          for v,sel,lab in [([1,1,1,1],[],'開始'),([1,-1,-1,1],[1,2],'翻 2,3'),([1,-1,1,-1],[2,3],'翻 3,4')]],
          ['總和 4，先通過模 4 的必要條件。','翻 2,3 後總和已是 0；前兩格也符合交錯目標。','翻 3,4 不破壞前兩格；這是充分性證明的構造，無須最少操作。']),
      'b':('B｜移動長度 3 的視窗',[svg(arr([3,1,1,3,1,1,3,1],120,range(i,i+3),color=ORANGE,x=24,step=65)+text(280,65,f'視窗 [{i},{i+2}]',25,ORANGE)+text(280,245,'視窗和 = 5',28,ORANGE)+text(280,300,'滑動一格：移出與移入的數相同',21)) for i in range(6)],['每個長度 3 的視窗都恰有一個 3、兩個 1；沒有更短的合法區間。']*6),
      'c':('C｜先檢查合法，再翻轉',[svg(arr(v,125,sel,color=PURPLE,x=140)+text(280,75,lab,23,PURPLE)) for v,sel,lab in [([1,0,1,0],[0],'第一次選 {1}；操作前和 = 1'),([0,0,1,0],[1,2,3],'第二次選 {2,3,4}；操作前和 = 1'),([0,1,0,1],[],'達到目標 b')]],['先選一個原本是 1 的錯誤位置。','剩下錯誤位置只有一個 1，合法。','一次不可行、兩次可行，所以最少為 2。']),
      'd2':('D2｜兩次永久更新',[segtree(i) for i in range(3)],['左 need=2；根的左最大值 5 > 右最小值 1，所以根 need=4。','下標 1 改為 2，左段已排序；但 4 > 1，仍須跨根交換。','再把下標 4 改為 5，4 ≤ 5；左右都已排序，根 need=0。']),
      'e':('E｜逐段走完環狀標號',[tree_figure(p) for p in TREE_PATHS],['距離 '+str(len(p)-1)+'；累計 '+str(sum(len(q)-1 for q in TREE_PATHS[:i+1]))+'。路徑經根，距離等於兩端深度和。' for i,p in enumerate(TREE_PATHS)]),
      'f':('F｜逐條比較完整路徑',[grid_figure(p) for p in GRID_PATHS],['P'+str(i+1)+'：'+' → '.join(p)+'。每條都經過 S,E,T；B/D 與 F/H 是各自的二選一。' for i,p in enumerate(GRID_PATHS)]),
    }
    docs={}
    for key,(title,frames,notes) in examples.items():
        docs[key]=animation_doc(title,frames,notes)
        (root/('example-'+key+'.html')).write_text(docs[key])
    links=''.join('<li><a href="example-'+k+'.html">'+html.escape(v[0])+'</a></li>' for k,v in examples.items())
    (root/'examples.html').write_text('<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>20261031 互動例子</title><style>'+ANIM_STYLE+'li{margin:24px}a{color:#2462b6}</style><h1>2026.10.31｜互動例子</h1><p>選擇例子後，以「下一步」逐步講解，或按「播放」自動展示。可暫停、回到上一步、重播；所有例子均可離線使用。</p><ul>'+links+'</ul></html>')
    return docs

def cols(left,right):return '<div class="cols">\n<div>\n\n'+left.strip()+'\n\n</div>\n<div>\n\n'+right.strip()+'\n\n</div>\n</div>'
def page(title,body,topic):return f'<!-- _class: {topic} -->\n\n## {title}\n\n'+body

def revise(slides,root):
    assets=build_assets(root);docs=make_animations(root)
    def img(key, alt=None):
        return '![w:560px '+(alt or key)+'](20261031-figures/'+key+'.svg)'
    def visual(key,explain):return cols(img(key),explain)
    def animated(key,fallback,explain):
        # Markdown previews receive an ordinary image. The HTML export upgrades
        # this marker to a self-contained animation after Marp rendering.
        return cols(img(fallback, 'interactive-'+key),explain+'\n\n[另開互動例子](example-'+key+'.html)')
    replace={
      'B｜同時證明兩件事':cols(
          """### ① 長度 k：一定存在
每個長度 k 的視窗，恰好含一個大數與 k−1 個 1。

<div class="math-card">

$$ (m-k+1)+(k-1)=m $$

</div>

本例 k=3、m=5：**3+1+1=5**。

所以至少有一段和可被 m 整除。""",
          """### ② 長度 ℓ < k：一定不存在
短區間至多含一個大數，分兩種情況：

| 是否含大數 | 區間和 |
| --- | --- |
| 否 | ℓ < k ≤ m |
| 是 | m−k+ℓ < m |

所有數都正，因此 **0 < 區間和 < m**，不可能是 m 的倍數。

本例長度 1、2 的和只有 **1、2、3、4**。""")+"""

<div class="lesson-strip">

**結論：最短長度恰為 k。**　k=1：每格填 m；k=m：每格填 1。
直接按週期輸出：時間 O(n)，額外空間 O(1)。

</div>""",
      'C｜題意與固定例子':visual('c-operation',"""### 選位置，再把所選值全部翻轉
給兩個 0/1 陣列 a、b，求 a 變成 b 的**最少操作數**；無解輸出 −1。

一次操作可選任意非空子序列，位置不必相鄰。

合法條件：所選位置在**操作前**，1 的數量必須是奇數。

左圖選 {1,2,4}：原本是 1,0,0，只有一個 1，所以合法；翻完尚未到達 b。

> 若只做一次，必須恰好選出所有 aᵢ ≠ bᵢ 的位置。"""),
      'A｜題意與固定例子': visual('a-flip','''### 相鄰兩格一起變號
陣列只含 −1、1；可操作任意次，問能否令總和為 0。

例：[1,1,1,1]，翻第 2、3 格就得到總和 0。

- 只能選相鄰兩格，不能單獨翻一格。
- 只輸出 YES / NO，不必輸出操作。
- n ≤ 100；先看一次操作對總和的影響。

> 提示：總和有哪些餘數永遠不變？'''),
      'A｜為何條件也充分？': animated('a','a-flip','''### 從左到右固定前綴
目標前 n−1 格為 1,−1,1,−1,…。

第 i 格不對時，翻 i、i+1；已固定的前綴完全不受影響。

最後前綴和絕對值 ≤ 1，最後一格是 ±1，所以 |S| ≤ 2。

又 S mod 4 = 0，這個範圍只有 **S=0**。

> 必要且充分：S % 4 == 0。'''),
      'B｜題意與固定例子':cols('''### 最短長度要恰好是 k
構造 n 個正整數，使和可被 m 整除的非空連續子陣列，最短長度恰好為 k。

1. 至少存在一段長度 k，和可整除 m。
2. 所有長度小於 k 的區間都不可以。

無解輸出 NO；有解輸出 YES 與陣列。''','''### 例：n=8，k=3，m=5
可用 [3,1,1,3,1,1,3,1]。

長度 3 的區間和是 5；長度 1、2 的和只會是 1、2、3、4。

n ≤ 2×10⁵，m ≤ 10⁹，輸出值 ≤ 10¹⁸。

> 若 k > m，前 m 個數是否一定已有合法區間？'''),
      'B｜週期構造圖解':animated('b','b-window','''### 每個視窗看見一個大數
週期：[m−k+1, 1,…,1]，長度 k。

本例重複 [3,1,1]；移動視窗時，移出與移入的數相同，所以總和一直是 5。

長度 ℓ < k 時：
- 沒有大數：和為 ℓ < m。
- 有一個大數：和 ≤ m−k+ℓ < m。

所有數都正，因此短區間和在 **(0,m)**。'''),
      'C｜兩次操作的可視化':animated('c','c-flip','''### 每次選中的 1 都是奇數個
a=[1,0,1,0]，b=[0,1,0,1]。

所有位置都不同，若一次完成，必須全選；但原本有兩個 1，因此不合法。

第一次翻 {1}，選中和 = 1。

第二次翻 {2,3,4}，操作前選中和仍為 1。

> 一次不行、兩次可行，最少為 2。'''),
      'C｜兩次上界：D 中沒有 1':visual('c-borrow','''### 借兩格，最後還原
D 非空，且全部要由 0 變 1。

a 不全 0 ⇒ 有一致的 1，記作 q。

b 不全 1 ⇒ 有一致的 0，記作 p。

1. 翻 D∪{p,q}：原本只有 q 是 1，合法。
2. 翻 {p,q}：現在 p=1、q=0，仍合法。

D 各翻一次；p、q 各翻兩次，恢復原值。'''),
      'D1｜交換圖與連通分量':visual('d-components','''### 邊表示一次合法交換
圖上畫的是 XOR 為 1、2、4 的邊；這些邊已足以連通各區塊。

同一連通分量內，可以沿路搬動元素；連通圖的邊交換能產生任意排列。

因此判斷能否排序，只需知道各個值能流動到哪些位置。

> 以 k=2 為例：前四格可任意排，但無法和最後兩格交換。'''),
      'D2｜沿用 D1，加上修改':animated('d2','d-tree','''### 同一個排序問題，陣列會被修改
給定長度 n 的陣列 a，下標從 0 開始。選非負門檻 k，允許不限次交換滿足 **i XOR j ≤ k** 的位置 i、j。

每次問：**最小的 k 是多少，才能把目前陣列排成非遞減？** 已排序時答案為 0。

再給 q 次修改 p,x：把 a[p] 指派為 x，修改會保留。初始及每次修改後都輸出答案，共 q+1 個。

沿用 [2,5,3,4,1,6]：初始 4；a[1]←2 後仍為 4；再 a[4]←5 後為 0。

詢問不會真的排序陣列。q 最多 10⁶，需用線段樹快速維護答案。'''),
      'D2｜每個節點儲存甚麼？':visual('d-tree','''### 三個量就能合併
mn / mx：區間最小值 / 最大值。

need：排好這段所需的最小 k。

葉子 need=0。父節點長度為 len：

1. mn=min(L.mn,R.mn)。
2. mx=max(L.mx,R.mx)。
3. need=max(L.need,R.need)。
4. 若 L.mx > R.mn，再納入 len/2。

本例根的 5 > 1，所以 need=4。'''),
      'E｜本例的形狀與標號':visual('e-tree','''### 先造形狀，再交替標號
本例 n=6、k=14；需要深度總和 7。

A 組兩點深度 1,2；B 組三點深度 1,2,1。

根標成 1，其餘依 **B,A,B,A,B** 標成 2,3,4,5,6。

相鄰標號屬不同組，或其中一端為根。因此路徑經根，距離恰等於兩端深度和。

> 每個頂點在環狀標號中出現兩次，所以 k=2Σdepth。'''),
      'E｜用同一棵樹驗算':animated('e','e-tree','''### 累加六段唯一路徑
| 標號對 | 距離 |
| --- | --- |
| 1→2 / 2→3 | 1 / 2 |
| 3→4 / 4→5 | 3 / 4 |
| 5→6 / 6→1 | 3 / 1 |

總和 **1+2+3+4+3+1=14**。

兩組各自可以有多個接根分支；不同組間的路徑仍一定經根。'''),
      'F｜題意與固定網格':visual('f-grid','''### 經過任一格，就要經過全部
1 可通行、0 障礙；只能向右、向下，從 S 到 T。圖中 # 對應輸入 0。

非空集合 X 是 good：每條完整路徑若經過 X 任一格，就必須經過 X 全部。

集合也可包含障礙；答案 mod 998244353。

本例原始三行為 110 / 111 / 011。

> 提示：哪些格子總是同時出現？'''),
      'F｜列出本例所有完整路徑':animated('f','f-grid','''### 四條路徑，兩次二選一
| 路徑 | 經過格子 |
| --- | --- |
| P₁ | S,B,E,F,T |
| P₂ | S,B,E,H,T |
| P₃ | S,D,E,F,T |
| P₄ | S,D,E,H,T |

每條都經過 S,E,T。

{S,T} 合法；{B,F} 不合法：P₂ 經過 B，卻沒經過 F。'''),
      'F｜支配樹：必經的前綴':visual('f-dom','''### 支配 = 每條前綴都經過
u 支配 v：所有 S→v 路徑都經過 u。

把最近的嚴格支配者當父親，得到支配樹。樹上的祖先，就是所有必經點。

E 的前驅為 B、D。可以避開 B，也可避開 D；兩者共同必經祖先只有 S。

所以 parent(E)=LCA(B,D)=S。

同理 parent(T)=LCA(F,H)=E。'''),
      'F｜反向支配樹與蘊含圖':visual('f-reverse','''### 再問：後半段必經誰？
反轉方向，從 T 建第二棵支配樹；它描述 v→T 的必經格子。

反向 parent(S)=E，parent(E)=T。

對 v 連向前向、反向的父親：

**v→u 表示經過 v 的完整路徑必經 u。**

前向父鏈處理前綴；反向父鏈處理後綴。'''),
    }
    out=[]
    for s in slides:
        title=re.search(r'^## (.*)$',s,re.M).group(1)
        topic=re.search(r'_class: (.*?) -->',s).group(1)
        # Source code is presented in an appendix as complete files; teaching pages below use meaningful excerpts.
        if '完整 C++17' in title:continue
        if title in replace:s=page(title,replace[title],topic)
        if title=='先備與上課路線':s+='\n\n[開啟全部互動例子](examples.html) · HTML 中可逐步、播放、暫停及重播；列印保留靜態圖。'
        if title=='D1｜為何答案是 0 或 2 的冪？':
            s=s.replace('XOR 等於 1,2,…,2ᵇ','XOR 等於 1,2,4,…,2ᵇ')
        out.append(s)
        if title=='B｜無解來自鴿籠原理':
            out.append(page('B｜前綴餘數與區間的對應',visual('b-prefix','''### 先看公式，再看圖
定義 P₀=0，Pᵢ=a₁+…+aᵢ。

區間 (l,r] 的和是 Pᵣ−Pₗ。

所以區間和可被 m 整除，等價於兩個前綴餘數相同。

本例餘數 0,3,4 反覆出現；第一次重複相距 3，最短合法長度就是 3。

> 不必枚舉所有區間；比較兩個前綴就能描述一段。'''),'b'))
        if title=='D2｜合併公式為何正確？':
            out.append(page('D2｜把合併公式寫成程式',cols('''```cpp
struct Node {
    int mn, mx, need;
};
Node merge(Node L, Node R, int len) {
    int need = max(L.need, R.need);
    if (L.mx > R.mn)
        need = max(need, len / 2);
    return {min(L.mn, R.mn),
            max(L.mx, R.mx), need};
}
```''','''### 程式對應證明
先保留左右內部需要的交換範圍。

若跨界有逆序，len/2 是不可跨越的下界，也是足以讓全段連通的值。

每次修改葉子後，沿祖先重新合併；根的 need 就是新答案。

完整讀入、補值與更新程式見附錄 D2。'''),'d'))
        if title=='E｜偶數、下界與上界':
            # Break the compressed upper bound into a separate proof page.
            out[-1]=page('E｜每條邊貢獻正偶數',visual('e-tree','''### 刪邊後，看進出次數
刪任意一條邊，樹被分成兩側 X、Y。
這是分析單條邊的切割，與稍後構造的 A、B 分組不同。

依 1→2→…→n→1 走，跨到另一側後，必須再跨回來，才能完成閉合行走。

每條邊至少走兩次，且次數是偶數。

因此 **k 必須為偶數，k ≥ 2(n−1)**。

本例 n=6，下界為 10；星形樹達到。'''),'e')
            out.append(page('E｜為什麼上界是 ⌊n²/2⌋？',cols('''### 用重心限制子樹大小
選重心為根，每個子樹大小 s ≤ ⌊n/2⌋。

任兩點距離 ≤ 兩端深度和，故環狀和 k ≤ 2Σdepth。

大小 s 的子樹，深度總和最多為 s(s+1)/2；把它排成鏈時達到。''','''### 把容量集中到兩條鏈
令 a=⌊n/2⌋，b=⌈n/2⌉−1，則 a+b=n−1。

把小子樹的頂點移到較大子樹，在不超過容量 a 時，三角形和只會增加。

所以 k ≤ a(a+1)+b(b+1) = **⌊n²/2⌋**。

n=6：a=3、b=2，上界 12+6=18。

下一步：安排兩組交替標號，讓 k ≤ 2Σdepth 變成等號。'''),'e'))
        if title=='E｜逐點選深度的貪心':
            out.append(page('E｜逐點追蹤 extra 的變化',cols('''| 新頂點 | h | take | 新深度 | 剩餘 extra |
| --- | --- | --- | --- | --- |
| A₁ | 0 | 0 | 1 | 2 |
| A₂ | 1 | 1 | 2 | 1 |
| B₁ | 0 | 0 | 1 | 1 |
| B₂ | 1 | 1 | 2 | 0 |
| B₃ | 2 | 0 | 1 | 0 |''','''### 同一個根，兩組各自建分支
每組一開始 path=[R]，所以 h=0。

新深度 = take+1；相對星形的深度 1，多花 take。

開始 B 組時，要重新建立 path；根仍是同一個 R。

A₁,A₂ → 標號 3,5；B₁,B₂,B₃ → 標號 2,4,6。

最終深度 A=(1,2)、B=(1,2,1)，總和 7，所以 k=14。'''),'e'))
        if title=='F｜路徑集合就是等價類':
            out.append(page('F｜為何同類可任選，異類不能混？',visual('f-classes','''### 用兩個方向說清楚
若 X 中任兩格的 P(v) 相同，經過其中一格的路徑就會經過全部，所以 X 合法。

若混入 P(u) ≠ P(v) 的兩格，必有一條路徑只經過其中一格，因此不合法。

所以每個合法非空 X，恰是某一類的非空子集。

類大小 c 有 2ᶜ−1 個選法；本例 7+4+3=14。'''),'f'))
        if title=='F｜SCC：把互相可達的點分成一組':
            out.append(page('F｜本例的蘊含圖與 SCC',visual('f-scc','''### 雙向可達就是同一類
前向父邊：E→S，T→E。

反向父邊：S→E，E→T。

合起來 S⇄E⇄T，形成大小 3 的 SCC，貢獻 7。

B、D、F、H 各自大小 1，共貢獻 4；兩個障礙另屬空集合類，貢獻 3。

> 總答案 14；只需線性條蘊含邊。'''),'f'))
    from problem_walkthroughs import expand
    out=expand(out,page,cols,visual)
    # Put the requested reference table on the actual first slide.
    out[0]=page('Round 1111｜資料結構與方法總覽','''<span class="caption">Codeforces 2247 · PCMS · 2026.10.31</span>

| 題目 | 資料結構／維護資訊 | 核心方法 | 時間 |
| --- | --- | --- | --- |
| A · Zero Sum | 總和 S，無須儲存陣列 | 模 4 不變量、由左到右構造 | O(n) |
| B · Constructive | 週期陣列，可直接輸出 | 前綴餘數、鴿籠原理、週期構造 | O(n) |
| C · Subsequence | 兩個陣列、錯誤位置的 1 數 | 奇偶分類、證明兩次操作上界 | O(n) |
| D1 · XOR Sorting | 對齊區塊的最小／最大值 | XOR 交換圖、連通分量、枚舉 2 的冪 | O(n log n) |
| D2 · XOR Sorting | 線段樹：mn、mx、need | 區塊合併、單點修改 | O(n+q log n) |
| E · Build a Tree | 邊列表、每組的最深鏈 | 邊貢獻、重心上界、深度貪心、交替標號 | O(n) |
| F · Paths on a Grid | 網格 DAG、支配樹、倍增表、蘊含圖 | 雙向 DP、LCA、SCC、等價類計數 | O(V log V) |

**路線：不變量與構造 → XOR 區塊與線段樹 → 樹上貢獻 → 路徑等價。**

<span class="caption">n 為陣列長度／樹的頂點數；q 為修改次數；F 的 V = 網格格數。時間含初始化與所有修改。</span>''','overview method-summary')
    # Complete, copyable solutions in balanced columns. No orphan closing-brace slides.
    out.insert(1,page('本次的教學路線','''| 階段 | 題目 | 從例子建立的觀念 |
| --- | --- | --- |
| 操作與構造 | A、B、C | 不變量、前綴餘數、兩次操作上界 |
| 靜態到動態 | D1、D2 | XOR 交換圖 → 對齊區塊 → 線段樹合併 |
| 貢獻與標號 | E | 邊貢獻 → 深度預算 → 交替標號 |
| 路徑等價 | F | 完整路徑 → 支配樹 → 蘊含圖 → SCC |

每題先讀題意、觀察同一例子，再推導證明與成本。完整 C++17 集中於附錄，便於授課時跳過或課後複習。''','overview'))
    out.append(page('附錄｜完整 C++17 與對照','''以下程式與同目錄 A.cpp…F.cpp 一致；多頁程式依序接續。

- A / B：判斷不變量、輸出週期構造。
- C：按 0、無解、1、2 的順序分類。
- D1 / D2：區塊檢查、線段樹初始化與修改。
- E：先造形狀，再把暫時編號換成輸出標號。
- F：LCA → 可達性 → 兩棵支配樹 → 迭代 SCC。

[互動例子索引](examples.html) · 建議在 HTML 簡報中使用。''','overview'))
    for name,topic in [('A','a'),('B','b'),('C','c'),('D1','d'),('D2','d'),('E','e'),('F','f')]:
        lines=(root/(name+'.cpp')).read_text().strip().splitlines()
        # At most 40 lines per page, balanced to avoid a short final column or page.
        pages=(len(lines)+39)//40;per=(len(lines)+pages-1)//pages
        for i in range(pages):
            block=lines[i*per:(i+1)*per];half=(len(block)+1)//2
            left='```cpp\n'+'\n'.join(block[:half])+'\n```'
            right='```cpp\n'+'\n'.join(block[half:])+'\n```' if block[half:] else ''
            out.append(page(f'附錄 {name}｜完整 C++17'+(f'（{i+1}/{pages}）' if pages>1 else ''),cols(left,right)+f'\n\n<span class="caption">由左欄讀到右欄'+('，再接下一頁' if i+1<pages else '')+f' · 完整檔案：{name}.cpp</span>',topic+' code-page'))
    # Give short, single-column explanations a lecture-sized text treatment.
    # Diagram/code pages retain their existing carefully measured sizes.
    for i, slide in enumerate(out):
        slide=slide.replace('D\\{i}', 'D∖{i}')
        out[i]=slide
        if '## B｜同時證明兩件事' in slide:
            out[i]=slide.replace('_class: b ', '_class: b proof-page ')
        elif '## C｜題意與固定例子' in slide:
            out[i]=slide.replace('_class: c ', '_class: c statement-page ')
        elif '<div class="cols">' not in slide and re.search(r'_class: [abcdef] -->',slide):
            out[i]=slide.replace(' -->',' text-page -->',1)
    # Match the reference deck's visual vocabulary rather than replacing it with a template.
    reference=(root.parent/'20261024'/'20261024 2024 CCPC 山東邀請賽.md').read_text()
    css=re.search(r'<style>(.*?)</style>',reference,re.S).group(1)
    css+='''
section{justify-content:flex-start!important;align-content:start!important}section.lead{justify-content:center!important;align-content:center!important}
section.a{--accent:#2462b6;--soft:#eaf2ff;--deep:#193f72;--chapter:'A / ZERO SUM'}
section.b{--accent:#a75b16;--soft:#fff2e3;--deep:#70421c;--chapter:'B / YET ANOTHER CONSTRUCTIVE'}
section.c{--accent:#7150a6;--soft:#f1ecfa;--deep:#4c346e;--chapter:'C / INVERSION OF A SUBSEQUENCE'}
section.d{--accent:#087c85;--soft:#e5f3f3;--deep:#14515a;--chapter:'D1・D2 / XOR SORTING'}
section.e{--accent:#b74e40;--soft:#fff0eb;--deep:#78392e;--chapter:'E / BUILD A TREE'}
section.f{--accent:#4e60af;--soft:#edf1fc;--deep:#344977;--chapter:'F / PATHS ON A GRID'}
section.lead::before{content:'PCMS / 2026.10.31'}
section.lead h2{color:#edc791;border-color:#546886}section.lead a{color:#a9d6ff}
section.overview{--chapter:'課程總覽';background:#edf2f8}
section.method-summary table{font-size:20px;line-height:1.4;margin:14px 0}section.method-summary td,section.method-summary th{padding:10px 12px}section.method-summary>p{margin:8px 0}section.method-summary .caption{font-size:18px}
section.walkthrough .cols{font-size:23px;line-height:1.45}section.walkthrough table{font-size:21px}section.walkthrough pre{font-size:23px;line-height:1.35}section.walkthrough .cols h3{font-size:25px}
section h3{font-size:23px}.cols{font-size:22px;gap:30px}.cols:has(img){font-size:22px}.cols:has(img) li{margin:7px 0}
img.diagram,.cols img{width:100%;height:auto;max-height:370px;border:1px solid #dce4ef;border-radius:12px}
.live iframe{width:100%;height:520px;border:1px solid #d5dfec;border-radius:12px;background:#f1f5fa}
.print-only{display:none}.caption{font-size:16px;color:#718096}
section.code-page pre{font-size:16px;line-height:1.4;white-space:pre;overflow-wrap:normal;padding:13px 14px}
section.code-page .cols{gap:22px}section.code-page h2{margin-bottom:15px}
section.text-page{font-size:28px;line-height:1.5;padding-top:58px}
section.text-page h2{font-size:36px;margin-bottom:28px}
section.text-page pre{font-size:23px;line-height:1.45}
section.text-page table{font-size:25px}
section.proof-page .cols{font-size:25px;gap:28px}
section.proof-page .cols>div{padding:20px 24px;background:white;border:1px solid #e1d6c9;border-radius:12px;min-height:355px}
section.proof-page .cols h3,section.statement-page .cols h3{font-size:27px}
section.proof-page table{font-size:24px}
.math-card{margin:22px 0;padding:12px 4px;background:var(--soft);border-radius:8px}
.math-card .katex-display{font-size:29px;padding:0;margin:0}
.lesson-strip{margin-top:18px;padding:12px 22px;border-left:5px solid var(--accent);background:var(--soft);font-size:22px;line-height:1.4;border-radius:6px}
.lesson-strip p{margin:0}
section.statement-page .cols,section.statement-page .cols:has(img){font-size:25px;line-height:1.5}
section.statement-page .cols img{max-height:430px}
@media print{.live{display:none}.print-only{display:block}}
'''
    from e_construction_revision import revise
    out = revise(out)
    return out,css
