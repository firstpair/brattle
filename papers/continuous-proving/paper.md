# Preface: PLpocalypse

> | Programming languages as we know them are gone.
> | Software engineering will never be the same.
> | Long live the AI-native languages!
> | The new AI-first programming languages will take it from here.

I started programming around 1986. The first programming language book I read was about Pascal. I remember going to Math School number 57 by subway, hanging on the rail in winter clothing, and trying to make sense out of it. Then something snapped, and I could code in FORTRAN and MSX BASIC.

When I was in high school there (it was one of the best math schools of the former USSR), following in the footsteps of my older brother, I found a stack of his line printer outputs. It was from a FORTRAN program called REARRA. It counted how many rivers could run through N bridges on a road. That was a problem by the famous Soviet mathematician V.I. Arnold. No closed-form solution is known to this day. I wanted to figure out a way to compute various metrics around it: what kinds of rivers are there, and with what kinds of meanders.

My mom was one of the first Soviet programmers at the Kurchatov Institute for Atomic Energy, computing the thermodynamics of the water-water nuclear reactors, VVRs. (They had a hard shell as opposed to the air-water Chornobyl one.) Mom used BESM-6, the first Soviet supercomputer, for her calculations. In the morning, she'd write the FORTRAN GDR (DDR, Leipzig friends) code on *blanks*, with a 6-character left field for GOTO labels, and then receive punchcards in the afternoon. She took them home, proofread them, and numbered those OK in pencil. If there was a typo, she had to wait. Finally she'd assemble the job and bring it to the BESM-6 intake, where the pile was accepted and at some point in the day, loaded into the chute. BESM-6 could multitask! It had a magnetic drum for HDD! Finally, the program ran, and a 128-character-wide line printer emitted a stack of perforated broadsheets, printed one whole line at a time, with the characters slightly out of alignment, up or down.

![The BESM-6 at the Science Museum in London. Photo © The Board of Trustees of the Science Museum, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), cropped.](art/besm-6.jpg){width=82% alt="Four tall grey cabinets of a BESM-6 stand in a curve, full of circuit boards, with desks of buttons and switches in front."}

I decided to add multiple metrics and SUBROUTINEs. I worked on one at a time, using the meander-river generator and producing statistics. I added one after the other for a week, following my mom's routine, giving her blanks in the morning and collecting the punch cards in the afternoons. Eventually, I had about ten subroutines. The pile now amounted to about 1,000 punch cards. On the day X, I gave a half each to both parents (dad was a professor who also worked at the Kurchatov Institute, first with Kurchatov and then with Sakharov), so they wouldn't bulge too much.

The rejoined pile fit and ran at the first try, producing dozens of pages of beautiful ASCII rivers and statistics. The whole pile is still in my childhood apartment in Moscow.

::: {.beside}
![*Ada as a Second Language* by Norman H. Cohen, McGraw-Hill, 1986.](art/ada-as-a-second-language.jpg){width=100% alt="The book's cover: the word Ada in letters built from wood, metal and stone."}

I got deeply into programming languages, and their hurdles and obstacles resonated with me, so when a book about Ada was translated next, I fell for it. The USSR and Mir published all the pivotal books. But now I wanted more. A store in Moscow sold the original English books, and they had *Ada as a Second Language* published by McGraw-Hill. I got it for 22 rubles, 1:1 with its list price in dollars. I learned both Ada and English at once, over 800 pages, and went to Dartmouth for graduate school.
:::

My PhD thesis, *Mind Economy*, was the first Twitter graph analysis built with their streaming API in Haskell, OCaml, Scala and Clojure. OCaml was my language of choice as it serialized and deserialized the graph quickly, where the JVM struggled, and Haskell's lazy Map was the way to go. I also found out that Haskell had never been tried on such a "big data" set—100M edges caused its garbage collector to overflow! To debug it, Simon Marlow, the GHC lead at Microsoft Research in Cambridge, needed a shared way to reproduce it. My advisor Prof. George Cybenko got me a SPARC station with 64GB RAM, which in 2010 was a lot of RAM and cost a lot of money. Microsoft Research did not have a single matching box, so Simon had to rent one on the pubescent AWS, where the biggest one was a weird 68GB. I think Simon paid out of pocket as he wanted to save $5 by shutting it down when going home in England, and I had to move quickly in the New Hampshire morning to upload my code to the AWS instance. Simon uploaded GHC, reproduced the bug, and fixed it.

But no amount of strictification could put Haskell on a par with OCaml in terms of clarity, ergonomics, and speed. I went down the Scala path for the next 10 years or so, growing the biggest Scala meetup in the world and spinning the very first Spark one from it. But OCaml held a special place in my heart with its native compilation and C interop. So when the AI revolution started, and native execution won, with Python becoming an API over C, C++, and Rust, I dusted off OCaml and vibecoded in it alongside Rust. Miraculously, after decades of waiting, OCaml 5 added parallel domains, and Jane Street enhanced it as OxCaml. Now we have a beautiful ML family language with efficient parallelism! My [Arnold Meanders](https://firstpair.org/books/arnold-meanders/) solver was built in both Rust and OxCaml and saturated 18-core Xeons to the hilt, with comparable results on both.

Enter Lean. AI coding has changed the way we write software irrevocably in the last year. We are not looking at code anymore, so we need some way to reassure us that it works and does what we want. The security apocalypse made it urgent. When OpenAI and Anthropic started to devour math in Lean, it coincided with a wave of global security breaches, creating momentum for a Formal Verification wave never seen before.

Formal Methods has been a niche but lively area of research on the border of Computer Science and Mathematical Logic. In my first job, writing a FORTRAN-to-Ada translator at the loudly named Computer Command and Control Company (CCCC) in Philadelphia, I was a cubicle neighbor with my friend Oleg, an authority on formal methods and a Research Professor at Penn. The same DoD folks who wanted Ada for its strong type and range checking wanted other ways to verify critical systems. Those folks went to academic conferences in various cool locations around the world, but their impact on it was minimal. Until now.

In 2014, I attended ReactConf, a conference by the company then named Typesafe, building Akka and Play with Scala. Jonas Bonér, the creator of Akka, was one of the organizers. It was hosted at a comedy venue in San Francisco, with ReactConf on the marquee. The conference managed to assemble an amazing track of distributed systems OGs, and the closing keynote was by Leslie Lamport, whom everybody knows for LaTeX and some for Lamport Clocks. It turned out he created TLA+ too, and the AWS Dynamo team used it to verify their production database and uncover hard-to-find bugs. That was a harbinger of things to come. The effort was possible because a highly resourced, determined team built a critical part of AWS infrastructure, bringing in a lot of money and carrying a lot of SLA guarantees. AI can now help a smaller team do the same.

The Formal Verification avalanche started gradually, then abruptly covered us with the new ways to write provable code. 100 startups emerged with versions of TLA+ or Lean proofs attached to the existing code. Provers like Verus for Rust added a dialect with `ensures` and `requires` clauses, which could be either implanted into a dialect or added as pragmas. A typical FV1 startup has an IDE plugin or a studio attaching a prover like Lean or TLA+ to an existing programming language such as TypeScript. A good thing about it is that you can look at the code again, and you have to, since the connection of the proof to the code is something a human needs to set up and verify.

Then everything changed on December 17, 2026. This date will stand out in the Pantheon of AI next to November 30, 2022, when ChatGPT was unveiled. This December, Anthropic unveiled its new programming language, called [Rattle](https://github.com/anthropics/rattle). Rattle proves programs correct by design. It embeds its new prover, AnTT, in the coding process and uses it to verify Rattle programs. It can also verify a Rust dialect that the Rattle compiler accepts.

On December 22, the world shook again when Kit Langton released [Blood](https://github.com/anomalyco/blood), a new language with refined types, an effect system, and built-in verification. It is blazing fast and produces small binaries. Coming from the functional programming and effect communities, Blood immediately garnered a following that started rewriting everything in Blood with an enthusiasm rarely seen, if ever. People who used Scala for decades just dropped it in the blink of an eye, in a drop of blood.

So now we have at least two widely known AI-first programming languages built for and with AI coding agents. Agents can write fast and correct Blood and Rattle already.

The last project that I built before this PLpocalypse is LeanOx, porting the Lean kernel to OxCaml. I followed an excellent example of [slean](https://github.com/vjeux/slean) by Christopher Chedeau ([\@vjeux](https://x.com/vjeux) on X). He ported the entire Lean implementation to Rust, porting the front end line by line. Without a deep jar of Meta tokens, we decided against that route and ran a native Lean front end on OxCaml, betting on AOT optimization and domain parallelism to catch up on inference. This allows us to upgrade LeanOx to each new Lean release by reusing the native front end. After a week or so of work, it has joined the Lean Kernel arena with a perfect score and in fourth place on Mathlib evaluation, a multicore test I care about.

Comparing Blood and Rattle is exciting. The first benchmark we did was planting a bug and checking how every toolchain responds. That led to the fun 6:0 benchmark, where Rattle found all the bugs we planted while Blood found none. Blood was still faster!

After LeanOx, I built Vox, a Verified Ox (Caml) project. That was my last pre-PLpocalypse project with a VS Code IDE extension, and my first VSIX extension. It uses AnTT, the Rattle prover, to prove OxCaml. It is tremendously gratifying, after a year in CLI, to see lovingly laid out code in an IDE again and click "Verify" on a Vox pragma on top of a function to see the IDE machinery come to life, popups with progress bars chug along, and a green check mark appear, sealing it. We humans do need to see checkmarks.

Rox was an extension of Vox for Rattle. Where Vox is using raw AnTT to verify raw OxCaml, Rox is using Rattle in Rust dialect mode to prove raw Rust. I've abstracted the VSIX architecture as Grotto and made it TypeScript. At some point I found out that Vox had 15,000 lines of Python; when Rox reported something about its Python too, it already had 4,000 lines. I had agents replace all Python in Vox with OCaml and all Python in Rox with Rust, obviously. Answering how it got there, they told me nobody asked them not to do it. Now it's in AGENTS.md. Everything became smaller and faster too—apparently a full Python setup shipped within a VSIX before!

Rattle did not have a package manager when it was released, and I created rat. There was no official registry either, so I built the Den. And then they evolved to multilingual support of continuous proving. The difference with Rattle is that it ties proofs to code. A package, which I named scute, should be proven. A Rust crate can be proven in full or in part. The secret of success is realism. An all-or-nothing demand for proof would leave many, if not most, Rust crates unproven. But we can prove many, if not most, functions they provide. In the same way Vox is a pioneering approach to automatically deriving proofs for an existing, real language, Rox is the same for Rust, trying to prove as much as it can. We keep the reports for the crates we publish in the Den. A roxified crate, one which Rox changed and proved in part or in full, is called a roxie. Similarly, an OPAM module that was proven in part or in full by Vox is a voxie.

Both Rattle and Blood are poised for enormously rapid development of the languages themselves and growth of the ecosystem around them. By the end of the first week of Blood, it's nearing 100M lines of code created with it, by my extrapolation. The cold start problem for a new language is solved. Even as the language evolves, agents can rebuild everything once a new version arrives.

We've built four implementations of Lean's kernel so far, and all four are on the Lean Kernel Arena. After the original LeanOx submission, which earned a respectable top-4 place on Mathlib, I added BLean, the Blood version, and Orleans, the Rattle version, with the multicore metric I care about being wall clock time for a real-world parallel system. Both were the first instances of their programming languages, so I had to upload the language icons! Since Rattle does not have an official logo yet, I sent our little rattlesnake with a scute taken out by a rat.

The fourth is [PluPlu](https://github.com/firstpair/pluplu), our first checker in C++. We went back to the language of Lean's own kernel, with a new compiler called FTLC. On the early December 27 board, PluPlu finished Mathlib first. It took 7.46 seconds to check the whole of Mathlib. AITP, written in Rust, came in second at 8.50. Both used eight threads. Both got all 502 scored tests right. These are [the Arena's measurements](https://arena.lean-lang.org/), one run per checker. The Arena itself ranks by instructions, not by the clock, and there PluPlu was in tenth place on that board. We have no proof of PluPlu's correctness, so keep Lean's own check. [My post](https://chief.sc/pluplu/) tells how it got there.

::: {.beside}
![The Mir edition of *Starting with UNIX* by P. J. Brown.](art/starting-with-unix-mir.jpg){width=100% alt="The Russian edition's orange cover, with rows of red and yellow arrows pointing both ways."}

Some things will never change. One of the translations from the Mir Publishers was *Starting with UNIX* by Peter J. Brown. The original was written in 1984, and I translated it around 1986. It introduced the basics of Unix, like sed, and featured a character named Dudley who was pedantic and asked questions in what is now called bike-shedding. I now have Dudley editions of multiple First Pair guides, adding an FAQ voice to the otherwise often monotonous narrative of a textbook.
:::

Since everything humans have programmed so far is in one or another programming language, and the nature of those languages has just been disrupted, all of software is poised to be dramatically rewritten or augmented in 2027. Agile teams can already replace everything with Rust, or if they are adventurous, startups, or both, in Blood or Rattle. Rattle is gathering a community of volunteers around it, and Blood accepts only issues. A lot will depend on how the OSS community validates these projects. Something like a Linux Foundation seal of approval would be required for enterprise adoption. But once the truth is out there, it's hard to fight it—a 10x smaller binary working 10x faster is in the cards. With RAM and compute prices skyrocketing, it's an offer many CFOs won't be able to refuse, and CIOs will have to adapt.

Check out [rattle.fast](https://rattle.fast) and [blood.fast](https://blood.fast), the resource hubs for Rattle and Blood, for guides and getting started. Read more books at [First Pair](https://firstpair.org). Contribute to [the Den](https://den.rattle.fast) with rat. Try [Rox](https://rattle.fast/rox) in VS Code, and enjoy the satisfaction of deriving a green checkmark.

```{=typst}
#pagebreak(weak: true)
```

# Executive summary

What will programming look like when an agent can rewrite a program in the time it takes me to review a small part of it?

I expect to spend more time with the code than I thought I would. A good deal of that time will go into deciding what I want the program to promise and reading the few lines on which that promise turns. An agent can bring me a first draft of both the program and its promises. Before we go much further I want to see whether we meant the same thing.

And I'd like to take that green check mark home with me. When I install your package on my machine, do I get the proof too?

This Rust function has a proof.

```rust
pub fn get(s: &[u8], i: usize) -> u8 {
    if i + 1 > s.len() { return 0; }
    unsafe { *s.get_unchecked(i) }
}
```

Rattle, Anthropic's verified language, reads Rust too, and it proves that `get` never reads outside its slice. The proof is right. The build Rattle checked stops when an addition overflows. In our `cargo build --release` experiment, we called `get` with the largest `usize`. The sum `i + 1` wrapped around to zero and the program reached `get_unchecked` with an invalid index. That is undefined behavior. Our run printed 77, the byte just before the slice.

Until 23 December 2026 our own registry would have marked such a crate "proved" and said no more. Now the Den marks each crate that has unsafe code, and rat says which build the proof is about.

That correction is the subject of this first paper. Continuous Proving starts while we are designing the program and lasts as long as anyone depends on it. A proof establishes a particular claim for exact code, exact dependencies, an exact prover and an exact build. All four keep moving after the release, so somebody has to keep proving.

The argument has five steps.

1. **Software engineering has turned toward formal verification, and it won't turn back.** AI writes more code than people can read, and the same models have made proofs affordable. Established languages will grow a way to prove programs, or they will fade.
2. **New languages can now arrive whole.** Rattle and Blood were usable by coding agents on the day they appeared, and people came within weeks.
3. **Rust will be carried over.** Rattle has a mode for Rust, and we built Rox to bring existing crates across.
4. **CI/CD gets a third stage.** Continuous Proving accepts packages that are proved in part, says exactly which parts, and keeps improving them.
5. **The registry has to remember.** We built a package manager, rat, and a registry, the Den, to track what is proved, by which prover, against which versions, and since when.

In [Part II](https://firstpair.org/books/continuous-proving-ii/) we put the people, the agents and four checkers to work on the same mistake. We finish both papers at the keyboard. Here I describe what I want Rox to do for us. There we try what we have built.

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

A successful proof of a complete Rattle build can take its contracts down to the bytes of the program. Blood has contracts too, written `requires` and `ensures`, but it checks them while the program runs. Its compiler proves some overflow and bounds checks in advance, and its test library can check a small model completely.

We planted six small bugs in the same functions in both languages [16]. Rattle's prover refused all six, and Blood built all six. Blood was also faster in every speed test. We chose the contest, and proof is Rattle's home ground, so take it as an illustration.

Both are harbingers. Rattle demonstrates that verification can be built in. Blood demonstrates how fast people move when a language feels good and agents do the learning. I expect the next languages to do both, and Blood to grow proofs, since the place to write them is already in its syntax.

# Rust gets carried over

Nobody will rewrite every Rust crate by hand, and nobody has to. Rattle has a mode for Rust. For the Rust it accepts, Rattle can prove memory safety without a handwritten contract. Overflow and bad indices stop the program. What this proves is that the code has no undefined behavior. It doesn't prove that the answer is right.

Real crates resist. They use procedural macros, unions, and generic code that Rattle can't read yet. So we built Rox. It takes a crate function by function and says which are safe, which can't panic, and which it couldn't settle. Where something small stands in the way, it makes a changed copy, which we call a *roxie*. The copy's page lists each change with its reason.

On 26 December 2026 the Den held 290 Rust crates. Rattle had proved 192 of them to be free of undefined behavior, in the build it was proved for. Of the others, 95 are on our public list of open work. In 82 of those, at least half of the functions have an answer, as the figures for the 26th show.

| Crate | When it came in | 26 December |
| --- | ---: | ---: |
| percent-encoding | 24 of 26 | all safe in the changed copy |
| hashbrown | 107 of 691 | 615 of 698 |
| libm | 50 of 270 | 269 of 277 |
| bytes | 53 of 457 | 273 of 457 |

The numbers count functions with an answer about safety. Some answers depend on the parts Rox set aside. A function in the first row can be safe and still have an open question about panic. That is no proof of the whole crate, and the Den says so. Look at hashbrown, the hash table used in Rust's own standard library. We went from knowing something about 107 functions to knowing something about 615. I want to know which of those 615 my program calls and which assumptions I have just inherited.

The last row needs a story of its own. On 23 December we withdrew 34 reports after finding a fault in Rox. For `bytes` we replaced a report on the original crate and then checked a changed copy. [Part II follows all three reports](https://firstpair.org/books/continuous-proving-ii/). Installing the original gives you no right to claim the 273.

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

CI tests it. CD ships it. CP keeps proving it. The work can start on the first edit and follow a release for as long as anybody uses it.

![After the release, the work goes round: the record shows what is open, the most useful part is tried next, and only what the prover accepts gets into the record.](art/loop.svg){width=74%}

## Four ways to earn a yes

I like a race. So I took four implementations of Lean's kernel to the same starting line. All four had to read the same mathematical library and check its proofs. Then I wanted to know how much I could infer from a finish. These four books on First Pair's [Formal Verification shelf](https://firstpair.org/#library-shelf-formal-verification) each have a story about what a successful check can hide.

::: {.casebooks}
[![Cover of The LeanOx Guide](../house/books/leanox.jpg){width=54%}\
**The LeanOx Guide** · OxCaml](https://firstpair.org/books/leanox/)

[![Cover of BLean](../house/books/blean.jpg){width=54%}\
**BLean** · Blood](https://firstpair.org/books/blean/)

[![Cover of Orleans](../house/books/orleans.jpg){width=54%}\
**Orleans** · Rattle](https://firstpair.org/books/orleans/)

[![Cover of PluPlu](../house/books/pluplu.jpg){width=54%}\
**PluPlu** · C++](https://firstpair.org/books/pluplu/)
:::

Start with [the addition in *The LeanOx Guide*](https://firstpair.org/read/leanox/chapters/chapter-006.html#an-addition-that-forgets). Somebody has defined `Nat.add a b` to return `a`. Ask for zero plus one. By the definition you get zero. By a machine shortcut for the name `Nat.add` you get one. Before a checker can take the shortcut it owes us a check on the definition.

Now try [boarding the ferry in *BLean*](https://firstpair.org/read/blean/chapters/chapter-018.html#all-the-cases-of-what). Blood, Rattle and Lean agreed about who boarded and how many seats remained for all 65,536 pairs of bytes. I can say “all” with a straight face. My next word had better be “bytes.” A theorem about natural numbers has a different reach.

A registry ought to make those distinctions as easy to find as the finishing times. Two more surprises from *Orleans* and *PluPlu* tell us what it will have to keep.

# Build tools become proof-aware

Suppose you publish a library on Friday and I install it on Monday. On Sunday one of the packages underneath it has a new release. Both of us type the same command. You get Friday's dependencies. I get Monday's. Who has checked mine?

I can ask rat, our package manager, to prove the combination I have. The Den can try the combinations people are likely to get tomorrow, while there is still time to warn them.

- **Contracts decide version numbers.** `rat publish` compares what a package requires and ensures with its last release. It refuses a number that is too small for the change.
- **Unproved parts need permission.** A package that does input or output, calls foreign code, assumes axioms or skips proofs is refused until your project allows it, however deep in the tree it is.
- **Proofs are checked against your versions.** `rat prove` uses the exact versions in your lock file, even when they differ from the author’s.

# The registry remembers

No build tool can know what happened to a package last night. That is a registry's job, and the Den does it.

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

As far as we know, the Den is the first proving registry for more than one language: packages for Rattle and Blood, and Rust crates. They share one signed list, so a change to any of them has to pass the checks of the whole den. They don't share a vocabulary they haven't earned. A Blood page says how many safety checks were proved in advance, and that the contracts are only checked while the program runs. It doesn't call the package "proved". The [Blood shelf](https://den.blood.fast) opened on 26 December 2026 with one package.

# The design ahead

What follows is where we want to take this. Most of it isn't built. Each part starts from what the Den does now.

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

In [*Orleans* we built the same executable three times](https://firstpair.org/read/orleans/chapters/chapter-013.html#a-job-for-the-build-system). The bytes agreed. What a caller could prove about the arithmetic library changed. A condition that mattered to the proof had no work to do in the executable. I want to be able to find both the program I ran and the promise I relied on.

rat already prints the build settings that a proof needs. With an address, any tool could compare them with yours. The function at the start of this paper would then be flagged in an ordinary Cargo release, and nobody would have to read a footnote.

## Let anyone bring a proof

Taking a stranger's code means trusting the stranger. Taking a stranger's proof doesn't, as long as you read the claim and trust the checker. George Necula built proof-carrying code on this in the 1990s [17]. We know of no package registry that uses it. They tie the proof to the author's release.

We want to separate them. A release stays fixed, byte for byte, while evidence about it keeps arriving. A student, a rival or a swarm of agents could send a proof about a function that was published three years ago. It would come as a layer that may add proofs and may not touch code or contracts. The Den would check it, and record it under the sender's name. Everybody who uses that release would know more about it, without upgrading anything.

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

For the promises we can express in a contract, a new release is compatible if every caller that kept to the old contract is still fine. In logic: the old requirement implies the new one, and the new promise implies the old one. Barbara Liskov and Jeannette Wing described this rule for subtypes in 1994 [19].

rat compares contracts as text today, and calls a renamed parameter a breaking change. The next step is to hand the implication to the prover. A proof would justify keeping the major version for that change. If the prover gives up, the author can supply a proof or take the conservative way out and change the major version.

## Spend the night where it counts

There will always be more open claims than hours. The Den can rank them by how many packages rely on a function, by what that function can touch, and by what a proof is likely to cost. An unproved function inside a hash table that half the ecosystem uses comes before a proof about a color picker.

The ranked list should be public, so that people and agents can claim an item and work on it. We already publish a first version for the Rust crates: 11,111 functions, of which 8,401 have an answer, and what stands in the way of each crate.

## Ask a second prover, and be ready for a recall

Provers have bugs. Rattle calls itself a research preview, and it isn't audited. When somebody finds a hole in a prover, the question is which claims in the world rest on it.

A registry with addresses can answer within minutes. It marks those claims as under review, puts them at the front of the queue, and tells the projects that asked to know. Carmakers call this a recall. It takes a list of who drives what, and for proofs we know of nobody who keeps one.

In [*PluPlu* an unused definition](https://firstpair.org/read/pluplu/chapters/chapter-007.html#a-definition-with-no-customers) made an experimental checker accept a bad proof. Remove the definition and the checker caught the error. A recall that asked for just the offending theorem would have come back clean.

Keep a second checker's answer under its own name. The Den already has room for that. Also keep the input each one saw, in order. Two checkers can inherit the same mistake, especially when their authors read one another's code. [Part II](https://firstpair.org/books/continuous-proving-ii/) follows that unused definition through ten builds.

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

Our own practice is young. The Den has one signing key and one keeper. It still asks Rattle packages to be proved whole, and takes only Rust crates and Blood packages in part. The nightly job covers the Rattle packages, and not yet the crates or Blood. It proves things again, and the improving is done by Rox and by people. Those are the limits of the 26 December run. The Den checks a package's theorems, while Rattle's final verdict on an executable takes Rattle's own complete build.

# Others on this road

The idea has relatives, and we learned from them. The seL4 proofs have been maintained and extended for more than ten years [20]. Isabelle's Archive of Formal Proofs keeps its entries working with each new Isabelle, and Lean's Reservoir builds its packages with new versions of Lean [21]. In 2018 a team at Galois and Amazon published "Continuous formal verification of Amazon s2n", where proofs run on each change to the code [22]. Peter O'Hearn called the wider practice continuous reasoning [23]. Among the Rattle registries, rattlebell checks packages again for each version of Rattle and each combination of dependencies, and rattlery accepts packages that it marks as proved in part [14].

What we add is to put this in one registry for several languages, to take ordinary code that is proved only in part, and to treat the open parts as a public list of work.

# Start on Monday

Take the last bug that cost you a customer or a weekend. Write down the promise you thought the program had made. Ask a colleague who uses the program to read it. It's worth finding out, before either of you starts a prover, whether you had the same promise in mind.

Give the agent the code and the agreed statement. Have it try for a proof. If it comes back with a condition it needs from a library, you have your first question for a supplier. If it comes back with a counterexample, you have tomorrow's work. And if the proof goes through, record the versions, the build and the prover beside the claim.

Tonight, try it with the newest dependencies you allow. Tomorrow morning you'll have two entries. Keep both. Ask your suppliers what they proved, with which prover and when they last checked.

```{=typst}
#pagebreak(weak: true)
```

# What I want Rox to do

Go back to `get`. It is Monday morning. I open the Rust file in VS Code and click the green check mark. I want [Rox](https://firstpair.org/books/rox/) to ask me a rather personal question. *Which program did you ship?*

I want Rox to drive rat, our package manager, and put the Den, our registry, within reach of the line I am reading. Give the agent working overnight the same questions and answers at the command line. I would have Rox keep three things apart on my screen.

**What did I approve?** Show me the promise I accepted and the one in the edit I haven't saved. For `get` I want a byte when the index fits and zero otherwise. If the agent proposes to require a smaller index, show me one caller that loses the right to make its call. Let the agent propose the change. Leave the decision with me.

**What did we prove?** I approved an answer about a byte. The proof at the beginning of this paper covers a read within bounds. A wonderfully fast implementation that always returns zero would pass that test. Put the missing claim next to the proved one. That is a job I can give the agent.

**Does it hold here?** Have rat read my lock file. Ask the Den what it checked at publication and what happened overnight with newer dependencies. Check my build separately. For this very function I want to see the addition that wraps in the release I shipped. If last night's check failed and this morning's timed out, show me both.

Here is the patch I would like back.

```rust
pub fn get(s: &[u8], i: usize) -> u8 {
    if i >= s.len() { return 0; }
    s[i]
}
```

There is no longer an addition to overflow. Try the largest index again. Now try a one-byte slice containing `77` at index zero. That second call catches the implementation that always returns zero.

My mother used to bring home the cards she had to read. I want to come to work and find the two calls, the changed line and the promise waiting for me in Rox. The agent can have the night. Give me that minute in the morning.

```{=typst}
#pagebreak(weak: true)
```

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
14. [rattlebell](https://rattlebell.com), [rattlery](https://rattlery.dev), [the Den](https://den.rattle.fast) and the [Rattle Foundation](https://github.com/rattle-foundation).
15. [Kit Langton on GitHub](https://github.com/kitlangton?tab=repositories): for example [neotype](https://github.com/kitlangton/neotype) for Scala, and [effect-solutions](https://github.com/kitlangton/effect-solutions) for Effect.
16. [Blood and Rattle, measured](https://rattle.fast/benchmarks), 24 December 2026, with the bugs, the timings and the caveats.
17. George Necula, [Proof-Carrying Code](https://www.cs.cmu.edu/~fox/foxnet/papers/necula-popl97.abstract), 1997.
18. Rustan Leino and Valentin Wüstholz, [Fine-grained Caching of Verification Results](https://link.springer.com/chapter/10.1007/978-3-319-21690-4_22), 2015.
19. Barbara Liskov and Jeannette Wing, [A Behavioral Notion of Subtyping](https://www.cs.cmu.edu/~wing/publications/LiskovWing94.pdf), 1994.
20. June Andronick, [A Million Lines of Proof About a Moving Target](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITP.2019.1), 2019.
21. [Archive of Formal Proofs](https://isa-afp.org/submission/) and [Reservoir](https://reservoir.lean-lang.org/).
22. Andrey Chudnov and others, [Continuous Formal Verification of Amazon s2n](https://link.springer.com/chapter/10.1007/978-3-319-96142-2_26), 2018.
23. Peter O'Hearn, [Continuous Reasoning: Scaling the Impact of Formal Methods](https://ai.meta.com/research/publications/continuous-reasoning-scaling-the-impact-of-formal-methods/), 2018.

The [withdrawals](https://github.com/querygraph/rat/blob/348167cdf7302783169dddb4696ce5cccf2baab7/guide/6-rust-crates.md#what-the-counts-of-rox-mean) are documented in the rat guide. The Den's package counts come from its signed list 32, of 26 December 2026. [rat](https://github.com/querygraph/rat), [Rox](https://github.com/querygraph/rox) and the [rules of the Den](https://github.com/querygraph/den) are public. The author makes all three.

The four checker covers and their linked chapters are from First Pair Press. The two book covers in the preface belong to their publishers, and the photograph of the BESM-6 is from the [Science Museum Group Collection](https://collection.sciencemuseumgroup.org.uk/objects/co8357980/besm-6-supercomputer-1968-1987), under the license in its caption. The story of the meanders first appeared in [How many ways can a river cross a road?](https://chief.sc/arnold-meanders/)

I wrote the preface and worked with Claude Opus 5.6 on the paper, including the count of projects and the reading of sources. Codex helped edit the sections after the preface. Astra revised the two papers together.
