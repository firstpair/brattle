# Evidence for Continuous Proving II

Run `python3 summarize.py` in this directory with Python 3.10 or newer. It reads the six small tables here without a network connection or a compiler. The observations are from 26 December 2026, Pacific time, and from the morning after. There are three different sources of evidence.

* We rebuilt eight checkers for the 190-file experiment and timed the C++ builds for this paper.
* The Arena measured the submission and leaderboard runs. We joined their records. We did not rerun Mathlib for the paper.
* The project teams measured their own optimization experiments. Their counters belong to those experiments.

## The first pair

[PluPlu's generator](https://github.com/firstpair/pluplu/blob/fd9ab824c56edc3653cc83d14065b7948fafc4b4/tests/left_out.py) defines 45 pairs. Each export has five definitions named `warm1` through `warm5`, followed by `test`. The first pair differs in one constant reference, to `a2` in one file and `b` in the other. The two types `A` and `B` are distinct abstract constants. The experiment asks whether these applications are well typed.

Use a Git clone containing the PluPlu branches, including `opus/frames` and `astra/closed-eval`. The script checks the generator's SHA-256 before running it. It writes a new directory, leaving the clone alone.

```sh
lab=$(mktemp -d)
git clone --quiet https://github.com/firstpair/pluplu "$lab/pluplu"
git -C "$lab/pluplu" show fd9ab82:tests/left_out.py > "$lab/left_out.py"
python3 replay.py generate "$lab/pairs" "$lab/left_out.py"
diff -u "$lab/pairs/01-good-all.ndjson" "$lab/pairs/01-bad-all.ndjson"
```

The diff should show a single changed line. Its exit code is 1. The 90 files ending in `-all` are the generator's original exports. For `-none` we delete only the five definition records, keeping every name, expression row and reference intact. For pair 1 we also keep each of the five definitions by itself. This makes 90 + 90 + 10 files. Every invocation starts a new process. All reuse occurs within one file.

The following commands use the working directories from the builds below. A literal `{}` marks where the path to each export goes. The runner returns 1 for a disagreement. In the loop only the historical revision `300d6f8` should disagree. Look at the individual rows, since a process failure can also make a command fail.

```sh
python3 replay.py run "$lab/pairs" leanchecker +leanprover/lean4:v4.38.0-rc1 \
  --silent --from-export '{}' > "$lab/lean.csv"
for rev in f3b352e 300d6f8 fd9ab82 5f089bb; do
  mkdir "$lab/$rev"
  git -C "$lab/pluplu" archive "$rev" | tar -x -C "$lab/$rev"
  make -C "$lab/$rev" pluplu
  python3 replay.py run "$lab/pairs" "$lab/$rev/pluplu" -j 1 '{}' > "$lab/$rev.csv"
done
```

The four C++ builds used FTLC 0.4.24 on Apple silicon. The make target can fetch the pinned compiler. We used the already installed binary with `make pluplu FTLC=/absolute/path/to/ftlc`. For the other three projects, build each revision in a clean checkout and use the resulting executable. Run the Orleans command on x86-64 Linux with the same files.

| Source | Build for this experiment |
| --- | --- |
| [LeanOx 5a43965](https://github.com/querygraph/leanox/tree/5a43965cf8228158698cd92032b246539e3903c0) | `opam exec --switch=5.4.0+ox -- dune build --profile release -j 4 bin/main.exe` with Dune 3.24.2. The executable is `_build/default/bin/main.exe`. |
| [BLean 8f64aa0](https://github.com/querygraph/blean/tree/8f64aa04949bf2334de73f3cc0be819989272199) | Blood 0.0.23, `BLOOD_CC=$(command -v clang) blood build --release --lto=thin -o ./blean`. No profile training. |
| [Orleans 9c418c8](https://github.com/querygraph/orleans/tree/9c418c8d2c2e7da216b09127b98489020584312d) | `sh tools/arena-build.sh`. The script downloads the compiler from the public archive [rox-rattle-b7665f92a83a8442](https://github.com/querygraph/orleans/blob/9c418c8d2c2e7da216b09127b98489020584312d/tools/arena-build.sh#L22-L23), checks its SHA-256 and takes [Rattle library 3237c1496](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56). This is an unproved build. |

```sh
python3 replay.py run "$lab/pairs" "$LEANOX" check -j 1 '{}' > "$lab/leanox.csv"
python3 replay.py run "$lab/pairs" "$BLEAN" native -j 1 '{}' > "$lab/blean.csv"
python3 replay.py run "$lab/pairs" "$ORLEANS" check '{}' 1 --lean=format > "$lab/orleans.csv"
```

The columns `e61f5d0` and `orleans_6dd2fb5` in `replay.csv` were added on 27 December, for the two revisions that the Arena had taken in overnight. We generated the 190 files again, compared their SHA-256 with the manifest and ran them with the commands above, PluPlu on Apple silicon with FTLC 0.4.24 and Orleans on x86-64 Linux. Both gave the intended answer on every file.

In `replay.csv`, the first four columns are the generated manifest. The others are the runner's raw exit codes joined by file. We used macOS 26.2 on an Apple M1 Max, with Linux x86-64 under Docker for Orleans. We make no timing comparisons across these builds. Code 0 means acceptance and 1 means rejection. No decline, crash or timeout occurred. On `01-bad-all` we also checked the diagnostic for each entry. In Orleans, reason 9 is [APP_MISMATCH](https://github.com/querygraph/orleans/blob/9c418c8d2c2e7da216b09127b98489020584312d/kernel/src/check.rt#L35). Matching codes alone do not establish which part of a checker ran on every file.

## Matching the Arena records

The [public JSON](https://arena.lean-lang.org/results.json) changes. The extract in `arena.csv` fixes the observations used here. Its public rows came from [a159e694](https://github.com/leanprover/lean-kernel-arena/tree/a159e694f30351fd951c10bf65782698e3edbd1c), timestamp 2026-12-27 00:57:55 UTC. It has the three revisions above. Its Mathlib export has 6,744,548,877 bytes, format 3.2.0, Lean 4.38.0-rc1 and SHA-256 `69b9d2463f562f5aef126a74b64629fe55922370edccbbf00540c9c25a46c290`.

For PluPlu, the Pluca comparison of [the first job](https://github.com/leanprover/lean-kernel-arena/actions/runs/52022071837/job/160849166184) and [the second job](https://github.com/leanprover/lean-kernel-arena/actions/runs/52040704411/job/160908970533) supplied the columns headed by `ced652e` and `5f089bb`. These stand for [ced652e9](https://github.com/firstpair/pluplu/tree/ced652e9dee6e5993ea5ac2715fe4d3f26a076b4) and [5f089bbe](https://github.com/firstpair/pluplu/tree/5f089bbe50ff41a3846738ee872bc60dc5ccb0eb). There is no observation for either on the other nine files. Blanks mean absent. Every checker was configured for eight workers.

* Join on the Arena test name and `test_hash`. Preserve each run's `status`, `wall_time` in seconds and `instructions`. Exclude the twelve `either` cases from correctness counts. The two scored Orleans declines were `perf/discarded-argument-chain` and `renovation/169_byteArrayNotString`.
* For the four-way comparison take `perf/` rows present in the PR, excluding the one performance decline. For the two PluPlu revisions and the BLean comparison include it again. Sum before rounding. These are descriptive totals from separate CI jobs, with no estimate of variance.
* `arena-morning.csv` has the same 514 tests from the board of [8701363d](https://github.com/leanprover/lean-kernel-arena/tree/8701363daf6ca24f796b85b1892dfa4da3a4c3ee), timestamp 2026-12-27 08:48:24 UTC, with PluPlu [e61f5d0](https://github.com/firstpair/pluplu/tree/e61f5d096a6fcafb7c54fd06a648d24308c54d7a) and Orleans [6dd2fb5](https://github.com/querygraph/orleans/tree/6dd2fb5). Every test has the hash it had the evening before. The board had kept the runs of LeanOx and BLean, whose revisions hadn't changed, so their numbers are identical. The second table of seconds uses the same 52 files as the first.
* `arena-later.csv` has the same tests from the board of 2026-12-27 16:32:04 UTC, revision adb6c8a6, for the two checkers that had changed by then: PluPlu [79758f9](https://github.com/firstpair/pluplu/tree/79758f94e65c5fb9f34d06fe1a802c07ffd9bb43) and Orleans [6957560](https://github.com/querygraph/orleans/tree/6957560aa5e6b66da2a521fc944f6dd0d5f791cb). It also has the processor time. Idle time is the time on the clock less an eighth of that.
* The number 498 comes from an earlier developer suite reported in the PluPlu work log. It is a different set from the 505 PR cases and the 514 public cases.

## Attribution and local measurements

We used the commit histories, reviews and work logs from BLean and Blastra, PluPlu and Pluca, Orleans and Ordeal. The paper links the public changes. These additional details come from contemporaneous development records. The worktrees were active, so their latest branch tips need not match the published pins.

* Fable's first BLean review profiled a tuned build based on `6ea7bcf`. Callgrind on x86-64 counted 31.43 billion instructions on `Init` with one worker. The 53% category includes application evaluation, interning, closures and environments. The Apple silicon before-and-after figures come from the commit cited in source 11.
* PluPlu's Opus notes recorded a successful local test report at 17:23, withdrawal at 17:26 after rereading the change, and a fix at 17:50. The report and withdrawal concerned `300d6f8`, a descendant of `f3b352e`. The later submission branched separately from `f3b352e`. The two branches share a starting point. That submission did not need the repair. The revision merged later, `e61f5d0`, joins the two branches and contains both `300d6f8` and its repair.
* Blastra's fourth BLean review used a local working copy of `de1f9ee`. The one-worker test combined a comparison of two 6,000-term sums and one of two forms of a loop in a single declaration, `mixedBudget`. In `mixed.csv`, `base` is unchanged, `cap` delays another attempt across comparisons, and `scoped` restores the previous retry point when a comparison returns. The latter also changes the backoff policy. These nine observations come from `build/review/scoped-mixed.jsonl` in Blastra, in run order. All 1,346 tasks stayed on the fast path. They describe a prototype and do not isolate the effect of changing scope alone.
* In Ordeal the boundary test set the frame number to the last 32-bit value, then reused an application identifier for a literal. The old lookup returned the literal. See source 13 for the fix and source 8 for the tests and timing in the handoff. We did not repeat the forced rollover, the Blastra prototype or Fable's profiling for this paper.

## Compiler timing

With FTLC 0.4.24 and Homebrew Clang 21.1.8 on PATH, run `python3 build_time.py "$lab/pluplu"`. The timer covers make, compilation of the 19 source files in the pinned target and linking. It excludes the checkout, compiler installation and running the resulting binary. Each build starts without the executable. We let each driver use its default parallelism. The machine was shared and the filesystem cache warm. The four rounds in `build.csv` preserve within-round order.

## The ferry and registry

From the Brattle repository root run `papers/paper.py check`. For the working examples follow the [toolchain instructions](../../../README.md). Run `scripts/check.sh` and `scripts/refusal.sh` with each of `blood`, `rat` and `foundation`. Run `scripts/den.sh` with rat. We used Blood 0.0.24 for the ferry, rat 0.3.0 and Foundation 0.1.0-preview.3, and repeated the Blood check, its tests and the refusal with Blood 0.0.25. The results were the same. Both Blood test engines caught the early assignment. Both Rattle runs stopped on the `intact` clause. The clean clients printed `line 1 2` and `charter false 5`. The Den run used only the disposable local registry.

## The Rox experiment

[The full tank](tank.md) gives the four command-line results for the closing example and the exact inputs to [the replay script](tank.py). It runs separately from the historical checker experiments.
