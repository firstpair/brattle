# 10. Print a receipt

So far we have calculated everything in memory. The library does not need a terminal. The application does. That line between the two is where a literal translation becomes misleading.

@@pair pier

In Blood, `needs` names standard IO and `fails` names a possible error. The question mark propagates a failed write. The string interpolates the numbers and Boolean. The compiler can see the request for a service in the signature. A larger application can move that request outward and supply a different service in a test.

Rattle's `#[unconfined]` allows this `main` to perform unrestricted IO. It is a broad permission. Keep the function short. A proof about the seat calculation gives no guarantee that a printer has paper. Even a proved executable with this entry point has no postcondition promising that an audience saw particular text.

## Build a Blood application from the public tag

Use a new directory away from existing workspaces. Keep the package name `pier` because it appears in the namespace and the generated entry. Save the Blood listing above as `main.blood` in place of the generated greeting.

```sh
blood new pier
cd pier
blood pkg add github:firstpair/brattle@v0.1.0 --name brattle_ferry
blood pkg info brattle_ferry
blood check
blood run
```

The `--name` matters. The repository is named `brattle` and the library declares `brattle_ferry`. Omitting that argument produced a package name mismatch in our trial. Blood recorded the commit and the content hash in `package.lock`. Keep it. Another checkout can fetch those contents and use `blood check --frozen` to catch an unrecorded dependency change.

On native macOS, `blood run` printed the receipt. In an emulated x86-64 Linux container it exited 255 even for a new greeting. In that environment, use `blood build -o ./receipt && ./receipt`. The script uses this two-step form on both systems.

For a local edit, the library and application must be members of the same Blood workspace. Put their folders beside each other. Name the library folder `brattle_ferry` and put the following in `workspace.blood` above them.

```blood
Workspace { members: ["pier", "brattle_ferry"] }
```

From a fresh `pier`, run `blood pkg add ../brattle_ferry`. A path to a sibling alone failed when we left out the workspace. This is one reason the automated check builds its own short-lived workspace.

## Build a rat application from source

From the **book root**, choose a fresh folder and point at the checked-out library. Replace `src/main.rt` with the Rattle client above. The helper does that copy for you.

```sh
rat new pier --bin
cd pier
rat add brattle_ferry --path ../examples/rattle
python3 ../scripts/client.py rattle src/main.rt
rat tree
rat run
rat prove
```

The tree should have one edge from `pier` to `brattle_ferry`. Look for two package names when the proof finishes. Running the binary and checking the source contracts are separate actions. A successful `rat run` on its own provides only the former.

## Build the same client with the Foundation tools

Start again in the book root without a `pier` folder. Work in a separate checkout if you want to keep the rat project.

```sh
cargo rattle new --no-agents pier
cd pier
cargo rattle add --path ../examples/rattle
python3 ../scripts/client.py rattle src/main.rt
```

Open `Rattle.json`. In preview 3 the path command populated `packages` for us. We also had to list the library in the **crate's** dependencies. Without that line the compiler said that nothing named `brattle_ferry` was in scope. Here is the complete local manifest.

```json
{
  "name": "pier",
  "version": "0.1.0",
  "crates": {
    "pier": {"path": ".", "deps": ["std", "brattle_ferry"]}
  },
  "packages": {
    "brattle_ferry": {"version": "0.1.0", "path": "../examples/rattle"}
  }
}
```

```sh
cargo rattle run
cargo rattle prove --no-cache -j 2
target/prove/bin/pier
cargo rattle status
```

On the release we used, the proof command checked the library, the client and the program as a whole. It produced `target/prove/bin/pier`. We ran that file separately. The normal run and this executable agreed. The status report still called `pier::main` unconfined and showed that it has no contract.

## Read the two lines again

The output is `line 1 2` followed by `charter false 5`. Both clients start the charter with a fresh five. If you instead reuse the two seats remaining after the ordinary queue, you are modeling two successive transactions on one sailing. Predict the new output before you try it. The first party in the charter now fails immediately. A correct refusal preserves two seats.
