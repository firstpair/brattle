# Continuous Proving II on First Pair

slug: continuous-proving-ii
shelf: formal-verification, programming, querygraph
default_edition: full

## Ownership

This repository owns the text, the art and the evidence. First Pair owns the builder, the catalog and the uploads. Read `~/src/firstpair/AGENTS.md` before you publish.

The cover and banner are the supplied `continuous-proving-ii-cover.png` and `continuous-proving-ii-headboard.png` from the Art folder. The ferry and punched card illustrations come from the illustrated manuscript `1.0.0-16b50038`. The chart in the text plots the 45 invalid examples from the replay experiment. Each gold dot is a false acceptance by the experimental build named in the chart. To regenerate the chart from this repository's root, run

```sh
paper=papers/continuous-proving-ii
typst compile --root "$paper" --ppi 216 "$paper/art/replay.typ" "$paper/art/replay.png"
```

## Build

Run the checks in `evidence/README.md` and `papers/paper.py check` from the source checkout. After committing and pushing, build the edition.

```sh
papers/paper.py build continuous-proving-ii
```

## Publish

From `~/src/firstpair`, with both repositories clean and pushed:

```sh
publish_paper() {
  npm run library:publish -- "$HOME/src/brattle/papers/continuous-proving-ii" \
    --title "Continuous Proving II" \
    --kicker "White Paper" \
    --accent "#ad3826" --lang en \
    --description "One good definition made a bad proof pass. Fable, Astra and Opus follow the mistake through four Lean kernels. Try the companion experiment in Rox, then use rat to inspect a real proof in the Den." \
    --source "https://github.com/firstpair/brattle/tree/main/papers/continuous-proving-ii" \
    --tags "Lean,Formal verification,AI,OxCaml,Blood,Rattle,C++,Vox,Rox,rat,Den,Continuous Proving" "$@"
}
publish_paper --dry-run --no-build --no-deploy --no-icloud --no-smoke
publish_paper --no-deploy
```

The push of First Pair's repository deploys it. Compare the public PDF and EPUB with `dist`, and open the page, the reader and the chapters.

## Published editions

- 1.0.0 (`1.0.0-83f4e1d6`), 27 December 2026, with the four checkers and the Rox experiment at [First Pair](https://firstpair.org/books/continuous-proving-ii/)
