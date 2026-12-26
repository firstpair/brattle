# 2. Get the same answer three times

The quickest route to the example is a checkout of [the book](https://github.com/firstpair/brattle). Its `main` branch contains both libraries. The tag `v0.1.0` deliberately opens on the Blood package alone so that Blood can find its manifest at the repository root.

```sh
git clone https://github.com/firstpair/brattle.git
cd brattle
```

Keep a shell at the checkout root. Commands starting with `scripts/` assume that location. Each of the three checks can run on a different machine. They need Bash and Python 3 as well as the tool named in the command.

| Tool | Edition used here | What it does in this book |
|:---|:---|:---|
| Blood | 0.0.24 | Checks the package, runs native and VM tests, builds the client |
| rat | 0.3.0, source `a2dd340d` | Resolves packages, runs Rattle in Docker, submits a scute |
| Anthropic Rattle | `3237c1496` | Checks the original Rattle source and AnTT proofs through rat |
| Rattle Foundation | 0.1.0-preview.3, `5e4eded2ac55` | Compiles the same source with its own proof kit and checks a whole program |

These are release identities. A development branch can move while you read this. A version string alone can also hide changes between two builds of rat. The last chapter gives the full revisions.

## The Blood bench

Get the archive for your host from [Blood 0.0.24](https://github.com/anomalyco/blood/releases/tag/v0.0.24). Check its digest against the release, unpack it and put the folder containing `blood` on your path. Use a host with a working native C toolchain. We ran this side on Apple silicon with the macOS archive.

```sh
blood --version
scripts/check.sh blood
```

The script runs the library first. Then it makes a temporary workspace with the library and a new application named `pier`. It takes the application straight from the Blood package's README. The final two lines should match the first chapter. To work just on the library, use a subshell so that the next recipe still starts in the right place.

```sh
(
  cd examples/blood
  blood check
  blood test --engine native
  blood test --engine vm
  blood profile --prove .
)
```

A clean `blood check` says that the types and uses of values passed inspection. The command does not try selling a charter. The two test runs do. Keep the profile output. We will account for every line of it.

## The rat bench

Install Git, a current Rust toolchain and Docker. Start Docker first. The following install selects a specific rat revision. Run it in a separate environment if you already have a different rat on your path.

```sh
cargo install --locked --git https://github.com/querygraph/rat \
  --rev a2dd340d8ecff7f3e2106f2533d9d6f243cb3b5f
rat --version
rat setup
scripts/check.sh rat
```

The compiler here targets x86-64 Linux. We used an existing container on an Intel Mac and repeated the rat check in a local Docker container on Apple silicon. Allow time and disk space for the prover on a fresh installation. If Docker cannot run x86-64 Linux programs on your host, move this bench to a machine that can. The source files will be identical.

The library has a `rat.toml`, a `rat.lock` and three places to look for meaning. The program is in `src/lib.rt`. The mathematical description of the line lives in `specs/Lib.antt`. The `proofs` directory explains how to check the loop. A Rattle package in the Den is called a *scute*.

## The Foundation bench

Get the Linux x86-64 compiler archive from [Foundation preview 3](https://github.com/rattle-foundation/rattle/releases/tag/v0.1.0-preview.3). Use Linux with Cargo and Python 3. Put the extracted directory containing `cargo-rattle` first on your path. Keep its `std` and `prove` directories alongside the compiler. A writable home outside the project lets the tool keep proof records.

```sh
cargo rattle --version
scripts/check.sh foundation
```

The same library directory also has `Rattle.json`. The Foundation command reads this manifest. The script runs `cargo rattle prove --no-cache` on the library, builds a client, runs it, proves the whole program and runs the resulting executable. You should see the same two-line receipt twice.

**What we ran twice.** The rat test runner executes each test separately. For a second, directly comparable execution, `scripts/replay.py` turns the five Rattle test bodies into ordinary client functions and calls them before printing the receipt. The script changes the harness only. Both Rattle compilers run those assertions and use the same untouched library. This is why you can reproduce the comparison without setting up a separate Bazel test module.
