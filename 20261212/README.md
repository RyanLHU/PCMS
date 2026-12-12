# PCMS 20261212 — one combined Marp deck

Open **20261212.html** for the presentation. Edit **20261212.md**, or preferably edit **build_lesson.py** and rebuild; the generator is authoritative. The style is adapted from the 20261205 lesson.

The single 71-slide deck covers P7519 滾榜 and Codeforces 2267G New LRT in Traditional Chinese. Diagrams and all four walkthroughs are embedded in the HTML and work offline. The separate example HTML files are optional standalone copies of the embedded walkthroughs.

Run `./rebuild.ps1` to regenerate Markdown and HTML. Requirements: Python 3, Node/npm and Marp CLI. Run `python verify_examples.py` after compiling the two C++ files into the workspace `.tmp-slide-check` folder as `1212-p7519.exe` and `1212-cf2267g.exe`. `node check-layout.cjs` uses the Marp Puppeteer installation and an installed Chrome or Edge browser, or `CHROME_PATH`.

## Introductory tutorial

Slides 2-14 teach bitmask encoding, AND/OR operations, a fixed 2 -> 1 -> 3 reveal trace, a deliberately relaxed subset-DP exercise, complexity, and the distinction between subset-state DP and binary transition grouping. P7519 starts at slide 16; CF 2267G starts at slide 39. The tutorial exercise ignores ranking/budget and counts 6 orders; the complete P7519 example counts 5.

## Continuous example ledger

- **P7519:** n=3, m=6, a=(1,2,1); original leader team 2. Reveal order (2,1,3), final rank (3,1,2). Original valid allocation in reveal order is (0,2,4); greedy allocation is (0,1,2), cost 3; fill the remaining budget to obtain (0,1,5). Increments (0,1,1) have weights (3,2,1), so contribution states are 0 → 2 → 3. Of all six permutations, five have minimum total at most 6.
- **2267G:** n=3, m=3, c=(2,2,1); legal jump lengths {1,2,3}. Trips [1,1,1], [1,2], [2,1], [3] have costs 6,4,4,1. dp[0..3]=(1,1,2,4), cnt[0..3]=(1,2,5,12). Contributions by length are 2×5 + 2×2 + 1×1 = 15. Repeated equal jumps are distinct marked occurrences for cost counting.

## Source and validation

Source statements and the P7519 editorial are the three supplied MHTML files. The 2267G derivation uses the solution supplied in chat, with explicit empty-path initialization and marked-occurrence justification. No external editorial lookup is needed.

`qa/correctness.json` records three P7519 and four CF official samples, 100 P7519 allocation/reveal simulations, and 250 CF comparisons against a direct total-cost recurrence. `qa/layout.json` records the final browser geometry, image, math, script and walkthrough checks; screenshots are retained in `qa/` for visual review. The C++ files have been checked locally, not submitted to either judge.
