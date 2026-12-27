# Executive summary

This Rust function has a proof.

```rust
pub fn get(s: &[u8], i: usize) -> u8 {
    if i + 1 > s.len() { return 0; }
    unsafe { *s.get_unchecked(i) }
}
```

Rattle, Anthropic's verified language, reads Rust too, and it proves that `get` never reads outside its slice. The proof is right. Yet build the same function with `cargo build --release`, call it with the largest `usize`, and it does read outside its slice. A program built by Rattle stops when an addition overflows. In Cargo's release build, `i + 1` wraps around to zero.

Until 23 December 2026 our own registry would have marked such a crate "proved" and said no more. Now the den marks each crate that has unsafe code, and rat says which build the proof is about.

That correction is the subject of this paper. A proof is a claim about exact code, exact dependencies, an exact prover and an exact build. All four keep moving after the release, so somebody has to keep proving.

The argument has five steps.

1. **Software engineering has turned toward formal verification, and it won't turn back.** AI writes more code than people can read, and the same models have made proofs affordable. Established languages will grow a way to prove programs, or they will fade.
2. **New languages can now arrive whole.** Rattle and Blood were usable by coding agents on the day they appeared, and people came within weeks.
3. **Rust will be carried over.** Rattle has a mode for Rust, and we built Rox to bring existing crates across.
4. **CI/CD gets a third stage.** Continuous Proving accepts packages that are proved in part, says exactly which parts, and keeps improving them.
5. **The registry has to remember.** We built a package manager, rat, and a registry, the den, to track what is proved, by which prover, against which versions, and since when.

## Recommendation

Write contracts for the few functions that would hurt you most. Let agents work on the proofs, and keep people in charge of what is claimed. Prove again every night with the newest dependencies. Ask your registry for a record instead of a badge.

# The turn

In 2009 the seL4 team had proved an operating system kernel correct. Its 8,700 lines of C had taken 20 person-years and 200,000 lines of proof [1]. At that price almost nobody asked for proofs.

The price is falling fast. In 2025 the authors of a large benchmark reported that language models had gone from 68% to 96% on verification in Dafny within a year [2]. That December Martin Kleppmann predicted that AI would bring formal verification into the mainstream [1]. Large companies already rely on proofs in their daily work:

- Microsoft verifies new Rust code in SymCrypt, its cryptographic library. The first complete proofs cover ML-KEM and SHA-3 code that runs in Windows Insider builds [3].
- Amazon doesn't release a new version of the Cedar policy language unless its model, proofs and comparison tests are up to date [4].
- The campaign to verify Rust's standard library checks more than 16,000 proof harnesses on every code change [5].

The second force is reading. John De Goes, who runs an engineering firm, describes pull requests of 20,000 lines, sometimes 80,000, that nobody reads in full [6]. Tests only try some inputs. When people can't read the code, they need something shorter that they can read and a machine can check. That is what a contract is.

Established languages feel it too.

| Language | What is being added | How far it goes today |
| ----- | -------------- | -------------- |
| C++ | Contracts, in C++26 [7] | Checked while the program runs, not proved |
| Rust | Kani, Verus and others, and the standard library campaign [5] | Tools beside the compiler, and much still open |
| Kotlin | SnaKt, a compiler plugin from JetBrains [8] | Early, with large parts of the language unsupported |
| Scala | Stainless, from EPFL [9] | Verifies a subset of the language |
| Ada | SPARK [10] | In industrial use for decades |

I expect the languages that finish this road to stay. The others will go the way of COBOL. Their programs will run for decades, agents will maintain them, and nothing new will start there. That is a forecast. But the next generation of software will be written with its proofs from the first line, because that is becoming the cheapest moment to write them.

# Languages that arrive whole

A new language used to need ten years for its books, its editors, its libraries, and a generation of programmers. The slow part was us. Loyalty to a language was mostly the price of leaving it.

Coding agents pay that price now. Anomaly released Blood in December 2026, and Anthropic published Rattle on the 17th. Both repositories came with instructions written for agents [11, 12]. So vibe coding worked on the first day: the one who had to learn the language was the model.

I counted what followed for Blood. A public list of projects named 1,475 repositories made since 7 November, the day the language was announced. They belong to 840 people and 107 organizations [13]. The list has weekend toys as well as databases, so it measures interest and not quality. For Rattle, nine days after its release, there were three package registries and a community foundation [14].

Communities are moving as well. I see Scala and Kotlin veterans suddenly writing Blood, and people coming over from Effect, the TypeScript library. Blood's creator, Kit Langton, took both roads himself: his public work goes from Scala libraries through Effect to a language of his own [15]. The count shows where the crowd comes from. Of the 840 people, 734 had at least three earlier projects of their own on GitHub.

| Earlier language | Used it at all | Had three or more projects in it |
| --- | ---: | ---: |
| TypeScript | 78% | 56% |
| Rust | 42% | 18% |
| Kotlin | 12% | 2% |
| Scala | 4% | 2% |

So the veterans are a small group so far, and the crowd comes from TypeScript. For anybody who maintains a language, that is the finding to worry about. One of the largest communities in the industry has people who will try a new language within weeks of hearing about it.

## New doesn't mean verified

Rattle proves its contracts, down to the bytes of the program. Blood has contracts too, written `requires` and `ensures`, but it checks them while the program runs. Its compiler proves some overflow and bounds checks in advance, and its test library can check a small model completely.

We planted six small bugs in the same functions in both languages [16]. Rattle's prover refused all six, and Blood built all six. Blood was also faster in every speed test. We chose the contest, and proof is Rattle's home ground, so take it as an illustration.

Both are harbingers. Rattle demonstrates that verification can be built in. Blood demonstrates how fast people move when a language feels good and agents do the learning. I expect the next languages to do both, and Blood to grow proofs, since the place to write them is already in its syntax.

# Rust gets carried over

Nobody will rewrite every Rust crate by hand, and nobody has to. Rattle has a mode for Rust. In it an ordinary Rust file gets a proof of memory safety with no contracts written. Overflow and bad indices stop the program. What this proves is that the code has no undefined behavior. It doesn't prove that the answer is right.

Real crates resist. They use procedural macros, unions, and generic code that Rattle can't read yet. So we built Rox. It takes a crate function by function and says which are safe, which can't panic, and which it couldn't settle. Where something small stands in the way, it makes a changed copy, which we call a *roxie*. The copy's page lists each change with its reason.

On 26 December 2026 the den held 290 Rust crates. Rattle had proved 192 of them to be free of undefined behavior, in the build it was proved for. Of the others, 95 are on our public list of open work. In 82 of those, at least half of the functions have an answer, and the numbers grow:

| Crate | When it came in | Now |
| --- | ---: | ---: |
| percent-encoding | 24 of 26 | all proved |
| hashbrown | 107 of 691 | 615 of 698 |
| libm | 50 of 270 | 269 of 277 |
| bytes | 53 of 457 | 273 of 457 |

The numbers count functions with an answer: safe, or safe if the parts that Rox set aside are. That is no proof of the whole crate, and the den says so. But hashbrown is the hash table inside Rust's own standard library, and it would be absurd to file it under "not proved" and stop looking.

# Proof is not black and white, and it doesn't stand still

A real package is a patchwork. An honest record needs more words than *yes* and *no*.

| What a record can say | What it means |
| ------ | --------------- |
| Proved | It holds for every input, with this code, these versions, this prover and this build |
| Proved if | It holds as long as some named parts do, which nobody has proved |
| Checked as it runs | A contract that stops the program when it is broken |
| Tested | It held for the inputs that somebody tried |
| Assumed | Somebody asserts it: an axiom, a foreign function, a model of the hardware |
| No answer | The prover ran out of time or can't read the code |
| Failed | There is no proof with these versions, though the code may still be right |

Tools have begun to talk this way. Blood's test library answers with one of five words: proved, bounded, sampled, violated or unknown [11]. A registry should be no less exact.

And the patchwork moves. The code changes with each release. So do the packages below it. The prover changes: a new version can refuse an old proof, or close a hole that let a false one through. Even the claim changes, when people notice that they proved the wrong thing. A release that nobody has touched can lose its proof overnight.

Hence the practice this paper is named for.

> **Continuous Proving** accepts packages that are proved in part, says exactly which parts, and runs a process that keeps improving them. Whatever is already proved, it proves again when something underneath moves.

CI tests it. CD ships it. CP keeps proving it. The first two finish their work at the release, and the third starts there.

![After the release, the work goes round: the record shows what is open, the most useful part is tried next, and only what the prover accepts gets into the record.](art/loop.svg){width=74%}

# Build tools become proof-aware

A build tool used to ask two questions: does it compile, and do the tests pass? A proof-aware one also asks what the code claims, what each claim rests on, and whether it still holds here.

rat is our package manager. It asks those questions today.

- **Contracts decide version numbers.** `rat publish` compares what a package requires and ensures with its last release. It refuses a number that is too small for the change.
- **Unproved parts need permission.** A package that does input or output, calls foreign code, assumes axioms or skips proofs is refused until your project allows it, however deep in the tree it is.
- **Proofs are checked against your versions.** `rat prove` uses the exact versions in your lock file, and not those that the author had.

# The registry remembers

No build tool can know what happened to a package last night. That is a registry's job, and the den does it.

- **It proves its releases again.** A nightly job starts from nothing and takes the newest versions below each package. The first full run, on 26 December, proved all 27 releases of Rattle packages in 14 minutes on one machine.
- **Failure and silence are different.** Running out of time is recorded as no answer. A failure is recorded as a failure, and nobody can take it back unseen, because the signed record only grows.

- **Checks run apart from the key.** The machine that tries a package can't sign anything, and the one with the key runs none of the package's code.

This is one entry from the public record:

```json
"rattle_h2": [{
  "version": "0.1.0",
  "prover": { "name": "Rattle", "version": "3237c1496bb7…" },
  "with": { "h2_core": "0.1.0", "rattle_transport": "0.1.0" },
  "result": "proved",
  "first": 1798325006, "last": 1798325006, "runs": 1
}]
```

As far as we know, the den is the first proving registry for more than one language: packages for Rattle and Blood, and Rust crates. They share one signed list, so a change to any of them has to pass the checks of the whole den. They don't share a vocabulary they haven't earned. A Blood page says how many safety checks were proved in advance, and that the contracts are only checked while the program runs. It doesn't call the package "proved". The [Blood shelf](https://den.blood.fast) opened on 26 December 2026 with one package.

# The design ahead

What follows is where we want to take this. Most of it isn't built. Each part starts from what the den does now.

## Give every proof an address

Today's record names the package, the versions, the prover and the result. The claim itself, the build and the assumptions still live in the text of a page. They belong in the record:

```json
{
  "claim": "get: no read outside its slice",
  "code": "sha256:9f2c…",
  "with": {},
  "prover": "Rattle 3237c1496",
  "build": { "overflow": "stops", "panic": "ends the program" },
  "assumes": ["the model of x86-64 and Linux"],
  "result": "proved",
  "checked": "2026-12-26"
}
```

rat already prints the build settings that a proof needs. With an address, any tool could compare them with yours. The function at the start of this paper would then be flagged in an ordinary Cargo release, and nobody would have to read a footnote.

## Let anyone bring a proof

Taking a stranger's code means trusting the stranger. Taking a stranger's proof doesn't, as long as you read the claim and trust the checker. George Necula built proof-carrying code on this in the 1990s [17]. We know of no package registry that uses it. They tie the proof to the author's release.

We want to separate them. A release stays fixed, byte for byte, while evidence about it keeps arriving. A student, a rival or a swarm of agents could send a proof about a function that was published three years ago. It would come as a layer that may add proofs and may not touch code or contracts. The den would check it, and record it under the sender's name. Everybody who uses that release would know more about it, without upgrading anything.

Open source learned to accept code from strangers by reviewing it. Proofs can scale further, since the review is mechanical.

## Prove only what a change can reach

Our nightly run proves whole packages from nothing. At 27 releases that costs 14 minutes. At 27,000 the same pace would take almost ten days.

A proof about a function rests on a short list: its body, its contract, the contracts of what it calls, the definitions that the claim uses, the prover and the build. If a function below changes its body and keeps its contract, nothing above it has to be proved again. Dafny already reuses results this way inside a project [18]. A registry could do it across all packages, so that one check pays for everybody.

A cache can be wrong, though. So a slower run from nothing should keep going behind it, as an audit.

## Let the ratchet hold

A build that loses a proof should say so, the way it reports a failing test. The rule is short: the set of proved claims may grow by itself, and it shrinks only with a name and a reason.

The same goes for what you install. A project could write down the least it accepts:

```toml
# A sketch. rat doesn't read this yet.
[policy.proof]
default  = "proved-if"
network  = "proved"      # whatever talks to the network
dev      = "tested"      # whatever only the tests need
max-age  = "30 days"     # since the last check
on-loss  = "stop"        # a dependency that loses a proof
```

## Turn version numbers into theorems

A new release is compatible if every caller that kept to the old contract is still fine. In logic: the old requirement implies the new one, and the new promise implies the old one. Barbara Liskov and Jeannette Wing described this rule for subtypes in 1994 [19].

rat compares contracts as text today, and calls a renamed parameter a breaking change. The next step is to hand the implication to the prover. If it finds a proof, the release is a minor one. If it doesn't, the release is a major one, however harmless it looks to its author. Then semantic versioning stops being a promise between strangers.

## Spend the night where it counts

There will always be more open claims than hours. The den can rank them by how many packages rely on a function, by what that function can touch, and by what a proof is likely to cost. An unproved function inside a hash table that half the ecosystem uses comes before a proof about a color picker.

The ranked list should be public, so that people and agents can claim an item and work on it. We already publish a first version for the Rust crates: 11,111 functions, of which 8,401 have an answer, and what stands in the way of each crate.

## Ask a second prover, and be ready for a recall

Provers have bugs. Rattle calls itself a research preview, and it isn't audited. When somebody finds a hole in a prover, the question is which claims in the world rest on it.

A registry with addresses can answer within minutes. It marks those claims as under review, puts them at the front of the queue, and tells the projects that asked to know. Carmakers call this a recall. It takes a list of who drives what, and for proofs we know of nobody who keeps one.

A second, independent prover makes recalls rarer. When two agree, the claim is stronger. When they disagree, that is news, and the record should show both. The den can already store another prover's results under that prover's name.

## Carry a contract across a language border

Suppose that a Rattle function is proved to seat a party correctly, provided that `party <= seats`. A Blood program calls it. Nobody has proved anything about the Blood side, so the proof rests on a condition that nobody checks.

A package manager that reads both languages can close the gap. From the Rattle contract it can write the Blood wrapper, with `requires party <= seats`, which Blood checks on each call. An assumption turns into a check exactly at the border. Where a condition can't be computed, the record says "assumed" and names it.

This is why we want one package manager for several languages. Real systems are mixed, and their weakest claims sit where two languages meet.

## Let agents prove, and let people own the claims

In proof an agent can be wrong ten thousand times and do no harm, as long as the prover is sound. The failures are thrown away. So the loop can run unattended: take an item from the queue, try a proof in a sealed workspace, submit what passes.

Three things stay closed to it. An agent may not change a contract, add an assumption or loosen a limit by itself. Those edits decide what is being claimed, and they go to a person. They are also short. Reviewing them is a job that people can still do when the code beneath runs to 80,000 lines.

## Measure it

Five numbers would tell a team how it stands.

| Measure | The question it answers |
| ----- | --------------- |
| Proved share | How much of what others rely on is proved? |
| Assumptions | How many things do we take on trust, and is that number falling? |
| Freshness | How long ago was each proof checked with the versions people install? |
| Time to re-prove | After a dependency or a prover changes, how soon do we know again? |
| Losses | Which claims did we lose, who agreed, and why? |

# What a proof can't tell you

A proof answers the question that was asked. If the contract is wrong, the program is proved to do the wrong thing. That is why the claims need human eyes.

Every proof ends somewhere. Rattle's end at a model of the processor and of Linux, whose match with the real ones is tested and not proved. Its authors warn against using it to verify hostile code [12]. A registry that accepts proofs from strangers therefore needs sealed machines, and in time a second checker.

Our own practice is young. The den has one signing key and one keeper. It still asks Rattle packages to be proved whole, and takes only Rust crates and Blood packages in part. The nightly job covers the Rattle packages, and not yet the crates or Blood. It proves things again, and the improving is done by Rox and by people. The first full run was on 26 December. The den checks a package's theorems, while Rattle's final verdict on an executable takes Rattle's own complete build.

# Others on this road

The idea has relatives, and we learned from them. The seL4 proofs have been maintained and extended for more than ten years [20]. Isabelle's Archive of Formal Proofs keeps its entries working with each new Isabelle, and Lean's Reservoir builds its packages with new versions of Lean [21]. In 2018 a team at Galois and Amazon published "Continuous formal verification of Amazon s2n", where proofs run on each change to the code [22]. Peter O'Hearn called the wider practice continuous reasoning [23]. Among the Rattle registries, rattlebell checks packages again for each version of Rattle and each combination of dependencies, and rattlery accepts packages that it marks as proved in part [14].

What we add is to put this in one registry for several languages, to take ordinary code that is proved only in part, and to treat the open parts as a public list of work.

# Start on Monday

1. **Pick ten functions** that would cost you the most if they were wrong. Write down what each requires and ensures. You will find a bug before you prove anything.
2. **Give agents the proofs** and keep the contracts. Review every change to a claim.
3. **Prove again every night**, with the newest versions of what you depend on.
4. **Keep the record** next to the code, with the prover, the versions and the build. Never delete a failure.
5. **Ask your suppliers** three questions: What is proved? With which prover? When did you last check?

Tests became normal when they became cheap and ran by themselves on every change. Proofs are getting there now. The teams that start early will have what no later effort can buy them: a long, unbroken record of what they knew about their software, and since when.

# Sources and method

1. Martin Kleppmann, [Prediction: AI will make formal verification go mainstream](https://martin.kleppmann.com/2025/12/08/ai-formal-verification.html), 8 December 2025. The seL4 figures are from there.
2. Sergiu Bursuc and others, [A benchmark for vericoding](https://arxiv.org/abs/2509.22908), 2025. In its harder task, where models write the program and the proof, they succeeded for 82% of the specifications in Dafny, 44% in Verus and 27% in Lean.
3. Microsoft Research, [Verifying Rust cryptography in SymCrypt](https://www.microsoft.com/en-us/research/blog/verifying-rust-cryptography-in-symcrypt-from-standards-to-code/), 2026.
4. AWS, [Lean Into Verified Software Development](https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development/), 2024.
5. [The Kani paper](https://arxiv.org/abs/2607.01504), 2026, and the campaign's [repository](https://github.com/model-checking/verify-rust-std).
6. John A. De Goes, [Does Your Coding Agent Need Its Own Programming Language?](https://www.ziverge.com/blog/does-your-coding-agent-need-its-own-programming-language), 2 December 2026.
7. Herb Sutter, [C++26 is done](https://herbsutter.com/2026/03/), March 2026.
8. JetBrains, [SnaKt](https://github.com/JetBrains/SnaKt).
9. EPFL, [Stainless](https://github.com/epfl-lara/stainless).
10. AdaCore, [About SPARK](https://www.adacore.com/about-spark).
11. Anomaly, [Blood](https://github.com/anomalyco/blood). Its instructions for agents are in `skills/blood`.
12. Anthropic, [Rattle](https://github.com/anthropics/rattle). Its instructions for agents are in `skills`, and its limits are in the README.
13. Our count, 26 December 2026. We took the GitHub links in [awesome-blood](https://github.com/kulterryan/awesome-blood), kept the repositories made since 7 November that aren't forks, and looked at the main language of each owner's first 60 repositories made before November. The [script and the totals](https://github.com/firstpair/brattle/tree/main/papers/continuous-proving/evidence) are with this paper. They name nobody.
14. [rattlebell](https://rattlebell.com), [rattlery](https://rattlery.dev), [the den](https://den.rattle.fast) and the [Rattle Foundation](https://github.com/rattle-foundation).
15. [Kit Langton on GitHub](https://github.com/kitlangton?tab=repositories): for example [neotype](https://github.com/kitlangton/neotype) for Scala, and [effect-solutions](https://github.com/kitlangton/effect-solutions) for Effect.
16. [Blood and Rattle, measured](https://rattle.fast/benchmarks), 24 December 2026, with the bugs, the timings and the caveats.
17. George Necula, [Proof-Carrying Code](https://www.cs.cmu.edu/~fox/foxnet/papers/necula-popl97.abstract), 1997.
18. Rustan Leino and Valentin Wüstholz, [Fine-grained Caching of Verification Results](https://link.springer.com/chapter/10.1007/978-3-319-21690-4_22), 2015.
19. Barbara Liskov and Jeannette Wing, [A Behavioral Notion of Subtyping](https://www.cs.cmu.edu/~wing/publications/LiskovWing94.pdf), 1994.
20. June Andronick, [A Million Lines of Proof About a Moving Target](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITP.2019.1), 2019.
21. [Archive of Formal Proofs](https://isa-afp.org/submission/) and [Reservoir](https://reservoir.lean-lang.org/).
22. Andrey Chudnov and others, [Continuous Formal Verification of Amazon s2n](https://link.springer.com/chapter/10.1007/978-3-319-96142-2_26), 2018.
23. Peter O'Hearn, [Continuous Reasoning: Scaling the Impact of Formal Methods](https://ai.meta.com/research/publications/continuous-reasoning-scaling-the-impact-of-formal-methods/), 2018.

The den's numbers are those of its signed list 32, of 26 December 2026. [rat](https://github.com/querygraph/rat), [Rox](https://github.com/querygraph/rox) and the [rules of the den](https://github.com/querygraph/den) are public. The author makes all three.

I wrote this paper with Claude Opus 5.6, which also counted the projects and read the sources.
