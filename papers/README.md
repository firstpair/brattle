# Papers

White papers from First Pair. Each has a folder of its own here, beside the book in this repository, with its own version and its own page in the library.

| Paper | About | Status |
| --- | --- | --- |
| [Continuous Proving](continuous-proving/paper.md) | What comes after CI/CD when software is written with its proofs | [1.2.0](https://firstpair.org/books/continuous-proving/) |
| [Continuous Proving II](continuous-proving-ii/paper.md) | What four Lean kernels taught us about engineering with AI | [1.0.0](https://firstpair.org/books/continuous-proving-ii/) · [Evidence](continuous-proving-ii/evidence/) |

## Add a paper

```sh
papers/paper.py new my-paper "My Paper" "What it is about"
papers/paper.py art my-paper headboard.png cover.png    # without a cover, it makes one
papers/paper.py build my-paper
```

Then write `my-paper/paper.md`, fill in what says TODO, and add a line to the table above. `papers/paper.py check` looks over all papers: numbered sources, settings that agree, a cover, no TODO left.

| In a paper's folder | |
| --- | --- |
| `paper.md` | The text. Each `#` heading is a page of the web edition. `[3]` points to the third source |
| `metadata.yaml` | Title, author, date and description |
| `book.build.json` | How First Pair's tools build it, and its version |
| `FIRSTPAIR.md` | Its name in the library and how to publish it |
| `art/` | `headboard.png` (2172 × 724) and `cover.png` (1024 × 1536) |
| `evidence/` | Scripts and data behind the paper's own numbers, if it has any |

`house/` has what all papers share: the print layout, the web style and the cover.

The four checker covers in `house/books/` are scaled copies of First Pair’s published covers for [LeanOx](https://firstpair.org/leanox/cover/), [BLean](https://firstpair.org/blean/cover/), [Orleans](https://firstpair.org/orleans/cover/) and [PluPlu](https://firstpair.org/pluplu/cover/). Both papers embed them for offline reading. The `casebooks` block keeps the same order and links in every format.
