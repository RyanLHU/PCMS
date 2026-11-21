# 2026.10.31 — Codeforces Round 1111 (Div. 2)

Open `20261031 Codeforces Round 1111.html` for the revised **72-slide Traditional Chinese lesson**. The adjacent `.md` is editable Marp source with ordinary image references and links, suitable for Markdown preview. `../index.html` links to the lesson and animations.

Pages 13–14 use a two-panel proof and an illustrated operation statement; sparse single-column teaching pages use larger type. The revision follows the October 24 deck: topic palettes, consistent headings, two-column diagrams and explanations, worked examples, proofs and implementation details. E now separates edge parity, the centroid upper bound and the depth-budget construction. F develops path equivalence, forward/reverse dominator trees and SCCs with diagrams. Complete C++17 solutions are retained in a balanced two-column appendix; the seven `.cpp` files are directly copyable.

D1/D2/E/F include eleven additional walkthrough slides: legal XOR swaps, complete input/output, persistent updates, tree-distance examples, and valid/invalid grid-cell sets. A dedicated D1 complexity page explains O(n log n) time, O(n) total space and O(1) auxiliary space. The first-page methods summary is retained.

## Interactive examples

Open `examples.html`, or use the embedded examples in the presentation:

- A: adjacent flips and fixing a prefix.
- B: sliding a length-3 window over the periodic construction.
- C: legal flips and the two-operation transformation.
- D2: persistent updates and the root answer 4 → 4 → 0.
- E: highlighting all six consecutive-label tree paths, totaling 14.
- F: comparing the four complete grid paths.

Each example has previous/next, play/pause and replay controls. Playback begins only when requested. The HTML presentation embeds its SVG diagrams and animation documents, so the presentation works offline as a single file. Standalone links require the adjacent `example-*.html` files. Printing replaces embedded examples with static diagrams.

## Rebuild

From the repository root:

```sh
python3 2027/20261031/build_lesson.py
npx @marp-team/marp-cli "2027/20261031/20261031 Codeforces Round 1111.md" --html -o "2027/20261031/20261031 Codeforces Round 1111.html"
python3 2027/20261031/finalize_html.py
```

`build_lesson.py` holds the solution content; `lesson_visuals.py` applies the teaching revision and generates 16 vector figures, six animated examples and their index. `finalize_html.py` embeds diagrams and upgrades the six marked illustrations to animations in the exported HTML only. `problem_walkthroughs.py` supplies the expanded D1/D2/E/F problem-reading pages. All four Python files are needed to regenerate the full presentation. The visual module reads the October 24 deck's embedded CSS to maintain the reference design.

## Verification

`python3.10+ 2027/20261031/verify.py` compiles all seven solutions and compares:

- A against exhaustive operation reachability for n≤7.
- B against all subarray sums for small parameter combinations.
- C against exhaustive shortest-path distances for n≤5.
- D1/D2 against explicit XOR connectivity on randomized arrays and updates.
- E against actual consecutive-label distances for every k and 2≤n≤22.
- F against explicit full-path signatures for all endpoint-free grids of sizes 1×1, 1×5, 2×2, 2×3 and 3×3.

These checks passed during the revision on 2026-10-31. On macOS, the check used Python 3.13 and Clang with a temporary standard-header compatibility shim for `bits/stdc++.h`; GNU g++ can compile the original sources directly.

`node 2027/20261031/check-layout.cjs` checks slide overflow, broken images, embedded controls, all standalone animation steps, replay, timed playback and mobile widths. `PUPPETEER_MODULE` and `CHROME_PATH` override its local defaults. Browser checks passed for 72 slides and six animations. Representative slide captures are in `qa/`.

Primary sources: [problem statements](https://codeforces.com/contest/2247/problems) and [official editorial](https://codeforces.com/blog/entry/155337). This is local verification, not an online judge submission.
