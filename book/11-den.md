# 11. Follow a release into the Den

Imagine a second harbor wants our boarding desk. Sending the last executable loses the specification, the tests and the exact versions that produced it. Sending a package gives the new operator something to examine and check again.

The two editions use the name `brattle_ferry` and version `0.1.0`. They have different manifests, build systems and byte identities. Always name the language when you quote a release. The Den's language views and the tools that consume the files answer different questions. A bookshelf helps you find the guide. An index helps a tool find a release. A proof record describes what was checked.

## Open the packages

@@file examples/blood/package.blood

Blood's `caps: []` is intentional. This package asks for no host capabilities of its own. Omitting a capability list can permit considerably more in a workspace. The library can subtract three from five without a terminal. Its separate client requests standard IO. Be careful about caller-supplied services when reviewing a library. A list of host capabilities alone does not exhaust what a caller can lend.

@@file examples/rattle/rat.toml

In rat, the empty dependencies section leaves this library on its own with the standard library. A client can grant specific packages permission for IO, foreign code, axioms or unproved modules. Before granting anything, read `rat why NAME` and `rat audit` to find the requesting package and the chain that led to it. Nothing in our arithmetic calls for any of those four grants.

## A real publication without a public upload

This experiment works on a clean checkout, even before a public release is admitted. It signs a new, isolated test registry. It needs a recent rat with `den index`, Docker and a proof-capable host. Run `scripts/den.sh` at the book root to perform it. The commands below show its main steps in a fresh shell. Keep the variables scoped to the experiment.

```sh
src=$PWD
lab=$(mktemp -d)
mkdir -p "$lab/den/index"
export RAT_DEN="$lab/den"
export RAT_DEN_KEY=$(rat den keygen "$lab/lab.key")
(
  cd "$src/examples/rattle"
  rat publish --to "$lab/den"
)
cd "$lab"
rat den check den
rat den prove den brattle_ferry 0.1.0
rat den site den
rat den sign den --key lab.key
```

The private signing key belongs outside the served directory. Use it only in this disposable lab. The script removes the lab when it exits. In the manual version, leave this shell after finishing so later commands do not keep consulting your local Den.

The publisher asks Rattle to prove the scute. The keeper checks the files and runs a separate proof on the assembled release. Signing names this set of releases for a client that has the corresponding public key. These are three separate decisions. An archive can arrive intact and contain the wrong boarding rule.

In the same shell, give the package to a new client. The package name and version are pinned explicitly here for reproducibility.

```sh
rat new gate --bin
cd gate
rat add brattle_ferry@=0.1.0
python3 "$src/scripts/client.py" rattle src/main.rt
rat tree
rat audit
rat lock --check
rat run
rat prove
```

Our audit reported `proved by the den with Rattle 3237c1496`. The client printed the two receipt lines, and the proof named both packages. That run checked an actual archive resolved through a signed list. A path dependency earlier in the book checked a working directory instead. During development you will want both experiments.

## What the public tools read

The [Rattle view of the Den](https://den.rattle.fast/) lists our scute. From a fresh shell, query it with `rat search brattle_ferry` and `rat info brattle_ferry`. Use the same `rat add brattle_ferry@=0.1.0` in a new application without the lab variables. Check the release number before using the exact pin.

The Foundation tool can read the Den's separate package index. Start a fresh Foundation client and use the following in its directory.

```sh
cargo rattle add brattle_ferry@0.1.0 \
  --index https://den.rattle.fast/rattle-index/
```

Check the crate's `deps` again. Keep the package metadata the command fetched. With a package that has other dependencies, `cargo rattle update` with the same index can resolve them. The index gives the Foundation tool a checksum for each archive. The rat grant policy and the signed Den history are separate mechanisms. Keep track of which client you used.

For Blood, the consumer is `blood pkg add`. The tagged Git recipe in the previous chapter is the reproducible source route for this edition. When using a Blood listing in the Den, take its exact repository URL, tag and hash from the release record. A mirror can have its own commit even when Blood computes the same package hash. Read `blood pkg info brattle_ferry` after the add. Keep the source consistent through the dependency tree.

The keeper also took the tagged Blood package through a private trial of the shared Den. Its copy had the same package hash. All six tests passed in both engines, and a fresh client printed the two lines from the pier. The five safety checks were proved. One precondition and three postconditions remained runtime checks. Look for a release record on `den.blood.fast` before using the mirror. The tagged Git command works independently of the listing.

## Check both archives

Take a look at the [public scute record](https://den.rattle.fast/index/brattle_ferry.json) and the [Foundation entry](https://den.rattle.fast/rattle-index/packages/br/brattle_ferry.json). The same library has two different checksums. rat receives a compressed tar archive with `rat.toml`. The Foundation client receives a zip with `Rattle.json`. Compare the program and the specifications inside the two packages.

```sh
den=https://den.rattle.fast
curl -fsSL "$den/pkg/brattle_ferry/0.1.0.tar.gz" -o ferry.tar.gz
base="$den/rattle-index/archives/brattle_ferry"
curl -fsSL "$base/brattle_ferry-0.1.0.zip" -o ferry.zip
shasum -a 256 ferry.tar.gz ferry.zip
for file in src/lib.rt specs/Lib.antt proofs/Lib.antt proofs/Invariants.antt
do
  tar -xOzf ferry.tar.gz "$file" > from-rat
  unzip -p ferry.zip "brattle_ferry-0.1.0/$file" > from-kit
  cmp from-rat from-kit || exit 1
done
```

Run this in an empty directory. All four comparisons were silent. The clients check the identity of the package they fetch. This extra step answers a question about the two clients together. Are they asking the two compilers to prove exactly the same files?

## A change worth a new version

Suppose a new operator wants an empty charter to fail. Both old clients would still compile if we kept the same signature. Their results would change. The Rattle contract currently promises success whenever every byte is consumed. Zero bytes consumed out of zero satisfies it. To implement the new policy we must change the promise or put the new rule in a separate wrapper.

Before submitting a revision, use `rat diff` against the previous release and read the contract change. `rat bump` can choose a version according to rat's compatibility rules. Also compare the Blood public signatures, read the conditions and rerun the empty-order test. A signature with the same argument types can conceal a policy change. Write it down in the release notes.

The [public submission for these examples](https://github.com/querygraph/den/pull/7) shows the archive, index entry and name ownership as separate files. A passing pull-request check and a signed public listing are different events. For releases that have been checked again, inspect the proof history and compare it with your own locked dependency set. You are shipping the latter.
