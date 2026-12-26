# The Brattle Ferry

slug: brattle
shelf: programming, querygraph
default_edition: full

## Ownership

This repository owns a single, original English edition, its art, the comparison labs and the two Apache-2.0 packages. No preview exists. First Pair owns the book builder, Blob manifest, catalog, format routes and readers. Follow ~/src/firstpair/AGENTS.md. The book version is independent of package versions. The Git tag v0.1.0 is the Blood package subtree, never the edition.

## Build

Use the installed First Pair publishing toolchain. Check the host and install or refresh it via publishing/scripts/install-toolchain.sh when necessary. Run the three modes of scripts/check.sh and scripts/refusal.sh on suitable machines as documented in README.md. Run scripts/den.sh with rat. Do not upload examples as part of the book build.

The illustrated edition uses the finished artwork in `cover/brattle.png` and `cover/headboard.png`. These are the copies of `brattle-ferry-cover.png` and `brattle-ferry-headboard.png` from the Art folder. The 1.0.1 edition replaces the first cover and carries its new title. The published 0.1.0 packages retain their original metadata.

From the source root, check the manuscript and build after committing and pushing the source.

```sh
python3 scripts/assemble.py
"$HOME/src/firstpair/publishing/scripts/build-library-book.sh" --repo-root "$PWD"
```

Inspect dist/VERSION.md, the image cover, the imprint, paired listings, HTML chapters and the reflowable EPUB. The builder verifies the stamp, imprint, resources and package.

## Publish

With both upstreams synchronized and a current verified dist, run from ~/src/firstpair:

```sh
publish_brattle() {
  npm run library:publish -- "$HOME/src/brattle" \
    --title "The Brattle Ferry" \
    --kicker "Rattle and Blood, Side by Side" \
    --accent "#00304b" --lang en \
    --source "https://github.com/firstpair/brattle" \
    --tags "Blood,Rattle,rat,Den,AnTT,Programming languages" "$@"
}
publish_brattle --dry-run --no-build --no-deploy --no-icloud --no-smoke
publish_brattle --no-deploy
```

The push triggers the existing production Git deployment. Check the live catalog, /books/brattle/, /read/brattle/, /read/brattle/chapters/, /brattle/pdf/ and /brattle/epub/ on firstpair.org. Compare downloaded payloads and versioned regular files under ~/icloud/books with dist. Keep generated First Pair metadata committed and pushed.
