# 13. A reader's verification record

Here is what was checked for this edition on 26 December 2026. These observations describe the committed examples. They are not a speed comparison. The checks spanned two machines. A proof kit, a Docker image and a native compiler start with different work already done.

## What to reproduce

| Check | Result | Scope |
|:---|:---|:---|
| `blood check` | Accepted | Types and ownership |
| `blood test --engine native` | 6 passed | Includes all 65,536 pairs for `board` |
| `blood test --engine vm` | 6 passed | Same suite in the interpreter |
| `blood profile --prove .` | 5 sites proved | Integer arithmetic and indexing |
| `rat test --prove` | 5 passed, tests proved | Rattle runner with test proofs |
| `rat prove` | Accepted | Library with the locked compiler |
| Foundation `cargo rattle prove` | Accepted | Same library and proof files |
| Foundation whole program | 11 steps, accepted | Replay client and library, cache disabled |
| Client output | Identical | Blood, rat, Foundation run and proved Foundation binary |
| Bad charter assignment | Rejected as expected | Both Blood test engines and both Rattle proof runs |

The Blood suite has one extra test. It enumerates the two byte inputs of `board`. The five paired tests cover the same stories, with the same constants. A test failure and an open goal are different observations. The deliberate failure in chapter 9 lives in a temporary directory and never enters a distribution archive.

## Identities worth keeping

* [Blood 0.0.24](https://github.com/anomalyco/blood/releases/tag/v0.0.24) identified its store vintage as `e480e909`. Run `blood guide language`, `blood guide ownership`, `blood guide testing` and `blood guide packages` with the installed compiler to read the matching cards.
* [Anthropic Rattle](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56) is the revision pinned in `rat.lock`. Its [guide](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/GUIDE.md) explains contract semantics. Its [threat model](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/THREAT_MODEL.md) describes the assumptions behind a verdict.
* [Rattle Foundation preview 3](https://github.com/rattle-foundation/rattle/releases/tag/v0.1.0-preview.3) supplied the Linux compiler, command and proof kit. The kit's build record identifies the source. Check `cargo rattle --version` before comparing a new result.
* [rat at the book revision](https://github.com/querygraph/rat/tree/a2dd340d8ecff7f3e2106f2533d9d6f243cb3b5f) and the [Den's keeper rules](https://github.com/querygraph/den) explain what is admitted and how an operator proves a release again. The printed version of rat was 0.3.0.

```
Anthropic Rattle
3237c1496bb7566637d2bacf51c67d8c984d4e56
Foundation compiler
5e4eded2ac5599c3f13a62d70219694c4853e85e
Blood release tag v0.0.24
41b020de0f8213cccfbd1d538d937ca0eb4b9c1a
Blood example tag v0.1.0
356f2ab2db1cccfebadd8855115e85b9bbce4c04
Blood package, BLAKE3
bcbadd8d82e0eb64a6e86010e224519fb939b73a569171ad202f13d1c7a107f8
Rattle scute archive, SHA-256
ef22769b7fdeea48845e017fa55b5360ec19537cbfd72c554993c0818ea4dd68
Foundation zip, SHA-256
093e102d70f15fd23ae5a32b26af7fa848ddb1c9e1fe94e6d50abc4f2ba451d7
```

The illustrated edition is called *The Brattle Ferry*. Both packages were released under the earlier book title, *Blood and Rattle, Side by Side*. We have kept their original files so that readers of either edition can check the same digests.

Each digest identifies a different object. Comparing their strings with one another tells you nothing. Compare each with the object that its tool reports.

## Keep reading

The [Blood Guide](https://firstpair.org/books/blood-guide/) is the short route to services, effects and packages. [The Rattle Guide](https://firstpair.org/books/rattle-guide/) takes the next step into AnTT. [The Rat Guide](https://firstpair.org/books/rat/) follows a package through a release and its checks. The two language shelves are [blood.fast](https://blood.fast/) and [rattle.fast](https://rattle.fast/).

When the next revision ships, keep one small test within reach. Five seats, two families of three, and the couple standing behind them. Ask who should get home tonight. Then ask which line of the program actually says so.
