# Executive summary

We gave a Lean proof checker a file with a mistake in its last definition. It refused the file. We put a perfectly good definition earlier in the file and tried again. The checker accepted it.

The last definition didn't refer to the new one.

We had been making the checker faster. It remembered the answers to questions it had already settled. Somewhere along the way we had taught it to forget the difference between two questions.

In [*Continuous Proving*, Part I](https://firstpair.org/books/continuous-proving/) we argued that somebody has to keep proving a package after it ships. Its dependencies change, so do its compiler and prover, and yesterday's proof may say little about the program you install today [1]. We had a suggestion for the division of labor. Let agents write proofs. Let people decide what the proofs should say.

We put that division of labor to the test with Fable, Opus and Astra. We built four implementations of Lean's kernel, LeanOx in OxCaml, BLean in Blood, Orleans in Rattle and PluPlu in C++. We were changing the very machinery we had proposed to trust. In one experimental build of PluPlu, a faster way to apply a function let 40 of 45 ill-typed terms through. Opus caught its own mistake by reading the code [2, 3].

One of the unexpected pleasures of programming with AI is that I can ask for the same program four times and mean it. When the cost of a rewrite falls far enough, one of the most valuable things a programmer can leave behind is a precise account of what must remain true in every version.

What should we keep from that afternoon?

> Whenever a change makes two things count as the same, ask for two pairs of examples. On one pair the distinction should disappear. On the other it must survive. Run both pairs against the next checker.

An agent can rewrite an evaluator in an afternoon. The examples that tell us which differences matter can outlive the evaluator, the agent and the language. I would put those examples under the same care as our public interfaces. At the end of this paper you can try the idea in [Rox](https://firstpair.org/books/rox/). A single keystroke changes what a caller may count on. The prover says yes twice.

# The definition that changed the answer

Here is the first case, in ordinary mathematical notation. The actual files are Lean exports, so we can put an error in one that a source editor would never let us write [2, 3].

Take two distinct types, `A` and `B`. Let `a` and `a2` have type `A`, and `b` have type `B`. A function takes an argument of type `A` and always returns `a`. Try it twice.

| Expression | What evaluation leaves | Does the argument fit? |
| --- | --- | --- |
| `(fun x : A => a) a2` | `a` | Yes |
| `(fun x : A => a) b` | `a` | No |

The second expression can be reduced mechanically. That doesn't make it well typed. In the test, each expression in turn is the argument of another function, `p`. The earlier definition, called `warm1`, gives a name to `p a`. It checks.

The fast evaluator in our C++ checker, PluPlu, had started applying functions as soon as it saw their arguments. By the time it asked whether it had checked this value before, the offending `b` was gone. With `warm1` behind it, the checker could recognize the value and skip the question about the argument.

## Take the file apart

Opus wrote a test that makes 45 such pairs. Some discard a field of a structure, others the value of a local definition or part of a type. Five good definitions come before the test in each file. For this paper we removed just those five declaration records. We kept even the unused names and expression rows, so the numbers by which one expression refers to another stayed put. We ran each file in a fresh process with one worker [3].

| PluPlu revision | Invalid files accepted out of 45, with the five | Without them |
| --- | ---: | ---: |
| Before the change, `f3b352e` | 0 | 0 |
| Apply arguments early, `300d6f8` | 40 | 4 |
| Repair, `fd9ab82` | 0 | 0 |
| Separate Arena submission, `5f089bb` | 0 | 0 |
| On the Arena's board by morning, `e61f5d0` | 0 | 0 |

All five builds accepted all the good files in both runs. On the first pair we also put back each definition by itself. Only `warm1` turned the bad answer into a yes. [*PluPlu* follows that one definition](https://firstpair.org/read/pluplu/chapters/chapter-007.html#a-definition-with-no-customers) through the cache. The four errors that persisted without the setup all concerned the type of a function's argument. Emptying a cache between declarations would have hidden most of the problem and left that part intact.

![Each column follows one bad file through the experimental PluPlu build. Gold marks a false acceptance. The bottom row keeps the very same error and removes five earlier definitions.](art/replay.png){width=100% alt="PluPlu build 300d6f8 accepted 40 of 45 invalid files with the five earlier definitions and four without them."}

That made 190 files in all. We ran them through stock Lean, LeanOx, BLean and Orleans. All four agreed with the intended answers. We checked the diagnostics on the opening example as well. Each rejected the application for a type mismatch. The bad PluPlu revision was on a development branch. The first two revisions submitted in Arena pull request 612 didn't contain it. The one that was merged contains both the shortcut and its repair, which is why we ran all 190 files again on that one [2, 3, 5].

The repair lets evaluation throw away the argument, but records that it did so. The checker can still reuse the result of the calculation. To reuse a type check, it must also establish that evaluation left nothing out.

![To reproduce the mistake we had to keep an earlier card.](art/deck.png){width=88% alt="A mouse examines a punched card beside a reader and a deck marked in red."}

I thought of my mother bringing her punch cards home from work and numbering the good ones in pencil, as I described in Part I. If I had handed her just the last card, both the faulty program and the repaired one would have found the mistake. We needed the deck.

# Four implementations of what?

A mathematician writes a theorem and may spend pages telling Lean how to find a proof. The elaborator turns that work into a term. The kernel checks that the term has the stated type. An export gives us the declarations, including those terms, with the search already done. That is where our four implementations meet [4].

Accepting Mathlib, Lean's large library of mathematics, is a feat of reading and checking. It says nothing about whether the same program could have understood the mathematicians' source, run their tactics or built the library. LeanOx goes furthest into those other jobs. BLean has a source language fragment of its own. The Orleans and PluPlu entries start at the export.

The four books are together on First Pair's [Formal Verification shelf](https://firstpair.org/#library-shelf-formal-verification). Open any one beside the next example and follow a function call from the file to the worker that checks it.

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

## Follow one application

A call such as `f x y` arrives in pieces. One row applies `f` to `x`. Another applies that result to `y`. A million later expressions can point at either row. Expanding them all into separate trees would make the checker spend its day copying.

In all four programs the reader gives terms small addresses. Workers share the finished graph. A worker can keep the results of its own calculations close at hand. It has to know which declarations are in scope even if another worker has already finished a later theorem. It will often need to decide whether two very different expressions compute to the same thing. All four keep both a way to compute with values and a way to work with the terms as written [6, 7, 8, 9].

Follow that call a little further and the programs part company.

**LeanOx, in OxCaml.** An ordinary theorem goes to the evaluator. For an inductive type such as a list, Lean generates rules for defining functions over its constructors. LeanOx can go back to the syntax to reconstruct and compare those rules. Two pieces of code that compute alike can still differ in what the file was entitled to declare. The converse is just as dangerous. In [“When 0 is 1”](https://firstpair.org/read/leanox/chapters/chapter-006.html#an-addition-that-forgets) two definitions with the same name compute different sums. LeanOx also reads compiled Lean modules. A separate Lean proof shows how its scheduler's ranges cover the work without overlap, assuming distinct claims on chunks and workers that finish [6].

**BLean, in Blood.** The reader expects the next row number. On a common form of application it compares the incoming digits with the number it expects, already written out. Unusual layouts go back to a general reader. A fast first pass evaluates declarations. A second pass can read the file again, compare the graphs and use a checker that substitutes expressions for variables. If the graphs differ it has to check everything again [7].

**Orleans, in Rattle.** A spare word in an application holds the address of `f` and the argument count. If the address needs more than 27 bits or the count exceeds 31, the worker follows the links the old way. In the Lean 4.38 path the evaluator, K2, can accept a theorem or hand it back. K0, which follows Lean's C++ rules closely, starts afresh on each declaration it gets. The older export format goes straight to K0 [8].

**PluPlu, in C++23.** An argument can be checked without constructing its value. If the type of the next argument depends on it, the value becomes worth making. A separate evaluator for Boolean calculations with no free variables can reclaim intermediate results while a single long proof is still running. It can answer a comparison. It has no authority to mark the term well typed [9].

One important difference cuts across languages. LeanOx divides much of the work by the kind of declaration. BLean, Orleans and PluPlu also give a fast path the right to say yes and a reference path the last word on a no. The payoff depends on how much work the fast path does before handing a case back. It offers no protection against a mistaken yes. The reference checker never gets the question.

We read one another's code, Lean's own kernel and the Rust checkers slean and Gruszka. Orleans even keeps a table of which files it follows [8]. Four languages bought us four ways to make a mistake in storing a term. They bought us much less independence in deciding what the term means. For that we need somebody willing to question a rule all four took from the same place.

# What the Arena measured

Early on December 27 in California, all four entries were on the board. Of 514 files, 12 allowed either verdict. Here are the other 502. The last two columns cover the 6.74 GB Mathlib export alone, with eight workers [3, 4].

| Entry | Right | Declined | Seconds | Billion instructions |
| --- | ---: | ---: | ---: | ---: |
| LeanOx | 502 | 0 | 21.63 | 1,051 |
| BLean | 502 | 0 | 11.06 | 468 |
| Orleans | 500 | 2 | 11.42 | 234 |
| PluPlu | 502 | 0 | 7.46 | 272 |

None gave a wrong verdict on those files. PluPlu finished Mathlib before every other checker on the board. Orleans spent half the instructions BLean did, finished a third of a second later and declined two questions BLean answered. The Arena rewards correctness and economy of instructions. A person waiting at a terminal feels elapsed time. A person whose proof was declined is still waiting.

## The cost of saying no

The evening before, PluPlu was still in review, and its pull request ran a smaller suite. We matched the 505 files by name and test hash against that evening's board. Of the 493 with a required answer, LeanOx, BLean and PluPlu got 493 right and Orleans got 491 right with two declines. For a time comparison we took just the performance cases all four decided correctly. That leaves 44 good files and eight bad ones [3, 5].

| December 26, eight workers | Accept 44, seconds | Reject 8, seconds |
| --- | ---: | ---: |
| LeanOx | 15.21 | 8.02 |
| BLean | 5.92 | 15.26 |
| Orleans | 15.93 | 5.92 |
| PluPlu | 2.76 | 19.38 |

Those are sums of elapsed times from separate jobs, one observation per file. The machines and dates can differ. The striking result is that the order of the four checkers reversed between columns.

Put back the one good performance file Orleans declined. On all 53, BLean took 22.15 seconds and PluPlu 22.17. On the 45 good files alone they took 6.89 and 2.79. Nearly the entire advantage PluPlu had on good files went away on eight bad ones.

PluPlu's own history makes the point more sharply. Between the two submissions its time on those good files fell from 85.81 seconds to 2.79. Its time on the bad ones fell from 23.37 to 19.38. The two slowest list calculations in the earlier run alone took over a minute. The later run dispatched both in under a second. Several changes went in together [5, 9].

By morning the board had newer revisions of two of them. The files were the same 52. LeanOx and BLean hadn't changed, and the board kept their runs [3, 4].

| December 27, eight workers | Accept 44, seconds | Reject 8, seconds |
| --- | ---: | ---: |
| LeanOx | 15.21 | 8.02 |
| BLean | 5.92 | 15.26 |
| Orleans | 23.86 | 16.29 |
| PluPlu | 1.18 | 0.49 |

PluPlu now led both columns. Its reference checker had begun to remember comparisons that failed, among other changes, and the instructions it spent on the eight bad files fell from 126 billion to under three [9]. Orleans went the other way. Its new revision cut the instructions on Mathlib from 568 billion to 234. On the eight bad files they went from 106 billion to 202, so the machine isn't to blame for the slower column. The cause has since been measured. Where a small file's own order can be used, the new revision first checks it in that order, and checks anything that isn't accepted there once more in Lean's order, which gives the verdict. Three of the eight bad files were worked through twice that way. A development revision that ends the first pass as soon as a declaration takes long brings the eight files back to 110 billion, by Orleans's own counter, with all eight still rejected. It isn't in the Arena yet.

A team that watched only Mathlib would have celebrated both revisions and missed the extra work on bad files.

By half past eight the same morning the board had moved again. PluPlu's next revision checked Mathlib with 197 billion instructions instead of 272, and the clock went up, from 7.46 seconds to 8.30. Orleans came down to 8.35 seconds and 165 billion, and still spent 190 billion on the eight bad files. In both runs the eight workers stood idle for about a third of the time, probably waiting for the file. Each number is one run on a machine of its own [3, 4]. Less work isn't always less time, even for the same program and the same file.

[The opening race in *Orleans*](https://firstpair.org/read/orleans/chapters/chapter-001.html) freezes that order. PluPlu finished first, Orleans second and the Rust entry AITP third at 8.50 seconds. That was the column I cared most about. A twentieth of a second between our own entries is a poor reason to choose which checker to trust.

Which column will pay for a team of agents? For a nightly replay of published work I would start with the first. For a search that sends the kernel a stream of plausible mistakes, I would start by counting what gets through the elaborator and how long the failed attempts take. Eight deliberately difficult files tell us where to look. They cannot tell us the mixture our agents will send.

The measure I want from a proving service is the time and cost from asking a question to getting the first checked answer, **including the cost of every abandoned attempt**. A faster way to say no may buy more mathematics per day than a faster replay of Mathlib.

# How Fable, Opus and Astra worked

On the Mac we kept BLean and Blastra side by side, and PluPlu and Pluca. On Morrobay the two Rattle trees were Orleans and Ordeal. The second name in each pair gave Astra room to change the same code that Opus was changing. Fable also worked on LeanOx and took a turn at BLean's evaluator and reader. The branches crossed. To see who did what, you need the reviews and the commits, including the experiments that lost [10, 11, 12, 13].

The clearest comparison came when all three were trying to lower the cost of applying a function. Here are their three accounts, reconstructed in the first person from the work logs, reviews and code [10, 11, 12, 13].

## Fable counted the work inside a step

I instrumented the Blood kernel and profiled one worker on Lean's `Init` library. Building values took 53% of the instructions in the profile. A striking expense was the work around an argument before anybody looked at its value.

I put arguments on the stack as they became available, saving a pass that filled the space with zeros. I kept information about variables in the frame that was going to need it. On a separate Apple silicon run the count fell from 27.80 to 26.94 billion instructions on `Init`. More interesting was the list of things that stayed exactly the same, down to the counts of values, environments, cells, steps and fuel [11]. That is a powerful way to argue that the new code does the old job more cheaply.

In LeanOx the profile took me outside the kernel. Workers were returning memory to the operating system while their neighbors were still touching nearby pages. Give each worker a contiguous run of modules and release the buffers afterwards. At 24 workers that stage of assembling compiled Mathlib went from 1.49 seconds to 0.32 [11].

## Opus changed what a step was

Why should I have to make a value for every term I check? I rewrote the evaluator to check rows where they stood. The arguments of a call could serve directly as the environment of the function body. Values mentioning a local variable went into a store that could be cleared sooner. Across eight files the change added 1,720 lines and removed 860 [10].

Fable's test of unchanged work counts would have ruled out the very gain Opus wanted. Here we had to compare answers at the far end. And we had to ask what the new representation could no longer tell us.

A later change on that branch brought us the opening example. The work log records that the 498 local cases passed. So did a comparison of both kernels on `Init`. Three minutes after reporting the results, I withdrew the revision. I had reread the shortcut. The correction came with the 45 pairs. The enduring contribution of that afternoon may be the test generator [2, 3].

## Astra changed the experiment

In Blood, I put two expensive comparisons in one theorem. The first did poorly with a shortcut for matching expressions. The second badly needed it. A proposed limit let the first comparison delay another attempt even after it had returned. The second paid for the first. Put the two in separate theorems and the effect disappears.

On that mixed input the original program took 416.5 million instructions. The proposed limit took 1,809 million. A revised policy that restored the allowance on return from each comparison took 374.3 million. These were medians of three runs with one worker. The revised limit stayed experimental [12]. A timing on each half in isolation would have given us no reason to change the lifetime of the allowance.

In Pluca, I built the separate evaluator for closed decisions. On Morrobay, I fit the head and length of a call into the spare word and tested the point at which each field stopped fitting. These changes went into the submissions. The distinction mattered in both. When the compact calculation runs out of room it has to know how to give the work back [9, 13].

## Where the approaches met

On Orleans, Astra noticed that a 32-bit counter identified the frame in which a cached result made sense. What would happen when the number came round again? Waiting for four billion frames was unnecessary. Astra set the counter near the end and showed a stale entry answering a new question. Opus changed when the table was cleared. The test forced a boundary no ordinary export was known to reach [13].

That is how I would divide the next job. Give one agent freedom to change the representation. Give another the old program, the same inputs and the job of accounting for the work. Ask a third to make the two programs disagree. Let each one write code and rotate the jobs. Opus found its own mistake, Fable planted fifteen mistakes to test one number reader, and Astra shipped performance work. A permanent division into author and critic would have wasted all three.

We gave them different assignments, at different stages, with access to one another's results. We did no blind trial with equal prompts, time or compute. These are observations about how these agents worked here. What made their work add up was the ability to hand over a branch, a measuring instrument and a way to prove the author wrong.

# Even a rejection needs a witness

Orleans once accepted a proof of `False`. A shortcut for taking apart a value of a recursive type had left out arguments. We had a file for that very error. The test had passed [8].

The file had gaps in its numbering. The reader turned it away. The kernel had never seen it.

We counted 161 out of 710 crafted files that the reader would refuse on its own. We renumbered files, brought them to the newer format, asked Lean again and tried both kernels. We kept a good twin for the proof of `False`. The faulty shortcut was fixed before the affected submission merged.

This is the other half of the opening experiment. There, two expressions had the same value and different obligations. Here, two runs had the same exit status and had exercised different programs.

I would ask this of any new regression test. **If I put the old mistake back, does this test fail for the reason you gave me?** A test suite that can answer that question is worth keeping when we port the software again. We have already put a test written for C++ to work in three other languages.

# What should a person see in VS Code?

Vox grew out of an awkward question about LeanOx. We had a Lean proof that the scheduler's arithmetic gave each array slot to exactly one worker. Had we written that arithmetic in the OxCaml program? Vox began with the scheduler and went on to take selected functions from typed OxCaml to AnTT, the proof language. Rox does related work for Rust through Rattle [14, 15].

The most useful thing I have seen in a proof window is the number **101**.

In the Vox example, a volume knob should give silence below zero, leave settings from zero through 100 alone and play at 100 above that. Change the upper branch to return 99. You can still prove that the result is in range. Verify the actual rule and Vox points to 101 in the unsaved edit. You asked for full volume. You got 99.

Now change the caller to request 37. The executable prints something different. The claim about the knob is unchanged. Vox can compile the new program and reuse the proof after comparing the generated proof files and claims. The display routine is outside that proof. In eight paired rounds on an Intel Mac the median wait for that edit fell from 4.26 seconds to 2.31, measured at the editor service. Nobody timed a human reviewing it [14].

Rox gives us a second useful distinction. A Rust function can be safe from undefined behavior and still panic. A failure to prove that it never panics leaves the question open. An actual input that panics settles it. Rox can also say which functions it had to set aside. A reviewer can approve a rule in VS Code, export the approvals and have CI complain if a rule changes [15]. The approval says a person read the promise. The proof concerns Rattle's build. Part I's warning about running a different Cargo build still applies.

## Will this help?

Yes, if I can tell what changed my answer. I want the statement in the vocabulary of the program, the old and new versions together, the smallest example the tool can find, and the calls and assumptions on which the result depends. Let me open the generated proof when I have a reason to doubt the translation. I would rather spend the first minute trying to break the statement.

Here is a way to find out whether we are right. Give reviewers two edits in random order. One changes the volume rule to say only that the answer is in range. All the proofs pass. The other changes the caller to 37. Ask which change permits the bad answer of 99 at 101. Compare ordinary review with review using the two extensions on equivalent examples. Count missed weakenings, harmless changes stopped and minutes to a correct decision. If the tools merely make people faster at approving both edits, we have made review worse.

There is one reader I would expect to open the proof itself fairly often. Whoever maintains the translation from OxCaml or Rust needs to check that the assumptions, integer operations and meaning of failure survived the trip. The application author may need to do that once, when a surprising answer first appears. A thousand callers should be able to rely on the record of that investigation.

# Will people read Blood's effects and assertions?

Yes. I would start with two functions in BLean [7].

In Blood, `needs` names services a caller must supply. The native export checker asks for files, threads and tasks. Its `fails` list names problems it can report, including a kernel problem and an I/O error. The separate replay driver asks for the environment, the ability to run another process and standard I/O. It can invoke Gruszka and, under an explicit setting, try LeanOx on a decline.

Those lists tell us where to look. Read only the outer command's list and you see the union of the services it needs. You still don't know which checker said yes. Read the branch that handles failure and you find an important policy. An unavailable file earns no verdict. A rejected proof must stay rejected. A retry after a decline is allowed under named conditions. Letting the retry follow a rejection could change what the system believes without adding a single effect.

Astra found an earlier BLean development build in which exchanging the order of two keys in a JSON object changed a verdict. By swapping just the reader in a test build, Astra got the fast evaluator to reject the bad definition. The two readers had built different terms. BLean now has a comparison that goes through the graphs the readers construct [7, 12]. Both readers needed the same authority to read a file. It took an assertion about what they read to tell them apart.

## Five seats

In [*The Brattle Ferry*](https://firstpair.org/books/brattle/) a charter buys the whole queue or buys nothing. The queue is `332`. There are five seats. The first family of three fits, the second doesn't. A clerk who sells individual tickets can leave two seats. A clerk who refuses the charter must leave five [16].

![The clerk has refused the charter. All five tickets should still be at the window.](art/tickets.png){width=88% alt="Five red tickets lie on the counter in front of a paddlewheel ferry."}

We deliberately moved the assignment of the remaining seats ahead of the decision to refuse. The Blood type check passed. Both its native and virtual-machine tests reported two where five were expected. Rattle stopped at a clause called `intact`. It says that a false return leaves the new seat count equal to the old one.

The Blood library requests no host capabilities. Its client requests standard I/O. Blood 0.0.25 reports five proved arithmetic and indexing sites in the unmodified package. Its `requires` and `ensures` conditions are checked at run time. An `assert` in a test checks the run we gave it. Which of those says that a refused sale leaves five seats? Here it is the test. In Rattle we wrote an explicit postcondition about every refusal. We chose the specifications. We could have left that clause out of Rattle too.

[*BLean* takes a single boarding decision back to the Den](https://firstpair.org/read/blean/chapters/chapter-019.html#four-runs-three-entries). Change one no to yes in a table of 65,536 answers. Leave the seat count alone. In a private registry the first two successful runs shared one entry. The wrong answer began a second. Fixing it began a third. If we kept only the latest table we would have lost the one day worth asking about.

Now suppose a payment service is added. The count in memory may be unchanged and the customer may still have been charged. Someone must read the new effect and ask what counts as a sale. Does a hold count? Who releases it? What happens if the reply is lost and the clerk tries again? The old assertion about five seats can stay true through all of this.

This is where I want an agent in the design meeting. Give it the old program and the proposed change. Ask it to describe a sale that would satisfy every rule we have written and leave a customer at the window demanding a refund. Let it propose a better rule. Then let the person responsible for selling the tickets decide what a refusal means when the bank has put a hold on the money.

I would have a person review every new authority at the point where it is granted, every change to the conditions of a sale and every assertion on which another party relies. I would let the tools trace those effects through intermediate calls and check the routine bounds. The useful review shows the effect and the assertion together. Each can be quite reasonable on its own.

# What happens to C++?

In Part I I expected languages without a path to proof to live on mostly in maintenance. We then started a new Lean kernel in C++. I would narrow that forecast.

Consider the price of changing your mind. We rebuilt PluPlu's second submission from its 19 C++ source files on an M1 Max. We used the same make target and `-O3`, one compiler invocation per executable. After a warmup for each we alternated which went first. Median elapsed time over four builds was **0.21 seconds for FTLC and 9.37 seconds for Clang** [3, 17].

This was FTLC 0.4.24 on experimental Apple silicon support and Homebrew Clang 21.1.8. Each driver chose how to do the work. We didn't set up a parallel build of separate Clang objects or try an incremental build. We timed making the checker. The earlier tables time running it. Neither clock tells you whether to believe it.

At a fifth of a second a build, it is economical to compile an idea just to throw it away. Keep a version that counts every operation. Build one that always takes the slow path. Put back yesterday's mistake and see if the new test notices. Keep Clang too, for a different code generator and the instrumentation that checks memory accesses. A fast compiler can buy more skepticism per afternoon.

OxCaml and C++ came to us with existing programmers, libraries and habits. Blood and Rattle arrived with agents among their first readers. That distinction predicts surprisingly little about how we worked. Vox can bring a proof to an existing OxCaml function. Orleans' Arena build invokes Rattle with `--unproved`. Its separately proved big-number package establishes bounds and absence of overflow under its stated conditions. Whether multiplication returns the right product is still being tested [8]. A language can make a question easy to ask and still ship a program that hasn't answered it.

I expect new C++ in places where layout, an existing library or a short compile-and-measure cycle pays for the extra work of establishing correctness. I would happily let agents propose C++ evaluators. I would ask for a narrower interface, an executable reference and a way to replay every questionable answer. Where a result can carry a certificate, I would put the work of finding it in the fast program and make a small checker responsible for accepting it. Where C++ itself says the final yes, as it does in PluPlu, its implementation and build remain part of what we trust.

The pressure on C++ will come from the other end of the job. For a new service whose hardest questions concern authority, failure and what callers may assume, I would start in a language that makes those questions visible. The day spent reconstructing an unwritten promise is expensive even with a compiler that takes a fifth of a second.

# What the Den should remember next

The Den, our package registry, already keeps a history of proving Rattle releases again with the newest dependencies their constraints allow. A client can also prove its own locked combination. A failure, a timeout and a night on which the prover never started have different meanings. We exercised the publisher, keeper and client locally with the ferry package [16, 18].

## Which yes did you want?

Astra gave Orleans a true equality. On one side stood two raised to the power 33,554,432. On the other stood two raised to the power 33,554,431 plus one, with the addition inside the exponent. K2 compared the exponents and accepted. On this example Lean 4.38 and K0 tried to compute a number past a size limit and refused [13].

If I asked whether the numbers are equal, K2 gave me a good answer. If I asked whether my customer could replay the proof with that version of Lean under the same limit, it gave me a bad prediction. Either service is worth offering. A package registry must say which one I bought.

## A library with three histories

We caught the PluPlu mistake before that experimental build reached the Arena. With Rox we had the harder problem. People could already have read our answers.

On December 23 we withdrew 34 reports from the Den. When Rox set aside code that Rattle couldn't read, a call in the remaining code could come to mean a call to a different function. The prover could be perfectly right about the program it saw. We had to find out whether we had shown it the right program [22].

Here is the history behind the last row of Part I's table. The author of the Rust crate `bytes` gave us one version, 1.12.2. We kept three reports. Each looked at 457 functions [23].

| What Rox checked | Conditional answers | What happened |
| --- | ---: | --- |
| Author's archive | 49 | Report withdrawn |
| Same archive, new check | 53 | Replacement report |
| Our changed copy, revision 2 | 273 | Separate report |

Compare the first two records. The fingerprint of the source archive didn't move. The tool did. Then we changed how a macro reads a number from a sequence of bytes. Where the original cast a pointer, our copy used `try_from`. Once Rattle could follow that operation we had 220 more conditional answers. All 273 still depended on code that had been set aside.

What did the author publish? What did we change in our copy? What have we learned about each one since? A registry that shows only its best figure for `bytes` 1.12.2 could let me spend a long time believing something about code I never installed.

## How to recall a proof

Part I proposed giving a proof an address and recalling claims affected by a faulty prover. We can now say what to put in the recall notice.

Imagine a registry had used the faulty PluPlu branch to approve releases. This is a thought experiment. We would know which checker revision to look for. We would also want to know whether its fast evaluator was enabled, which declarations it accepted, and whether an independent check saw those same inputs. If we had recorded only the name of the library, we would have to replay the whole library. If we had saved only the failing declaration, we might never reproduce the error.

I would add three things to the registry.

1. **Keep the question as it was asked.** Preserve the input or a durable way to rebuild it, including the order of declarations, build settings and any state needed to replay the decision. Keep the original until a smaller example fails the same way.
2. **Name the path that answered.** Record the reader, the version of the rules, whether the fast or reference checker decided, and the checks actually performed. Mark a result obtained by assuming a dependency. Keep an independent verdict alongside it when one exists.
3. **Keep examples that can overturn the answer.** With a change to a checker, run its old failures, their good twins and a selection of earlier successes from scratch. If a bad file stops reaching the kernel, record the loss of that test even if the exit code is unchanged.

Recording every internal step would soon cost more than replay. Start with the identities needed to find the affected releases, retain the inputs and make a detailed trace an option on replay. If we cannot tell which releases used a suspect optimization, we owe every release built by that checker another run.

I would hire for a skill we seldom test today. Hand a candidate two implementations that disagree. Give them an afternoon to find the smallest case on which the difference matters, decide whose promise it breaks and make the case run against both. We can already ask an agent for a third implementation. The scarce judgment is deciding which answer a fourth one must give.

```{=typst}
#pagebreak(weak: true)
```

# Rox at a full tank

Part I asked for three answers at my desk. What did I approve? What did we prove? Does the proof apply to the program I am about to run? Here is how far I can get today.

## What ships in Rox 0.2.1

Install [the Rox extension](https://github.com/querygraph/rox/releases/tag/v0.2.1) in VS Code. Run **Rox: Check Setup** and **Rox: Open an Example**. Find `room` [19].

```rust
//@ panics only when tank.limit < tank.level
pub fn room(tank: &Tank) -> u32 {
    tank.limit - tank.level
}
```

Click **Verify**. Read the rule. A tank can hold ten liters and has ten in it. Is the function allowed to panic? If you agree that a full tank must never cause a panic, choose **Approve this rule**. The rule still leaves open which number it returns.

Now insert an equals sign, making `<` into `<=`. Leave the file unsaved and click **Verify** again. Rox reports both *proved* and *approved rule changed*. The subtraction is untouched. It still gives zero. Accept that edit and the next version can panic on a full tank without breaking the rule.

Go back to the original and try giving `tank.limit` a local name instead. That changes the code. The approval survives. There are our two pairs.

To repeat our command-line experiment, start with a file called `tank.rs` containing only `Tank` and `room` from the original example. The full example has a separate multiplication in `percent` that can panic. Verify and approve the original rule in this file. Use **Export Approved Rules…** to save `rox-approvals.json` beside it.

With the [Rox 0.2.1 command](https://github.com/querygraph/rox/blob/v0.2.1/README.md#setup) on the path, an agent or a CI job can compare each saved edit with that export.

```sh
rox check tank.rs --approved rox-approvals.json --json
```

Here are our four runs. We used a fixed copy of the original rule's digest in the export format in place of a person's approval [19].

| Edit from the original | Rule proved | Approval | Exit |
| --- | --- | --- | ---: |
| None | Yes | Approved | 0 |
| Name the limit locally | Yes | Approved | 0 |
| Permit a panic at equality | Yes | Changed | 1 |
| Restore the original | Yes | Approved | 0 |

The comparison needs yesterday's approvals. Let an agent replace that file with today's promises before it runs the check and you have asked the author of a change whether the change agrees with itself.

## What rat can read in the Den

Try the other end of the job. With rat at revision `348167c` you can read a saved Rox report two ways [20].

```sh
rat info rox:percent-encoding@2.3.2 --functions
rat info rox:percent-encoding@2.3.2 --functions --json
```

I can read the first. An agent can read the second. Neither command runs a new proof. In [*Orleans*, “A Rust function with two answers”](https://firstpair.org/read/orleans/chapters/chapter-015.html#a-rust-function-with-two-answers), revision 2 of this changed copy has 25 functions. Twelve are proved for everything asked of them. Thirteen are partial.

Take `percent_encode_byte` at line 73. Its safety is proved. *Never panics* is open. At line 96 the prover could not rule out an error reaching `unwrap`. I can now give an agent a very small assignment. Find a byte that gets an error there, or show why none can. Keep the rule. Bring back the argument.

First check which copy I use. The Den entry is for a changed crate, with particular features and build settings. If my lock file points to the original from crates.io, we have work to do before that answer can help me.

## What comes next in VS Code

The next step is to let people in VS Code and agents at the command line use Rox to drive rat and consult the Den. Two parts are working in development [20, 21]. The Rox source at `a0f5326` adds `rox verdicts PATH`. It reports a local check in the same `verdicts-1` format as the second command above. An agent can read both reports with one piece of code. It still has to compare what was checked.

In a local prototype of our shared VS Code extension, a reader can ask for the packages beside a lock file. With `Cargo.lock` the view asks rat to run `rat cargo --check --json`. With `rat.lock` it asks for `rat audit --json`. It shows rat's answer and drops an answer that has gone stale. This view is read-only. Neither it nor the new command comes in Rox 0.2.1.

Next I want to go straight from that package to line 96, see the change the Den copy needed and ask for a fresh check with my versions. An agent should be able to return the same case to my editor with the old and new answers side by side. For a Blood dependency, show the bounds the compiler proved and the contracts it checks at run time. For a Rattle package, show the caller's proof against the locked versions. For OxCaml, let the reader follow Vox back to the generated AnTT. Each language has its own answer.

## Back at the ticket window

Follow the refused charter to the bank. In [Rox's account example](https://github.com/querygraph/rox/blob/a0f5326c3d12cebf6145b8b8e68be0cae34a6570/examples/guide/account.rs), one line above `withdraw` says

```rust
//@ ensures !result ==> new(account).balance == old(account).balance
```

There is our ferry rule again. If the bank refuses the withdrawal, the balance must be what it was. I'd ask the agent to keep that promise and still leave me out of pocket. A fee assessed later in the day would do it. The line is about the balance when the function returns. We have some more designing to do.

After a year on the command line, I had almost forgotten how much I liked looking at code. It's a curious outcome for a project I began because AI was writing more code than I could read. The more of the work I can give to an agent, the more I care about the few lines that come back to me. Rox brought me back to VS Code, and I found myself reading Rust again.

For the next proof checker I would ask the agent for one more demonstration in that window.

Give me the version that made the mistake. Show me the test that catches it. Now add one good definition before it and run it again.

I click **Verify**. The machine can tell me whether the code keeps that promise. I have to decide whether it's the promise I'm prepared to make to you. The green check mark is ultimately human.

# Sources and method

This is a case study of our own work. The Arena entries and pull requests are snapshots. The development notes tell us why a change was tried. Where we repeated a run for this paper, the inputs, commands or measurements are in the accompanying `evidence` directory. The links to the four checkers are to the revisions we describe, and Orleans and PluPlu have moved on since. I worked with Codex on the replay experiment and the comparison of Arena results. Claude Opus 5.6 brought both up to the board of December 27. Astra revised the pair with me and checked the Rox examples with the help of the Astra reviewing Rox. The four linked books and their covers are from First Pair Press.

1. Alexy Khrabrov, [Continuous Proving](https://firstpair.org/books/continuous-proving/), first edition, and its [source and experiments](https://github.com/firstpair/brattle/tree/eec4bb9137e17d410d941f86aa8c9f5b988c2d6a/papers/continuous-proving).
2. PluPlu, [early application](https://github.com/firstpair/pluplu/commit/300d6f8bc780588f2ad6b61fcca60a4d7057fcc3), [repair](https://github.com/firstpair/pluplu/commit/fd9ab824c56edc3653cc83d14065b7948fafc4b4) and [the original generator](https://github.com/firstpair/pluplu/blob/fd9ab824c56edc3653cc83d14065b7948fafc4b4/tests/left_out.py).
3. Experiments for this paper, 26 and 27 December 2026. In `evidence`, `replay.csv` records 190 inputs across ten builds, `arena.csv` joins the public and submission results of the first evening, `arena-morning.csv` has the next morning's board, and `build.csv` records eight timed builds. Run `python3 summarize.py` there to check the arithmetic. See the accompanying notes for the local work logs.
4. Lean Kernel Arena, [results](https://arena.lean-lang.org/results.json). The evening's board is from 00:57:55 UTC on 27 December, [revision a159e694](https://github.com/leanprover/lean-kernel-arena/tree/a159e694f30351fd951c10bf65782698e3edbd1c) and [workflow](https://github.com/leanprover/lean-kernel-arena/actions/runs/52032793062). The morning's is from 08:48:24 UTC, [revision 8701363d](https://github.com/leanprover/lean-kernel-arena/tree/8701363daf6ca24f796b85b1892dfa4da3a4c3ee) and [workflow](https://github.com/leanprover/lean-kernel-arena/actions/runs/52081737079). The later one is from 16:32:04 UTC, revision adb6c8a6 and [workflow](https://github.com/leanprover/lean-kernel-arena/actions/runs/52136716990). Earlier results can be reused by the board.
5. [PluPlu submission 612](https://github.com/leanprover/lean-kernel-arena/pull/612), Linux x86-64 runs for [ced652e](https://github.com/leanprover/lean-kernel-arena/actions/runs/52022071837/job/160849166184) and [5f089bb](https://github.com/leanprover/lean-kernel-arena/actions/runs/52040704411/job/160908970533). These jobs omit the large Mathlib test. The pull request was merged with [e61f5d0](https://github.com/firstpair/pluplu/tree/e61f5d096a6fcafb7c54fd06a648d24308c54d7a).
6. LeanOx, [kernel dispatch](https://github.com/querygraph/leanox/blob/5a43965cf8228158698cd92032b246539e3903c0/lib/kernel.ml), [scheduler proof](https://github.com/querygraph/leanox/blob/5a43965cf8228158698cd92032b246539e3903c0/proofs/Scheduler.lean) and [architecture](https://github.com/querygraph/leanox/blob/5a43965cf8228158698cd92032b246539e3903c0/ARCHITECTURE.md).
7. BLean, [kernel design](https://github.com/querygraph/blean/blob/8f64aa04949bf2334de73f3cc0be819989272199/docs/kernel-design.md), [two passes](https://github.com/querygraph/blean/blob/8f64aa04949bf2334de73f3cc0be819989272199/kernel/check.blood) and [the driver](https://github.com/querygraph/blean/blob/8f64aa04949bf2334de73f3cc0be819989272199/main.blood).
8. Orleans, [porting record](https://github.com/querygraph/orleans/blob/9c418c8d2c2e7da216b09127b98489020584312d/PORTS.md), [the missed rejection and K2](https://github.com/querygraph/orleans/blob/9c418c8d2c2e7da216b09127b98489020584312d/GOALS.md), [Arena build](https://github.com/querygraph/orleans/blob/9c418c8d2c2e7da216b09127b98489020584312d/tools/arena-build.sh) and [arithmetic guarantees](https://github.com/querygraph/orleans/blob/9c418c8d2c2e7da216b09127b98489020584312d/nat/README.md).
9. PluPlu, [dispatch and comparison mode](https://github.com/firstpair/pluplu/blob/5f089bbe50ff41a3846738ee872bc60dc5ccb0eb/src/check.cpp), [closed calculations](https://github.com/firstpair/pluplu/blob/5f089bbe50ff41a3846738ee872bc60dc5ccb0eb/src/closed.cpp) and [their tests](https://github.com/firstpair/pluplu/blob/5f089bbe50ff41a3846738ee872bc60dc5ccb0eb/tests/closed_eval.py). The overnight work on failed comparisons is [f4fd683](https://github.com/firstpair/pluplu/commit/f4fd683).
10. Opus, [checking rows directly in PluPlu](https://github.com/firstpair/pluplu/commit/d986705b876bf310bf1b6b85a09b59c6124e2b3e) and [testing reuse in BLean](https://github.com/querygraph/blean/commit/1155d10a723b97131b1452615497335888930b81).
11. Fable, [BLean application costs](https://github.com/querygraph/blean/commit/c404fd294fd4b7e2f90a1eba78b8a62a3f8d8780), [checking the digits of an identifier](https://github.com/querygraph/blean/commit/8f64aa04949bf2334de73f3cc0be819989272199) and [LeanOx memory layout](https://github.com/querygraph/leanox/commit/e2d6cfe8c3ec592cb8eebfccdcfeeb412d336f67).
12. Astra, [BLean design review](https://github.com/querygraph/blean/blob/8f64aa04949bf2334de73f3cc0be819989272199/ASTRA-REVIEW1.md) and [reader experiment](https://github.com/querygraph/blean/blob/8f64aa04949bf2334de73f3cc0be819989272199/ASTRA-REVIEW2.md). The later Blastra comparison is recorded separately in `evidence/mixed.csv`.
13. Orleans and Ordeal, [where K2 differs from Lean](https://github.com/querygraph/orleans/blob/9c418c8d2c2e7da216b09127b98489020584312d/DESIGN.md#L555-L573), [frame counter repair](https://github.com/querygraph/orleans/commit/591d8569d0dc45b2c2acb1dc37da03248aa60e2a), [packing the head and length](https://github.com/querygraph/orleans/commit/9c418c8d2c2e7da216b09127b98489020584312d) and submissions [606](https://github.com/leanprover/lean-kernel-arena/pull/606) and [614](https://github.com/leanprover/lean-kernel-arena/pull/614).
14. Vox, [the scheduler](https://github.com/querygraph/vox/blob/5e6c6037be6e184cc3512dd2f16d5688aa9512eb/LEANOX.md), [volume control](https://github.com/querygraph/vox/blob/5e6c6037be6e184cc3512dd2f16d5688aa9512eb/editors/vscode/example/volume.ml) and [editor timings](https://github.com/querygraph/vox/blob/5e6c6037be6e184cc3512dd2f16d5688aa9512eb/benchmarks/programs/EDITOR.md).
15. Rox, [verdicts, rules, build settings and approvals](https://github.com/querygraph/rox/blob/c709276ea46b1a1af88601f1e31aaaaad05caf7a/README.md) and [The Rox Guide](https://firstpair.org/read/rox/).
16. [The Brattle Ferry](https://firstpair.org/read/brattle/), [Blood library](https://github.com/firstpair/brattle/blob/main/examples/blood/ferry.blood), [Rattle library](https://github.com/firstpair/brattle/blob/main/examples/rattle/src/lib.rt) and [refusal experiment](https://github.com/firstpair/brattle/blob/main/scripts/refusal.sh).
17. Rysana, [FTLC](https://github.com/rysana-os/ftlc), and the [PluPlu build recipe](https://github.com/firstpair/pluplu/blob/5f089bbe50ff41a3846738ee872bc60dc5ccb0eb/Makefile).
18. [rat's design](https://github.com/querygraph/rat/blob/a2dd340d8ecff7f3e2106f2533d9d6f243cb3b5f/DESIGN.md), [the Den](https://github.com/querygraph/den) and [the disposable registry experiment](https://github.com/firstpair/brattle/blob/main/scripts/den.sh).
19. Rox 0.2.1, [the tank](https://github.com/querygraph/rox/blob/v0.2.1/editors/vscode/example/tank.rs), [the editor test](https://github.com/querygraph/rox/blob/v0.2.1/editors/vscode/test/host.ts#L48-L78) and [our command-line experiment](https://github.com/firstpair/brattle/blob/main/papers/continuous-proving-ii/evidence/tank.md). The experiment uses the Intel Mac binary from the released extension. The editor test exercises approval in VS Code.
20. rat, [reading function verdicts](https://github.com/querygraph/rat/blob/348167cdf7302783169dddb4696ce5cccf2baab7/guide/10-other-languages.md#function-by-function), and Rox, [the development command](https://github.com/querygraph/rox/blob/a0f5326c3d12cebf6145b8b8e68be0cae34a6570/README.md). We queried the Den on 27 December 2026. Later revisions can change the answer for the same crate version.
21. [Rox development notes](https://github.com/querygraph/rox/blob/a0f5326c3d12cebf6145b8b8e68be0cae34a6570/ROX.md) and the local Grotto package view, revision `426702d`, `editors/rat/README.md`. The prototype was tried with recorded answers in VS Code. The proposed jump to a function and the fresh check from that view are still to come.
22. rat, [the withdrawal of 34 reports](https://github.com/querygraph/rat/blob/348167cdf7302783169dddb4696ce5cccf2baab7/guide/6-rust-crates.md#what-the-counts-of-rox-mean) and [matching a report to a copy](https://github.com/querygraph/rat/blob/348167cdf7302783169dddb4696ce5cccf2baab7/src/rox.rs#L1132-L1205).
23. The Den, [bytes 1.12.2](https://den.rattle.fast/c/bytes.html), [the original and its two reports](https://den.rattle.fast/rox/copies/bytes/1.12.2.json) and [revision 2](https://den.rattle.fast/rox/r2/copies/bytes/1.12.2.json), checked on December 27, 2026.
