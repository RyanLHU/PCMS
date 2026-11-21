---

marp: true
theme: default
paginate: true
math: katex
size: 16:9

---

<style>

/* Four topic palettes; diagram state colors retain their original meaning. */
section {--accent:#315a87;--soft:#eaf0f8;--deep:#183550;--chapter:'課程總覽';font-family:"Microsoft JhengHei","Noto Sans TC",sans-serif;color:#28374b;background:#f8fafc;font-size:23px;line-height:1.4;padding:48px 42px 38px;justify-content:flex-start;box-sizing:border-box;border-top:6px solid var(--accent);}
section.topic-i {--accent:#2462b6;--soft:#eaf2ff;--deep:#193f72;--chapter:'I  /  LEFT SHIFTING';}
section.topic-f {--accent:#a75b16;--soft:#fff2e3;--deep:#70421c;--chapter:'F  /  DIVIDE THE SEQUENCE';}
section.topic-h {--accent:#7150a6;--soft:#f1ecfa;--deep:#4c346e;--chapter:'H  /  STOP THE CASTLE';}
section.topic-hk {--accent:#4666ae;--soft:#edf1fc;--deep:#344977;--chapter:'補充  /  HOPCROFT–KARP';}
section.topic-e {--accent:#087c85;--soft:#e5f3f3;--deep:#14515a;--chapter:'E  /  SENSORS';}
section::before {content:var(--chapter);position:absolute;left:43px;top:17px;font-size:11px;font-weight:700;letter-spacing:1.6px;color:var(--accent);}
section::after {font-size:12px;color:#718096;right:38px;bottom:14px;}
h1,h2,h3 {font-weight:700;} h1 {font-size:54px;line-height:1.25;} h2 {position:static;font-size:30px;color:var(--deep);margin:0 0 19px;padding:0 0 12px;border-bottom:1px solid #d4dce7;letter-spacing:-.5px;} h3 {font-size:23px;color:var(--accent);margin:0 0 12px;padding-left:11px;border-left:3px solid var(--accent);}
p {margin:10px 0;} ul,ol {padding-left:1.25em;margin:8px 0;} li {margin:6px 0;} li::marker {color:var(--accent);font-weight:700;} strong {color:var(--deep);background:var(--soft);padding:0 3px;border-radius:3px;} a {color:var(--accent);}
.cols {display:grid;grid-template-columns:1fr 1fr;gap:28px;font-size:21px;align-items:start;} .cols>div {min-width:0;} .cols h3 {font-size:22px;} .cols:has(img) {font-size:20px;} .cols:has(img) li {margin:4px 0;}
code {font-family:Consolas,monospace;} :not(pre)>code {background:var(--soft);color:var(--deep);padding:1px 5px;border-radius:4px;font-size:.91em;}
pre {background:#1e293b;color:#e2e8f0;border:1px solid #334155;border-left:4px solid var(--accent);border-radius:7px;padding:12px 14px;font-size:16px;line-height:1.38;white-space:pre-wrap;overflow-wrap:anywhere;box-shadow:0 4px 12px #17263c0a;} pre code {background:none;color:inherit;font-size:inherit;} pre .hljs-keyword,pre .hljs-selector-tag {color:#c4b5fd;} pre .hljs-type,pre .hljs-built_in {color:#7dd3fc;} pre .hljs-number,pre .hljs-literal {color:#f9bb79;} pre .hljs-string {color:#bce5a5;} pre .hljs-comment {color:#9baec5;} pre .hljs-title {color:#a5d8ff;}
table {font-size:20px;width:100%;display:table;border-collapse:collapse;border:1px solid #d7deea;border-radius:5px;} th {background:var(--deep);color:#fff;font-weight:600;} td,th {padding:8px;border-color:#d7deea;} tr {background:white;} tr:nth-child(even) {background:var(--soft);} td strong {background:none;color:var(--deep);} th strong {background:none;color:white;}
blockquote {border-left:4px solid #d18b2b;background:#fff5e5;padding:10px 14px;margin:12px 0;color:#65471e;border-radius:0 6px 6px 0;} blockquote p {margin:0;} blockquote strong {background:none;color:#65471e;}
img {max-width:100%;max-height:320px;object-fit:contain;} .cols img {max-height:260px;width:100%;} .katex-display {color:var(--deep);background:var(--soft);border-radius:6px;padding:8px 10px;margin:10px 0;}
section.example {background:#fff;} section.statement {background:linear-gradient(115deg,var(--soft),#fff 78%);} section.summary {background:#edf2f8;} section.formula .katex-display {border-left:4px solid var(--accent);padding:12px;}
section.dfs-steps .cols img {max-height:195px;} section.dfs-steps table {font-size:19px;} section.dfs-steps td,section.dfs-steps th {padding:5px 10px;} section.dfs-steps h3 {margin-bottom:8px;}
section.lead {justify-content:center;background:linear-gradient(120deg,#14263f,#263b69 65%,#424171);color:#e2eaf8;border-top:7px solid #e6ac62;padding:55px 60px;} section.lead::before {content:'PCMS  /  2026.10.24';color:#edc791;left:60px;top:40px;} section.lead h1 {color:#fff;max-width:1050px;margin:0 0 24px;} section.lead p {font-size:24px;margin:8px 0;color:#cad6eb;} section.lead strong {background:none;color:#edc791;} section.lead::after {color:#a2b4d2;}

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

</style>

<!-- _class: overview method-summary -->

## Round 1111｜資料結構與方法總覽

<span class="caption">Codeforces 2247 · PCMS · 2026.10.31</span>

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

<span class="caption">n 為陣列長度／樹的頂點數；q 為修改次數；F 的 V = 網格格數。時間含初始化與所有修改。</span>

---

<!-- _class: overview -->

## 本次的教學路線

| 階段 | 題目 | 從例子建立的觀念 |
| --- | --- | --- |
| 操作與構造 | A、B、C | 不變量、前綴餘數、兩次操作上界 |
| 靜態到動態 | D1、D2 | XOR 交換圖 → 對齊區塊 → 線段樹合併 |
| 貢獻與標號 | E | 邊貢獻 → 深度預算 → 交替標號 |
| 路徑等價 | F | 完整路徑 → 支配樹 → 蘊含圖 → SCC |

每題先讀題意、觀察同一例子，再推導證明與成本。完整 C++17 集中於附錄，便於授課時跳過或課後複習。

---

<!-- _class: overview -->

## 這組題目需要甚麼知識？

| 題目 | 核心知識 | 學習目標 |
| --- | --- | --- |
| A Zero Sum | 模 4 不變量、逐位構造 | 必要條件也要證明充分 |
| B Yet Another Constructive | 前綴和、鴿籠原理、週期 | 同時保證存在與不存在 |
| C Inversion of a Subsequence | 奇偶性、分類討論 | 證明最優答案至多 2 |
| D1 / D2 XOR Sorting | 位元、連通分量、線段樹 | 靜態結構延伸至動態維護 |
| E Build a Tree | 邊貢獻、重心、貪心構造 | 把距離和化成深度和 |
| F Paths on a Grid | DAG DP、支配樹、LCA、SCC | 路徑集合的等價分類 |

---

<!-- _class: overview -->

## 先備與上課路線

- A–C：陣列、前綴和、取模、基本證明；建議先自行思考提示。
- D1：二進位與 XOR；D2 再加入線段樹的合併操作。
- E：樹的唯一路徑、子樹大小、貪心的可達範圍。
- F：先懂 DAG、LCA 倍增與 SCC；屬進階延伸。

**每次進入新題會明確更換例子；D1 → D2 沿用同一陣列。**

[開啟全部互動例子](examples.html) · HTML 中可逐步、播放、暫停及重播；列印保留靜態圖。

---

<!-- _class: a -->

## A｜題意與固定例子

<div class="cols">
<div>

![w:560px a-flip](20261031-figures/a-flip.svg)

</div>
<div>

### 相鄰兩格一起變號
陣列只含 −1、1；可操作任意次，問能否令總和為 0。

例：[1,1,1,1]，翻第 2、3 格就得到總和 0。

- 只能選相鄰兩格，不能單獨翻一格。
- 只輸出 YES / NO，不必輸出操作。
- n ≤ 100；先看一次操作對總和的影響。

> 提示：總和有哪些餘數永遠不變？

</div>
</div>

---

<!-- _class: a text-page -->

## A｜總和的模 4 不變

| 選中的兩格 | 變號後 | 總和變化 |
| --- | --- | --- |
| 1, 1 | −1, −1 | −4 |
| 1, −1 | −1, 1 | 0 |
| −1, −1 | 1, 1 | +4 |

所以 **S mod 4 永遠不變**；目標 0 的餘數是 0。

固定例子的 S = 4，通過必要條件；下一頁證明必定可行。

---

<!-- _class: a -->

## A｜為何條件也充分？

<div class="cols">
<div>

![w:560px interactive-a](20261031-figures/a-flip.svg)

</div>
<div>

### 從左到右固定前綴
目標前 n−1 格為 1,−1,1,−1,…。

第 i 格不對時，翻 i、i+1；已固定的前綴完全不受影響。

最後前綴和絕對值 ≤ 1，最後一格是 ±1，所以 |S| ≤ 2。

又 S mod 4 = 0，這個範圍只有 **S=0**。

> 必要且充分：S % 4 == 0。

[另開互動例子](example-a.html)

</div>
</div>

---

<!-- _class: a text-page -->

## A｜檢查與延伸

- 時間 O(n)，額外空間 O(1)；不需要真的執行構造。
- n 為奇數時，奇數個 ±1 的和必為奇數，程式自然輸出 NO。
- [1,1] 的和為 2：即使 n 是偶數，也不一定可行。
- 練習：固定例子的兩次操作為何足以證明可行，卻不是最少操作？

下一題改成正整數陣列：重點從「操作不變」轉到「控制所有短區間」。

---

<!-- _class: b -->

## B｜題意與固定例子

<div class="cols">
<div>

### 最短長度要恰好是 k
構造 n 個正整數，使和可被 m 整除的非空連續子陣列，最短長度恰好為 k。

1. 至少存在一段長度 k，和可整除 m。
2. 所有長度小於 k 的區間都不可以。

無解輸出 NO；有解輸出 YES 與陣列。

</div>
<div>

### 例：n=8，k=3，m=5
可用 [3,1,1,3,1,1,3,1]。

長度 3 的區間和是 5；長度 1、2 的和只會是 1、2、3、4。

n ≤ 2×10⁵，m ≤ 10⁹，輸出值 ≤ 10¹⁸。

> 若 k > m，前 m 個數是否一定已有合法區間？

</div>
</div>

---

<!-- _class: b text-page -->

## B｜無解來自鴿籠原理

若 k > m，因 k ≤ n，可以取前 m 個數。
考慮 **P₀=0, P₁,…,Pₘ** 的模 m 餘數。

```text
m+1 個前綴  →  只有 m 種餘數
          P_l ≡ P_r (mod m), l < r
          P_r − P_l ≡ 0 (mod m)
```

產生長度 r−l ≤ m < k 的合法區間，與最短長度 k 矛盾。
因此 **k ≤ m 是必要條件**。注意一定要包含空前綴 P₀。

---

<!-- _class: b -->

## B｜前綴餘數與區間的對應

<div class="cols">
<div>

![w:560px b-prefix](20261031-figures/b-prefix.svg)

</div>
<div>

### 先看公式，再看圖
定義 P₀=0，Pᵢ=a₁+…+aᵢ。

區間 (l,r] 的和是 Pᵣ−Pₗ。

所以區間和可被 m 整除，等價於兩個前綴餘數相同。

本例餘數 0,3,4 反覆出現；第一次重複相距 3，最短合法長度就是 3。

> 不必枚舉所有區間；比較兩個前綴就能描述一段。

</div>
</div>

---

<!-- _class: b -->

## B｜週期構造圖解

<div class="cols">
<div>

![w:560px interactive-b](20261031-figures/b-window.svg)

</div>
<div>

### 每個視窗看見一個大數
週期：[m−k+1, 1,…,1]，長度 k。

本例重複 [3,1,1]；移動視窗時，移出與移入的數相同，所以總和一直是 5。

長度 ℓ < k 時：
- 沒有大數：和為 ℓ < m。
- 有一個大數：和 ≤ m−k+ℓ < m。

所有數都正，因此短區間和在 **(0,m)**。

[另開互動例子](example-b.html)

</div>
</div>

---

<!-- _class: b proof-page -->

## B｜同時證明兩件事

<div class="cols">
<div>

### ① 長度 k：一定存在
每個長度 k 的視窗，恰好含一個大數與 k−1 個 1。

<div class="math-card">

$$ (m-k+1)+(k-1)=m $$

</div>

本例 k=3、m=5：**3+1+1=5**。

所以至少有一段和可被 m 整除。

</div>
<div>

### ② 長度 ℓ < k：一定不存在
短區間至多含一個大數，分兩種情況：

| 是否含大數 | 區間和 |
| --- | --- |
| 否 | ℓ < k ≤ m |
| 是 | m−k+ℓ < m |

所有數都正，因此 **0 < 區間和 < m**，不可能是 m 的倍數。

本例長度 1、2 的和只有 **1、2、3、4**。

</div>
</div>

<div class="lesson-strip">

**結論：最短長度恰為 k。**　k=1：每格填 m；k=m：每格填 1。
直接按週期輸出：時間 O(n)，額外空間 O(1)。

</div>

---

<!-- _class: c statement-page -->

## C｜題意與固定例子

<div class="cols">
<div>

![w:560px c-operation](20261031-figures/c-operation.svg)

</div>
<div>

### 選位置，再把所選值全部翻轉
給兩個 0/1 陣列 a、b，求 a 變成 b 的**最少操作數**；無解輸出 −1。

一次操作可選任意非空子序列，位置不必相鄰。

合法條件：所選位置在**操作前**，1 的數量必須是奇數。

左圖選 {1,2,4}：原本是 1,0,0，只有一個 1，所以合法；翻完尚未到達 b。

> 若只做一次，必須恰好選出所有 aᵢ ≠ bᵢ 的位置。

</div>
</div>

---

<!-- _class: c text-page -->

## C｜先排除 0 與無解

按此順序判斷：

| 條件 | 結果 | 理由 |
| --- | --- | --- |
| a=b | 0 | 已經完成，即使 a 全 0 或 b 全 1 |
| a 全 0 | −1 | 沒有任何奇數和子序列 |
| b 全 1 | −1 | 最後一次翻的位置原本須全 0，和為偶數 |

固定例子不屬於上述情況。不同位置 D={1,2,3,4}，
其中 a 的 1 有兩個，為偶數，所以**不可能只用一次**。

---

<!-- _class: c -->

## C｜兩次操作的可視化

<div class="cols">
<div>

![w:560px interactive-c](20261031-figures/c-flip.svg)

</div>
<div>

### 每次選中的 1 都是奇數個
a=[1,0,1,0]，b=[0,1,0,1]。

所有位置都不同，若一次完成，必須全選；但原本有兩個 1，因此不合法。

第一次翻 {1}，選中和 = 1。

第二次翻 {2,3,4}，操作前選中和仍為 1。

> 一次不行、兩次可行，最少為 2。

[另開互動例子](example-c.html)

</div>
</div>

---

<!-- _class: c text-page -->

## C｜兩次上界：D 中有 1

設 c 是 D 裡原本為 1 的數量。c 為奇數就直接翻 D，答案 1。

現在 c 為正偶數，所以 c ≥ 2。取 D 中一個 aᵢ=1：

- 第一次只翻 {i}，選中和為 1。
- 第二次翻 D∖{i}，這些位置尚未改過，選中和為 c−1，仍為奇數。
- 每個錯誤位置恰好翻一次，其他位置不動，故得到 b。

固定例子 c=2，正是上一頁的 {1} 與 {2,3,4}。

---

<!-- _class: c -->

## C｜兩次上界：D 中沒有 1

<div class="cols">
<div>

![w:560px c-borrow](20261031-figures/c-borrow.svg)

</div>
<div>

### 借兩格，最後還原
D 非空，且全部要由 0 變 1。

a 不全 0 ⇒ 有一致的 1，記作 q。

b 不全 1 ⇒ 有一致的 0，記作 p。

1. 翻 D∪{p,q}：原本只有 q 是 1，合法。
2. 翻 {p,q}：現在 p=1、q=0，仍合法。

D 各翻一次；p、q 各翻兩次，恢復原值。

</div>
</div>

---

<!-- _class: c text-page -->

## C｜把證明翻成判斷流程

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

---

<!-- _class: d -->

## D1｜題意與固定例子

<div class="cols">
<div>

### 輸入陣列，找最小交換門檻
下標從 0 開始；選一個非負整數 k。

只要 i XOR j ≤ k，就可以交換位置 i、j 的值；次數不限。

目標是讓陣列**非遞減**，相等的相鄰值也合法。

輸出最小可行 k；不必輸出交換步驟。

</div>
<div>

### 沿用官方樣例
| 下標 i | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| aᵢ | 2 | 5 | 3 | 4 | 1 | 6 |

排好後應為 [1,2,3,4,5,6]。

k 固定後，所有交換都用同一個門檻。

> XOR 的對象是下標 i、j；值再大，也不直接影響能否交換。

</div>
</div>

---

<!-- _class: d walkthrough -->

## D1｜先算一次 XOR，再看能不能換

<div class="cols">
<div>

### 不同位元得 1，相同得 0
| 下標對 | 二進位 XOR | 結果 |
| --- | --- | --- |
| 0、1 | 000 XOR 001 = 001 | 1 |
| 0、4 | 000 XOR 100 = 100 | 4 |
| 1、2 | 001 XOR 010 = 011 | 3 |

若 k=2，第一對可交換，後兩對不可直接交換。

</div>
<div>

### 不能直接換，仍可能繞路
k=2 時，1 與 2 的 XOR 是 3，不能直接交換。

但 1 可與 0 交換，0 可與 2 交換；沿路操作仍可交換兩個端點的值。

例如依序換 (1,0)、(0,2)、(1,0)。

> 這正是下一步要畫「交換圖」的原因：追蹤連通性。

</div>
</div>

---

<!-- _class: d walkthrough -->

## D1｜門檻 4 的實際交換過程

<div class="cols">
<div>

![w:560px d-swap](20261031-figures/d-swap.svg)

</div>
<div>

### 兩次交換就能完成
固定 k=4：

1. 交換 (0,1)，XOR=1 ≤ 4。
2. 交換 (0,4)，XOR=4 ≤ 4。

得到 [1,2,3,4,5,6]，因此 k=4 可行。

這只證明答案 ≤ 4；還要證明更小的 k 都不行，才能回答最小值。

> 不是求最少交換次數；答案 4 是交換門檻。

</div>
</div>

---

<!-- _class: d walkthrough -->

## D1｜完整輸入、輸出與要證明的事

<div class="cols">
<div>

### 一筆測資
```text
1
6 0
2 5 3 4 1 6
```

輸出：**4**。

第一行是測資數；6 0 是 n=6、q=0。D1 也要讀 q，只是它必為 0。

</div>
<div>

### 為什麼 k≤3 都失敗？
下標 0…3 的最高位都是 0，4…5 的最高位是 1。

兩側任選一對下標，XOR 至少為 4；k≤3 就無法跨界交換。

值 1 困在右側，但全域排序要求它到最左側，所以失敗。

4 可行且所有更小值不可行，答案才是 **4**。

</div>
</div>

---

<!-- _class: d -->

## D1｜交換圖與連通分量

<div class="cols">
<div>

![w:560px d-components](20261031-figures/d-components.svg)

</div>
<div>

### 邊表示一次合法交換
圖上畫的是 XOR 為 1、2、4 的邊；這些邊已足以連通各區塊。

同一連通分量內，可以沿路搬動元素；連通圖的邊交換能產生任意排列。

因此判斷能否排序，只需知道各個值能流動到哪些位置。

> 以 k=2 為例：前四格可任意排，但無法和最後兩格交換。

</div>
</div>

---

<!-- _class: d text-page -->

## D1｜為何答案是 0 或 2 的冪？

對 2ᵇ ≤ k < 2ᵇ⁺¹，合法邊不能改變下標中高於 b 的位元。
因此跨不過長度 **2ᵇ⁺¹** 的對齊區塊邊界。

另一方面，XOR 等於 1,2,4,…,2ᵇ 的單一位元邊已可連通區塊。
最後一塊即使不完整，也可反覆清除置位走到該塊起點。

所以同一範圍內增加 k 不會改變連通分量；最小可行值只能是左端點。
**已排序則 k=0；否則依序試 1,2,4,8,…。**

---

<!-- _class: d text-page -->

## D1｜在固定例子測試區塊

| k | 可重排的對齊區塊 | 各塊排序之後 | 可行？ |
| --- | --- | --- | --- |
| 0 | 每格獨立 | 2,5,3,4,1,6 | 否 |
| 1 | [2,5] [3,4] [1,6] | 2,5 / 3,4 / 1,6 | 否 |
| 2 | [2,5,3,4] [1,6] | 2,3,4,5 / 1,6 | 否 |
| 4 | [2,5,3,4,1,6] | 1,2,3,4,5,6 | 是 |

兩個相鄰塊能接起來，恰好需要 **左塊最大值 ≤ 右塊最小值**。
只掃描 min/max 就能檢查，不需要真的排序每一塊。

---

<!-- _class: d walkthrough -->

## D1｜時間與空間複雜度

<div class="cols">
<div>

### 時間：O(n log n)
| 步驟 | 成本 |
| --- | --- |
| 讀入、檢查是否已排序 | O(n) |
| 枚舉 k=1,2,4,… | O(log n) 個候選 |
| 固定 k，掃描各區塊的 min/max | O(n) |

同一個 k 下，各區塊互不重疊，所有內層迴圈合計只讀 n 個元素。

因此總時間為 **O(n) + O(log n) × O(n) = O(n log n)**。

</div>
<div>

### 空間：O(n)，額外 O(1)
程式用 vector<int> 儲存 n 個輸入值，所以總空間為 **O(n)**。

檢查時只維護 k、區塊邊界、min、max、上一塊最大值等常數個變數，額外空間 **O(1)**。

不需建立交換圖，也不必實際排序各區塊。

> 若輸入已排序，直接輸出 0；這種情況只花 O(n) 時間。

n=6 的例子測 k=1、2、4，第三次成功。

</div>
</div>

---

<!-- _class: d -->

## D2｜沿用 D1，加上修改

<div class="cols">
<div>

![w:560px interactive-d2](20261031-figures/d-tree.svg)

</div>
<div>

### 同一個排序問題，陣列會被修改
給定長度 n 的陣列 a，下標從 0 開始。選非負門檻 k，允許不限次交換滿足 **i XOR j ≤ k** 的位置 i、j。

每次問：**最小的 k 是多少，才能把目前陣列排成非遞減？** 已排序時答案為 0。

再給 q 次修改 p,x：把 a[p] 指派為 x，修改會保留。初始及每次修改後都輸出答案，共 q+1 個。

沿用 [2,5,3,4,1,6]：初始 4；a[1]←2 後仍為 4；再 a[4]←5 後為 0。

詢問不會真的排序陣列。q 最多 10⁶，需用線段樹快速維護答案。

[另開互動例子](example-d2.html)

</div>
</div>

---

<!-- _class: d walkthrough -->

## D2｜每次修改後，都重新問最小門檻

<div class="cols">
<div>

### 完整輸入
```text
1
6 2
2 5 3 4 1 6
1 2
4 5
```

輸出依序是 **4、4、0**，共 q+1 個答案。

</div>
<div>

### 修改會保留，排序只是詢問
初始：[2,5,3,4,1,6]。

讀到 1 2：把 a[1] 指派為 2，成為 [2,2,3,4,1,6]。

讀到 4 5：再把 a[4] 指派為 5，成為 [2,2,3,4,5,6]。

**算出答案時，不真的把 a 排序。** 下一次修改仍套用在目前原始位置。

重複值合法；最後已排序，所以答案是 0。

</div>
</div>

---

<!-- _class: d walkthrough -->

## D2｜為何需要 mn、mx 和 need？

<div class="cols">
<div>

### 同一個節點，回答兩種問題
mn、mx 描述這段的值域，讓父節點檢查左右是否能接起來。

need 描述這段內部，最少要開放到哪個交換門檻。

只存 mn、mx 不足以知道內部是否有序；只存 need 不足以比較左右邊界。

</div>
<div>

### 先看長度 2 的節點
[5,3]：mn=3、mx=5、need=1。

[3,5]：mn=3、mx=5、need=0。

兩段值域完全一樣，但第一段需要交換，第二段不用。

> 長度 2 的對齊位置只有最低位不同，交換門檻就是 1。

</div>
</div>

---

<!-- _class: d -->

## D2｜每個節點儲存甚麼？

<div class="cols">
<div>

![w:560px d-tree](20261031-figures/d-tree.svg)

</div>
<div>

### 三個量就能合併
mn / mx：區間最小值 / 最大值。

need：排好這段所需的最小 k。

葉子 need=0。父節點長度為 len：

1. mn=min(L.mn,R.mn)。
2. mx=max(L.mx,R.mx)。
3. need=max(L.need,R.need)。
4. 若 L.mx > R.mn，再納入 len/2。

本例根的 5 > 1，所以 need=4。

</div>
</div>

---

<!-- _class: d text-page -->

## D2｜合併公式為何正確？

- 若 L.mx ≤ R.mn，左右各自排好就已全段有序，所需 k 是兩子答案最大值。
- 若 L.mx > R.mn，存在跨半區的逆序。任何 k < len/2 都不能跨該界，故不行。
- k=len/2 時整段已連通，必可重排，所以這個下界能達到。

初始左半 [2,5,3,4] 的 need=2；右半 [1,6,∞,∞] 的 need=0。
第一次更新只把左半 need 改成 0，但根的 4>1，根仍為 4。
第二次更新後根的 4≤5，左右 need 都為 0，根變成 **0**。

---

<!-- _class: d -->

## D2｜把合併公式寫成程式

<div class="cols">
<div>

```cpp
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
```

</div>
<div>

### 程式對應證明
先保留左右內部需要的交換範圍。

若跨界有逆序，len/2 是不可跨越的下界，也是足以讓全段連通的值。

每次修改葉子後，沿祖先重新合併；根的 need 就是新答案。

完整讀入、補值與更新程式見附錄 D2。

</div>
</div>

---

<!-- _class: d text-page -->

## D2｜補值與更新路徑

把長度補成 2 的冪：本例補成 [2,5,3,4,1,6,∞,∞]。
∞ 比所有合法值大，已在最右側，不會引入新的逆序。

```text
更新 a[4]=5：
[4,5) → [4,6) → [4,8) → [0,8)
   5       (5,6,0)  (5,∞,0)    (2,∞,0)
```

只更新 O(log n) 個祖先；建樹 O(n)，總時間 O(n+q log n)，空間 O(n)。
實作使用 INT_MAX 當 ∞，輸入值最多 10⁹；原始下標不用減 1。

---

<!-- _class: e -->

## E｜題意與固定例子

<div class="cols">
<div>

![w:560px e-tree](20261031-figures/e-tree.svg)

</div>
<div>

### 從 n、k 造出一棵樹
輸入只有頂點數 n、目標 k，頂點標號為 1…n。

要自行選擇 n−1 條邊，組成連通、無環的樹；每條邊長度都是 1。

計算標號相鄰的 n 段距離：1→2、2→3、…、n→1，總和必須恰為 k。

本例 n=6、k=14，左圖是一個合法答案。

> dist(u,v) 是樹上唯一路徑的邊數；最後也要算 n→1。

</div>
</div>

---

<!-- _class: e walkthrough -->

## E｜把距離和拆成看得見的 n 段

<div class="cols">
<div>

![w:560px e-tree](20261031-figures/e-tree.svg)

</div>
<div>

### 每一項只看兩個指定標號
| 距離項 | 唯一路徑 | 邊數 |
| --- | --- | --- |
| dist(1,2) | 1–2 | 1 |
| dist(2,3) | 2–1–3 | 2 |
| dist(3,4) | 3–1–2–4 | 3 |
| dist(4,5) | 4–2–1–3–5 | 4 |
| dist(5,6) | 5–3–1–6 | 3 |
| dist(6,1) | 6–1 | 1 |

總和 14。這 n 段路徑可重複經過同一條邊。

</div>
</div>

---

<!-- _class: e walkthrough -->

## E｜相同頂點數，形狀與標號都會改變答案

<div class="cols">
<div>

![w:560px e-small](20261031-figures/e-small.svg)

</div>
<div>

### 暫用 n=4 理解目標
星形中心 1：距離為 1、2、2、1，總和 6。

鏈 1–3–2–4：距離為 2、1、2、3，總和 8。

同樣都是 4 個點、3 條邊，距離和卻不同。

若鏈改標為 1–2–3–4，距離為 1、1、1、3，總和又回到 6。

> 構造時既要選形狀，也要安排標號。

</div>
</div>

---

<!-- _class: e walkthrough -->

## E｜輸出的是邊，不是距離或深度

<div class="cols">
<div>

### 延續 n=6、k=14
輸入：
```text
1
6 14
```

一個合法輸出：
```text
1 3
3 5
1 2
2 4
1 6
```

</div>
<div>

### 如何檢查輸出？
1. 恰有 n−1=5 條邊，標號都在 1…6。
2. 所有點連通，且沒有環。
3. 按指定標號算六段距離，總和為 14。

有多解時，任何合法樹都可以。

無解時只輸出 −1；例如 n=4、k=7，之後會用邊的進出次數證明不可能。

接下來回到一般 n，推導 k 的範圍與構造。

</div>
</div>

---

<!-- _class: e -->

## E｜每條邊貢獻正偶數

<div class="cols">
<div>

![w:560px e-tree](20261031-figures/e-tree.svg)

</div>
<div>

### 刪邊後，看進出次數
刪任意一條邊，樹被分成兩側 X、Y。
這是分析單條邊的切割，與稍後構造的 A、B 分組不同。

依 1→2→…→n→1 走，跨到另一側後，必須再跨回來，才能完成閉合行走。

每條邊至少走兩次，且次數是偶數。

因此 **k 必須為偶數，k ≥ 2(n−1)**。

本例 n=6，下界為 10；星形樹達到。

</div>
</div>

---

<!-- _class: e walkthrough -->

## E｜先讓每段距離都能用深度計算

<div class="cols">
<div>

### 延續 n=6、k=14：先看成品
```text
       1（根，深度 0）
      /|\
     3 2 6     深度 1
     | |
     5 4       深度 2
```
例如 3→4 必須走 3→1→2→4。

所以 d(3,4)=1+2=3：正好是兩端深度和。

</div>
<div>

### 但同分支的兩點不一定成立
3→5 只走一條邊，距離是 1；深度和卻是 1+2=3。

**只有路徑經過根時，距離才等於兩端深度和。**

我們要安排標號，讓題目要求的六段
1→2→3→4→5→6→1 都經根。

下一頁：用兩組交替標號，保證這件事。

<!-- 上界證明移到本序列最後一頁的講者備註，先完成構造動機。 -->

</div>
</div>

---

<!-- _class: e walkthrough -->

## E｜分兩組，是為了交替標號

<div class="cols">
<div>

### 組間沒有邊，只能經根相連
```text
根：1
A 組：3—5       深度 1、2
B 組：2—4，6    深度 1、2、1
```
兩組共用根 1；B 組可以有多條接根分支。

**A→B 或 B→A 都必須經根。**

分組是構造方法，不是題目額外規定。

</div>
<div>

### 把偶數放 B，其他奇數放 A
```text
標號：1 → 2 → 3 → 4 → 5 → 6 → 1
組別：根→ B → A → B → A → B →根
```
每一段都經根，因此每段距離＝兩端深度和。

每個點在環中當一次起點、一次終點：
**總距離 k = 2 × 全部頂點的深度和。**

n=6 時 A 有 2 點、B 有 3 點；一般兩組大小相差至多 1，才能交替。

</div>
</div>

---

<!-- _class: e walkthrough -->

## E｜目標 14，等於把深度和湊成 7

<div class="cols">
<div>

### 從最簡單的星形開始
先把根以外的五個點都接到根。

| 狀態 | A 組深度 | B 組深度 | 深度和 |
| --- | --- | --- | --- |
| 星形起點 | 1,1 | 1,1,1 | 5 |
| 目標成品 | 1,2 | 1,2,1 | 7 |

目標深度和 = k/2 = 14/2 = 7。

**還缺 7−5=2，這就是 extra。**

</div>
<div>

### 同一棵樹，只改兩個接法
1. 把 5 從根下面，移到 3 下面：深度 1→2，extra 從 2→1。
2. 把 4 從根下面，移到 2 下面：深度 1→2，extra 從 1→0。

6 仍接根；兩組之間仍沒有邊。

最後深度和 0+1+1+2+2+1=7，
**總距離就是 2×7=14。**

一般：extra = k/2 − (n−1)。

</div>
</div>

---

<!-- _class: e walkthrough -->

## E｜take 是多增加的深度，不是新深度

<div class="cols">
<div>

### 先建立 A 組：剩餘 extra=2
第一個點 A₁（最後標號 3）只能接根：
```text
根 1 ─ A₁（3）
深度 0     1
path = [根, A₁]，h=1
```
它的深度仍是星形的 1，所以花費 0，extra 仍為 2。

path[d] 表示鏈上「深度為 d 的點」；h 是這條鏈的最大深度。

</div>
<div>

### 再加入 A₂（最後標號 5）
| 接在哪裡？ | 新深度 | 比星形多多少？ |
| --- | --- | --- |
| 根，深度 0 | 1 | 0 |
| A₁，深度 1 | 2 | 1 |

鏈目前只有深度 0、1，最多只能多花 1。
所以 take=min(extra,h)=min(2,1)=1。

**接到 path[1]=A₁ 下方，新深度為 2。**

現在 path=[根,A₁,A₂]，h=2；extra 從 2 變成 1。

記住：take 是「父親深度」，也是「比星形多出的深度」；新深度是 take+1。

</div>
</div>

---

<!-- _class: e walkthrough -->

## E｜換組重設鏈，但不重設剩餘預算

<div class="cols">
<div>

### 開始 B 組：extra 繼續是 1
A 組已建好 1—3—5；不能把 B 點接到 A 點下方，否則破壞兩組分離。

因此 B 組重新用 path=[根]，h=0。

| 新點 | take | 接在哪裡？ | 結果 |
| --- | --- | --- | --- |
| B₁（2） | min(1,0)=0 | 根 | 深度 1，剩 1 |
| B₂（4） | min(1,1)=1 | B₁（2） | 深度 2，剩 0 |

B 組鏈現在是 [根,B₁,B₂]，h=2。

</div>
<div>

### 最後加入 B₃（6）：預算已花完
take=min(0,2)=0，所以接到 path[0]=根。
**新點深度為 1；不是接在最深鏈尾。**

```text
      1（根）
     /|\
    3 2 6
    | |
    5 4
```
鏈仍是 [根,B₁,B₂]；6 沒有延長最深鏈，不加入 path。

五個非根點深度 1,2,1,2,1，總和 7。
兩次各多花 1，恰好用完 extra=2，距離和為 14。

</div>
</div>

---

<!-- _class: e walkthrough -->

## E｜程式如何逐點花掉 extra？

<div class="cols">
<div>

### 每組保存一條從根出發的最深鏈
path[d] 是鏈上深度 d 的點；h 是目前最大深度。

新增一點，若接在深度 take 的點下方，
新深度就是 take+1，比星形多 take。

```text
take = min(剩餘 extra, h)
新點接到 path[take]
extra -= take
```
若接在鏈尾，就延長鏈；換組時鏈重設為 [根]，extra 繼續沿用。

</div>
<div>

### 仍是 n=6、extra=2
| 新點（最後標號） | h | 多花 take | 深度 | 剩餘 |
| --- | --- | --- | --- | --- |
| A₁（3） | 0 | 0 | 1 | 2 |
| A₂（5） | 1 | 1 | 2 | 1 |
| B₁（2） | 0 | 0 | 1 | 1 |
| B₂（4） | 1 | 1 | 2 | 0 |
| B₃（6） | 2 | 0 | 1 | 0 |

**剩多少就最多花多少；花完後，新點都接根。**

容量 s 的組最多增加 0+1+…+(s−1)；兩組總容量足以覆蓋每個合法偶數 k。

<!-- 一般可行範圍：k 為偶數且 2(n−1)≤k≤floor(n²/2)。上界證明：取重心為根，各分支大小 s≤floor(n/2)，深度和≤Σs(s+1)/2。將容量集中成 a=floor(n/2)、b=ceil(n/2)−1 時最大，故 k≤2Σdepth≤a(a+1)+b(b+1)=floor(n²/2)。兩組鏈可達上界；逐點貪心在首次 extra<h 時一次花完餘額，之後接根，故中間所有整數 extra 也可達。 -->

</div>
</div>

---

<!-- _class: e -->

## E｜本例的形狀與標號

<div class="cols">
<div>

![w:560px e-tree](20261031-figures/e-tree.svg)

</div>
<div>

### 先造形狀，再交替標號
本例 n=6、k=14；需要深度總和 7。

A 組兩點深度 1,2；B 組三點深度 1,2,1。

根標成 1，其餘依 **B,A,B,A,B** 標成 2,3,4,5,6。

相鄰標號屬不同組，或其中一端為根。因此路徑經根，距離恰等於兩端深度和。

> 每個頂點在環狀標號中出現兩次，所以 k=2Σdepth。

</div>
</div>

---

<!-- _class: e -->

## E｜用同一棵樹驗算

<div class="cols">
<div>

![w:560px interactive-e](20261031-figures/e-tree.svg)

</div>
<div>

### 累加六段唯一路徑
| 標號對 | 距離 |
| --- | --- |
| 1→2 / 2→3 | 1 / 2 |
| 3→4 / 4→5 | 3 / 4 |
| 5→6 / 6→1 | 3 / 1 |

總和 **1+2+3+4+3+1=14**。

兩組各自可以有多個接根分支；不同組間的路徑仍一定經根。

[另開互動例子](example-e.html)

</div>
</div>

---

<!-- _class: e text-page -->

## E｜複雜度與實作檢查

- 本課程用兩組交替標號，將一般重心子樹排程簡化成固定順序。
- 每個頂點建一次、標號一次，時間 O(n)，空間 O(n)。
- n² 及 k 必須使用 long long；n=200000 時已超過 int。
- n=2 自然得到唯一一條邊，k 只能為 2。
- 先驗證偶數與上下界，再構造；最後輸出的是標號後的邊。

下一題更換為網格，目標由構造轉成「計算具有相同路徑行為的格子集合」。

---

<!-- _class: e walkthrough -->

## E｜完整流程（1/2）：檢查並建立兩組

<div class="cols">
<div>

### ① 檢查輸入，準備共用預算
```text
讀入 n, k
若 k 為奇數，或 k < 2(n−1)，
或 k > floor(n²/2)：
  輸出 −1，結束本組測試

extra = k/2 − (n−1)
建立暫時根 R；edges = 空串列
A 大小 = floor((n−1)/2)
B 大小 = floor(n/2)
```
根的深度是 0；其餘點以深度 1 為基準。
extra 是兩組共用的「額外深度」預算。

</div>
<div>

### ② 先做 A，再做 B
```text
對每組：
  path = [R]
  重複該組頂點數次：
    h = path 長度 − 1
    take = min(extra, h)
    建立新點 v，記入目前組
    記錄邊 (path[take], v)
    extra -= take
    若 take == h：
      把 v 加到 path 尾端
```
換組只重設 path，不重設 extra。
接下來再把暫時頂點換成輸出標號。

</div>
</div>

---

<!-- _class: e walkthrough -->

## E｜完整流程（2/2）：標號並輸出

<div class="cols">
<div>

### ③ 交替標號 → ④ 輸出邊
```text
根 R 的標號 = 1
A 組依建立順序標成 3,5,7,…
B 組依建立順序標成 2,4,6,…

對每條暫時邊 (u,v)：
  輸出 label[u], label[v]
```
先造形狀，最後才換成題目要的 1…n 標號。
標號交替分組，保證所需路徑都經過根。

</div>
<div>

### 同例 n=6、k=14
extra 從 2 用到 0；A 深度 (1,2)，B 深度 (1,2,1)。

```text
暫時邊           換標號後輸出
R — A₁              1 3
A₁ — A₂             3 5
R — B₁              1 2
B₁ — B₂             2 4
R — B₃              1 6
```
共 n−1=5 條邊；深度和 7，距離和 14。
每點、每邊只處理常數次：時間與空間皆為 O(n)。

</div>
</div>

---

<!-- _class: f -->

## F｜題意與固定網格

<div class="cols">
<div>

![w:560px f-grid](20261031-figures/f-grid.svg)

</div>
<div>

### 選一組格子，檢查每條完整路徑
網格中的 1 可走、0 不可走；從 S 到 T，每步只能向右或向下。

選非空格子集合 X，可包含障礙。

對每條完整 S→T 路徑：**要麼完全不碰 X，要麼經過 X 的所有格子**，X 才合法。

輸出合法 X 的數量，對 998244353 取模。

本例輸入三行為 110 / 111 / 011，左圖用 # 表示 0。

</div>
</div>

---

<!-- _class: f walkthrough -->

## F｜一條路徑對集合 X 只有兩種合法行為

<div class="cols">
<div>

### 合法：完全不碰，或全部經過
若 X={B,F}：

| 完整路徑 | 與 X 的交集 | 此路徑是否符合？ |
| --- | --- | --- |
| S,B,E,F,T | {B,F} | 是，全部 |
| S,B,E,H,T | {B} | 否，只碰一部分 |
| S,D,E,F,T | {F} | 否，只碰一部分 |
| S,D,E,H,T | 空集合 | 是，完全不碰 |

</div>
<div>

### 有一條反例，整個 X 就失敗
X 必須讓**每一條**完整路徑都符合。

因此 {B,F} 不合法：第二條路徑只經過 B，沒有經過 F。

「有一條路徑能串起全部格子」並不足夠。

用交集表示，對每條路徑 P 都必須有：

**P∩X = 空集合，或 P∩X = X。**

</div>
</div>

---

<!-- _class: f walkthrough -->

## F｜合法集合可以長什麼樣？

<div class="cols">
<div>

### X 是選中的格子，不是一條路徑
```text
S  B  #
D  E  F
#  H  T
```
選 X 後，逐條檢查完整 S→T 路徑。

**只要有一條路徑只碰到 X 的一部分，整個 X 就不合法。**

X 不必連成一片；{S,T} 中間不選格子也可以。

</div>
<div>

### 沿用路徑 S→B→E→F→T
| 選中的 X | 這條路徑碰到哪些？ | 判斷 |
| --- | --- | --- |
| {S,T} | S、T：全部 | 所有路徑都如此，合法 |
| {B,D} | 只有 B：部分 | 已有反例，不合法 |
| 兩個 # 格 | 一個也沒有 | 所有路徑都如此，合法 |

**{B} 也合法**：任何路徑不是碰到 B（全部），就是避開 B（全不碰）。

合法必須通過全部四條路徑的檢查；一條反例就能判定不合法。

</div>
</div>

---

<!-- _class: f walkthrough -->

## F｜完整輸入與計數目標

<div class="cols">
<div>

### 本例輸入與答案
```text
1
3 3
110
111
011
```

輸出：**14**。

本例只有 4 條完整路徑，但答案是 14 個格子集合；兩種數量不同。

</div>
<div>

### 為什麼不是枚舉所有集合？
3×3 有 9 格，共 2⁹−1=511 個非空集合，只有部分合法。

一般格數 V=nm 可達 10⁶；枚舉 2ⱽ 個集合不可行。

下一步：給每格記下「哪些完整路徑經過它」，把行為相同的格子歸在一起。

若完全沒有 S→T 路徑，所有非空集合都合法，答案為 (2ⱽ−1) mod 998244353。

</div>
</div>

---

<!-- _class: f -->

## F｜列出本例所有完整路徑

<div class="cols">
<div>

![w:560px interactive-f](20261031-figures/f-grid.svg)

</div>
<div>

### 四條路徑，兩次二選一
| 路徑 | 經過格子 |
| --- | --- |
| P₁ | S,B,E,F,T |
| P₂ | S,B,E,H,T |
| P₃ | S,D,E,F,T |
| P₄ | S,D,E,H,T |

每條都經過 S,E,T。

{S,T} 合法；{B,F} 不合法：P₂ 經過 B，卻沒經過 F。

[另開互動例子](example-f.html)

</div>
</div>

---

<!-- _class: f text-page -->

## F｜路徑集合就是等價類

令 P(v) 為經過格子 v 的完整路徑集合。good 集合內任兩格必有 P(u)=P(v)。

| 格子 | P(v) | 類別大小 |
| --- | --- | --- |
| S,E,T | {P₁,P₂,P₃,P₄} | 3 |
| B / D | {P₁,P₂} / {P₃,P₄} | 各 1 |
| F / H | {P₁,P₃} / {P₂,P₄} | 各 1 |
| 兩個 # | 空集合 | 2 |

大小 c 的類別可貢獻 2ᶜ−1 個非空子集，不能混選不同類別。
本例答案 **(2³−1)+4(2¹−1)+(2²−1)=14**。

---

<!-- _class: f -->

## F｜為何同類可任選，異類不能混？

<div class="cols">
<div>

![w:560px f-classes](20261031-figures/f-classes.svg)

</div>
<div>

### 用兩個方向說清楚
若 X 中任兩格的 P(v) 相同，經過其中一格的路徑就會經過全部，所以 X 合法。

若混入 P(u) ≠ P(v) 的兩格，必有一條路徑只經過其中一格，因此不合法。

所以每個合法非空 X，恰是某一類的非空子集。

類大小 c 有 2ᶜ−1 個選法；本例 7+4+3=14。

</div>
</div>

---

<!-- _class: f -->

## F｜先做雙向可達性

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

---

<!-- _class: f -->

## F｜支配樹：必經的前綴

<div class="cols">
<div>

![w:560px f-dom](20261031-figures/f-dom.svg)

</div>
<div>

### 支配 = 每條前綴都經過
u 支配 v：所有 S→v 路徑都經過 u。

把最近的嚴格支配者當父親，得到支配樹。樹上的祖先，就是所有必經點。

E 的前驅為 B、D。可以避開 B，也可避開 D；兩者共同必經祖先只有 S。

所以 parent(E)=LCA(B,D)=S。

同理 parent(T)=LCA(F,H)=E。

</div>
</div>

---

<!-- _class: f text-page -->

## F｜為何父親是前驅的 LCA？

所有到 v 的路徑最後都從某個前驅進入。
所以 v 的嚴格支配者，正是所有前驅的共同支配祖先。

- 只有一個有效前驅 p：每條路徑都經過 p，父親就是 p。
- 有兩個前驅 p,q：兩條祖先鏈的最近交點是 LCA(p,q)。
- 按列、行順序建立，左與上已處理，LCA 可用倍增即時查詢。

本例 E 的 B 與 D 可以二選一，所以 B、D 都不是 E 的支配者；
共同祖先 S 才是最近必經點。

---

<!-- _class: f -->

## F｜反向支配樹與蘊含圖

<div class="cols">
<div>

![w:560px f-reverse](20261031-figures/f-reverse.svg)

</div>
<div>

### 再問：後半段必經誰？
反轉方向，從 T 建第二棵支配樹；它描述 v→T 的必經格子。

反向 parent(S)=E，parent(E)=T。

對 v 連向前向、反向的父親：

**v→u 表示經過 v 的完整路徑必經 u。**

前向父鏈處理前綴；反向父鏈處理後綴。

</div>
</div>

---

<!-- _class: f -->

## F｜SCC：把互相可達的點分成一組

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

---

<!-- _class: f -->

## F｜本例的蘊含圖與 SCC

<div class="cols">
<div>

![w:560px f-scc](20261031-figures/f-scc.svg)

</div>
<div>

### 雙向可達就是同一類
前向父邊：E→S，T→E。

反向父邊：S→E，E→T。

合起來 S⇄E⇄T，形成大小 3 的 SCC，貢獻 7。

B、D、F、H 各自大小 1，共貢獻 4；兩個障礙另屬空集合類，貢獻 3。

> 總答案 14；只需線性條蘊含邊。

</div>
</div>

---

<!-- _class: f text-page -->

## F｜完整演算法與成本

1. 雙向 DP，分離 active 與空集合類別，先加 2ᶻ−1。
2. 正向、反向各建支配樹；每格加入最多兩條蘊含邊。
3. 求蘊含圖 SCC，每個大小 c 貢獻 2ᶜ−1。

令 V=nm。倍增建樹 O(V log V)，SCC O(V)，空間 O(V log V)。
本例 z=2，SCC 大小 3,1,1,1,1，結果再次得到 **14**。

接下來的完整程式分成 LCA、可達性、支配邊、迭代 SCC 四部分。
使用顯式堆疊，避免 10⁶ 格深鏈造成遞迴堆疊溢位。

---

<!-- _class: overview -->

## 總結｜遇到新題時先問甚麼？

| 題目 | 可帶走的提問 |
| --- | --- |
| A | 一次操作改變了甚麼？哪些餘數保持不變？ |
| B | 怎樣排除所有更短區間？前綴餘數是否必然重複？ |
| C | 一次操作是否唯一？能否證明很小的答案上界？ |
| D1 → D2 | 可交換圖的連通分量是甚麼？其資訊能否合併？ |
| E | 能否把全域距離轉成每條邊或每個深度的貢獻？ |
| F | 能否用等價類取代枚舉集合？誰是路徑必經點？ |

---

<!-- _class: overview -->

## 練習與來源

- A：不用執行操作，判斷 [−1,−1,−1,−1]。（YES）
- B：本例若改成 k=6,m=5，為甚麼任何構造都失敗？
- C：固定例子若只翻兩個 0，為甚麼操作不合法？
- D2：沿用兩次更新，說出根答案 4→4→0 的原因。
- E：用本例深度驗證每個標號恰好在距離和中出現兩次。
- F：本例為甚麼 {B,F} 不合法，而 {S,T} 合法？

[官方題解與提示](https://codeforces.com/blog/entry/155337) · [完整題目集](https://codeforces.com/contest/2247/problems)

題意與方法參考官方資料；本課程重新編寫證明、圖解與 C++。E 使用兩組深度貪心，F 使用 active 子圖與迭代 SCC。

---

<!-- _class: overview -->

## 附錄｜完整 C++17 與對照

以下程式與同目錄 A.cpp…F.cpp 一致；多頁程式依序接續。

- A / B：判斷不變量、輸出週期構造。
- C：按 0、無解、1、2 的順序分類。
- D1 / D2：區塊檢查、線段樹初始化與修改。
- E：先造形狀，再把暫時編號換成輸出標號。
- F：LCA → 可達性 → 兩棵支配樹 → 迭代 SCC。

[互動例子索引](examples.html) · 建議在 HTML 簡報中使用。

---

<!-- _class: a code-page -->

## 附錄 A｜完整 C++17

<div class="cols">
<div>

```cpp
#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int t; cin>>t;
    while(t--){
```

</div>
<div>

```cpp
        int n,s=0,x; cin>>n;
        for(int i=0;i<n;i++){cin>>x; s+=x;}
        cout<<(s%4==0 ? "YES\n" : "NO\n");
    }
}
```

</div>
</div>

<span class="caption">由左欄讀到右欄 · 完整檔案：A.cpp</span>

---

<!-- _class: b code-page -->

## 附錄 B｜完整 C++17

<div class="cols">
<div>

```cpp
#include <bits/stdc++.h>
using namespace std;
int main(){
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int t; cin>>t;
    while(t--){
        int n,k; long long m; cin>>n>>k>>m;
```

</div>
<div>

```cpp
        if(k>m){cout<<"NO\n"; continue;}
        cout<<"YES\n";
        for(int i=0;i<n;i++)
            cout<<(i%k==0 ? m-k+1 : 1)<<" \n"[i==n-1];
    }
}
```

</div>
</div>

<span class="caption">由左欄讀到右欄 · 完整檔案：B.cpp</span>

---

<!-- _class: c code-page -->

## 附錄 C｜完整 C++17

<div class="cols">
<div>

```cpp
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
```

</div>
<div>

```cpp
        int sa=0,sb=0,c=0;
        for(int i=0;i<n;i++){
            sa+=a[i]; sb+=b[i];
            if(a[i]!=b[i])c+=a[i];
        }
        if(sa==0 || sb==n)cout<<-1<<'\n';
        else cout<<(c%2 ? 1 : 2)<<'\n';
    }
}
```

</div>
</div>

<span class="caption">由左欄讀到右欄 · 完整檔案：C.cpp</span>

---

<!-- _class: d code-page -->

## 附錄 D1｜完整 C++17

<div class="cols">
<div>

```cpp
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
```

</div>
<div>

```cpp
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
```

</div>
</div>

<span class="caption">由左欄讀到右欄 · 完整檔案：D1.cpp</span>

---

<!-- _class: d code-page -->

## 附錄 D2｜完整 C++17

<div class="cols">
<div>

```cpp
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
```

</div>
<div>

```cpp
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
```

</div>
</div>

<span class="caption">由左欄讀到右欄 · 完整檔案：D2.cpp</span>

---

<!-- _class: e code-page -->

## 附錄 E｜完整 C++17

<div class="cols">
<div>

```cpp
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
```

</div>
<div>

```cpp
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
```

</div>
</div>

<span class="caption">由左欄讀到右欄 · 完整檔案：E.cpp</span>

---

<!-- _class: f code-page -->

## 附錄 F｜完整 C++17（1/3）

<div class="cols">
<div>

```cpp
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
```

</div>
<div>

```cpp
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
```

</div>
</div>

<span class="caption">由左欄讀到右欄，再接下一頁 · 完整檔案：F.cpp</span>

---

<!-- _class: f code-page -->

## 附錄 F｜完整 C++17（2/3）

<div class="cols">
<div>

```cpp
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
```

</div>
<div>

```cpp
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
```

</div>
</div>

<span class="caption">由左欄讀到右欄，再接下一頁 · 完整檔案：F.cpp</span>

---

<!-- _class: f code-page -->

## 附錄 F｜完整 C++17（3/3）

<div class="cols">
<div>

```cpp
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
```

</div>
<div>

```cpp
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
```

</div>
</div>

<span class="caption">由左欄讀到右欄 · 完整檔案：F.cpp</span>