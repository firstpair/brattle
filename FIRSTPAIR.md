# Blood and Rattle, Side by Side

slug: brattle
shelf: programming, querygraph
default_edition: full

## Ownership

This repository owns a single, original English edition, its art, the comparison labs and the two Apache-2.0 packages. No preview exists. First Pair owns the book builder, Blob manifest, catalog, format routes and readers. Follow ~/src/firstpair/AGENTS.md. The book version is independent of package versions. The Git tag v0.1.0 is the Blood package subtree, never the edition.

## Build

Use the installed First Pair publishing toolchain. Check the host and install or refresh it via publishing/scripts/install-toolchain.sh when necessary. Run the three modes of scripts/check.sh and scripts/refusal.sh on suitable machines as documented in README.md. Run scripts/den.sh with rat. Do not upload examples as part of the book build.

From the source root, to regenerate the art if changed, check the manuscript, then build after committing and pushing the source:

```sh
typst compile --ppi 216 cover/cover.typ cover/brattle.png
typst compile --ppi 144 cover/banner.typ cover/headboard.png
python3 scripts/assemble.py
"$HOME/src/firstpair/publishing/scripts/build-library-book.sh" --repo-root "$PWD"
```

Inspect dist/VERSION.md, the image cover, the imprint, paired listings, HTML chapters and the reflowable EPUB. The builder verifies the stamp, imprint, resources and package.

## Publish

With both upstreams synchronized and a current verified dist, run from ~/src/firstpair:

```sh
publish_brattle() {
  npm run library:publish -- "$HOME/src/brattle" \
    --title "Blood and Rattle, Side by Side" \
    --kicker "One ferry, six functions, two languages" \
    --accent "#086964" --lang en \
    --source "https://github.com/firstpair/brattle" \
    --tags "Blood,Rattle,rat,Den,AnTT,Programming languages" "$@"
}
publish_brattle --dry-run --no-build --no-deploy --no-icloud --no-smoke
publish_brattle --no-deploy
```

The push triggers the existing production Git deployment. Check the live catalog, /books/brattle/, /read/brattle/, /read/brattle/chapters/, /brattle/pdf/ and /brattle/epub/ on firstpair.org. Compare downloaded payloads and versioned regular files under ~/icloud/books with dist. Keep generated First Pair metadata committed and pushed.
