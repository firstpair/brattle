# Continuous Proving II on First Pair

slug: continuous-proving-ii
shelf: programming, querygraph
default_edition: full

## Ownership

This repository owns the text, the art and the evidence. First Pair owns the builder, the catalog and the uploads. Read `~/src/firstpair/AGENTS.md` before you publish.

The cover plots the 45 invalid examples from the replay experiment. Each gold dot is a false acceptance by the experimental build named in the chart. To regenerate from the repository root, use the series template with the paper's cover dimensions.

```sh
paper=papers/continuous-proving-ii
typst compile --root "$paper" --ppi 216 "$paper/art/headboard.typ" "$paper/art/headboard.png"
typst compile --root papers --ppi 128 --input paper=continuous-proving-ii \
  --input art=art/headboard.png papers/house/cover.typ "$paper/art/cover.png"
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
    --description "A good definition made a bad proof pass. Four Lean kernels, three coding agents and a reproducible experiment show what reviewers need to see when the software that checks a proof changes too." \
    --source "https://github.com/firstpair/brattle/tree/main/papers/continuous-proving-ii" \
    --tags "Lean,Formal verification,AI,OxCaml,Blood,Rattle,C++,Vox,Rox,Den" "$@"
}
publish_paper --dry-run --no-build --no-deploy --no-icloud --no-smoke
publish_paper --no-deploy
```

The push of First Pair's repository deploys it. Compare the public PDF and EPUB with `dist`, and open the page, the reader and the chapters.
