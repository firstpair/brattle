# The Brattle Ferry

**Rattle and Blood, Side by Side**

[![The Brattle Ferry](cover/headboard.png)](https://firstpair.org/books/brattle/)

A practical First Pair guide to writing, testing and packaging the same programs in two systems languages. The manuscript and its runnable examples live here.

**Code licensing**

The paired [Blood](examples/blood) and [Rattle](examples/rattle) packages are available under Apache-2.0. The tag `v0.1.0` contains the Blood package alone at its root for `blood pkg add`. Use `main` for the book and both sets of sources.

## Read and run

[Book page](https://firstpair.org/books/brattle/) · [Web reader](https://firstpair.org/read/brattle/) · [PDF](https://firstpair.org/brattle/pdf/) · [EPUB](https://firstpair.org/brattle/epub/)

Five seats, a queue of `332`, and an invoice that must be accepted or refused as a whole. The six functions in each package cover splitting, reserving, boarding, decoding, walking the line, and committing a charter. The two client listings are in the package READMEs.

Use Bash and Python 3. Choose a machine with the appropriate compiler for each row.

| Check | Tools | Command |
| --- | --- | --- |
| Blood | [0.0.24](https://github.com/anomalyco/blood/releases/tag/v0.0.24), native toolchain | `scripts/check.sh blood` |
| Anthropic Rattle | [rat](https://github.com/querygraph/rat/tree/a2dd340d8ecff7f3e2106f2533d9d6f243cb3b5f), Docker with x86-64 Linux | `scripts/check.sh rat` |
| Foundation Rattle | [0.1.0-preview.3](https://github.com/rattle-foundation/rattle/releases/tag/v0.1.0-preview.3), x86-64 Linux, Cargo and the complete kit on PATH | `scripts/check.sh foundation` |

Each mode checks the package and the two-line receipt. The Rattle clients execute the same five assertion bodies. The Foundation mode also runs the proved executable. Run `scripts/refusal.sh` with the same argument to catch a deliberate error in an isolated copy. Run `scripts/den.sh` with rat to sign and consume a release in a disposable local Den. None of these scripts writes to a public registry.

The Blood check builds and runs the executable in two steps. In an x86-64 Linux container emulated on Apple silicon, `blood run` exited 255 even for a fresh greeting. To follow chapter 10 in that environment, use `blood build -o ./receipt && ./receipt` for the last step. The direct `blood run` command worked on native macOS.

## Install the examples

* Blood uses `blood pkg add github:firstpair/brattle@v0.1.0 --name brattle_ferry` from [the public tag](https://github.com/firstpair/brattle/tree/v0.1.0).
* rat uses `rat add brattle_ferry@=0.1.0` from [the Den](https://den.rattle.fast/p/brattle_ferry.html).
* Foundation uses `cargo rattle add brattle_ferry@0.1.0 --index https://den.rattle.fast/rattle-index/`. Include `brattle_ferry` in your crate’s `deps` as shown in chapter 10.

## Rebuild the text

The [chapters](book) use listing markers. Run `python3 scripts/assemble.py` to read the expanded Markdown in `build/brattle.md`. [FIRSTPAIR.md](FIRSTPAIR.md) describes the print, EPUB and web builds. The finished [cover](cover/brattle.png) and [headboard](cover/headboard.png) belong to this edition. The released example packages still refer to the first edition by its original title, *Blood and Rattle, Side by Side*.
