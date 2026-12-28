# Continuous Proving on First Pair

slug: continuous-proving
shelf: formal-verification, programming, querygraph
default_edition: full

This repository owns the text, the art and the evidence. First Pair owns the builder, the catalog and the uploads. Read `~/src/firstpair/AGENTS.md` before you publish.

## Build

Commit and push, then:

```sh
papers/paper.py build continuous-proving
```

## Publish

From `~/src/firstpair`, with both repositories clean and pushed:

```sh
publish_paper() {
  npm run library:publish -- "$HOME/src/brattle/papers/continuous-proving" \
    --title "Continuous Proving" \
    --kicker "White Paper" \
    --accent "#ad3826" --lang en \
    --description "What happens to a proof after the program ships? A Rust function, four Lean checkers and a registry that remembers show why CI/CD needs Continuous Proving and what Rox should do for people and agents." \
    --source "https://github.com/firstpair/brattle/tree/main/papers/continuous-proving" \
    --tags "Formal verification,CI/CD,Rattle,Blood,Rust,rat,Den,Lean,Rox,Continuous Proving" "$@"
}
publish_paper --dry-run --no-build --no-deploy --no-icloud --no-smoke
publish_paper --no-deploy
```

The push of First Pair's repository deploys it. Compare the public PDF and EPUB with `dist`, and open the page, the reader and the chapters.

## Published editions

- 1.2.0 (`1.2.0-83f4e1d6`), 27 December 2026, with the four books and the vision for Rox at [First Pair](https://firstpair.org/books/continuous-proving/)
- 1.1.1 (`1.1.1-a09b15d9`), 27 December 2026, with PluPlu's result: https://firstpair.org/books/continuous-proving/
- 1.1.0 (`1.1.0-a123da50`), 26 December 2026, with the author's preface
- 1.0.0 (`1.0.0-eec4bb91`), 26 December 2026
