# PCMS 20261212 - one combined Marp deck

One 95-slide lesson: introductory bitmask tutorial, P7519, CF 2267G New LRT, and QOJ 9300 So Many Possibilities.

Open [20261212.html](20261212.html) to present, or edit [20261212.md](20261212.md). Diagrams and five walkthroughs are embedded in the HTML for offline use. The authoritative generation sources are [sources/build_lesson.py](sources/build_lesson.py) and [sources/qoj9300_lesson.py](sources/qoj9300_lesson.py); rebuilds overwrite the generated Markdown.

Run `./rebuild.ps1` to regenerate the deck. Requirements: Python 3, Node/npm, Marp CLI.

## Folder organization

The top level contains the Markdown, HTML, README and rebuild entry point. All original MHTML statements/editorials, extracted reference text/HTML, generator/checking scripts and C++ solutions are in `sources/`. SVG assets are in `sources/figures/`, standalone walkthroughs in `sources/examples/`, and validation reports/screenshots in `sources/qa/`. No source materials were deleted.

## Sequence and example ledger

- Slides 2-14: bitmask tutorial; teams 1,2,3 and reveal order 2 -> 1 -> 3. The explicitly relaxed exercise counts all 6 orders before original constraints reduce the answer to 5.
- P7519 starts at slide 16: n=3, m=6, a=(1,2,1). Reveal order (2,1,3), greedy b=(0,1,2), contribution states 0 -> 2 -> 3. Fill remaining budget to obtain (0,1,5), final rank (3,1,2).
- CF 2267G starts at slide 39: n=3, m=3, c=(2,2,1). dp=(1,1,2,4), cnt=(1,2,5,12); contributions 10+4+1=15.
- QOJ 9300: slides 66-87, code on 94-95. n=3, m=3, a=(1,2,3). For dead set {1}, survivor words [2,3], [3,2], [3,3] each have weight 19/108, giving set probability 19/36. All set probabilities sum to 1; expected deaths are 13/12. Even-numbered minions form the left half, odd-numbered minions the right half.

QOJ follows the supplied editorial's death-subset, combinatorial counting and meet-in-the-middle approach. The slides derive an explicit fixed-survivor-word weight state. They explain why remaining health prevents treating a bare death-set/time state as an ordinary Markov probability.

## Validation

Compile `sources/p7519.cpp`, `sources/cf2267g.cpp`, `sources/qoj9300.cpp` with C++17 into the workspace `.tmp-slide-check` folder as `1212-p7519.exe`, `1212-cf2267g.exe`, `1212-qoj9300.exe`.

- `python sources/verify_examples.py`: three P7519 samples, four CF samples, 350 independent small-case comparisons.
- `python sources/verify_qoj9300.py`: two official samples, 200 exact health-vector comparisons, exact sample probabilities, and an n=15, m=100 case.
- `node sources/check-layout.cjs`: offline browser layout, images, math, embedded/standalone controls and prediction checkpoints. Uses Marp's installed Puppeteer package and Chrome/Edge, or `CHROME_PATH`.

Reports are in `sources/qa/`. The solutions were tested locally, not submitted to a judge.
