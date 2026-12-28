# Continuous Proving, Part II. What survives a rewrite?

[Read Part I · Can I take the proof home?](https://querygraph.ai/continuous-proving/)  ·  **Part II · The experiment**

![Fable, Astra and Opus gather around a book above Venice, between a pelican and a swan.](assets/continuous-proving-ii-headboard.png)

*December 27, 2026 · Alexy Khrabrov*

We gave our proof checker a file with a mistake in the last definition. It caught it.

We added one good definition earlier in the file. Now the mistake got through.

Nothing in the last definition used the one we’d added.

## The line we had to keep

Imagine a function that takes a number and always returns seven. Give it 23 and it returns seven. Give it Tuesday and a machine that throws away the argument can still produce seven. A proof checker has another job. It has to object that Tuesday isn’t a number.

Opus had made an experimental version of [PluPlu](https://firstpair.org/books/pluplu/), our C++ checker for Lean, faster by letting it apply functions early. By the time it looked up a previous answer, Tuesday was gone. If the earlier definition had left just the right entry in the cache, the checker could recognize the result and skip the question about the argument.

The local tests passed. Three minutes after reporting the results, Opus withdrew the change. It had read its own code again.

We tried 45 bad files with five earlier definitions in each one. The experimental build accepted **40**. Delete those five definitions and it accepted **four**. On the first file we put the definitions back one at a time. Only `warm1` turned a no into a yes.

If you send me just the line with the error, I can give you a demonstration in which the faulty checker and the repaired one both catch it. Please send me the file.

## Four shots at the same program

One of the pleasures of programming with AI is that I can ask for the same program four times and mean it. I worked with Fable, Astra and Opus on [LeanOx](https://firstpair.org/books/leanox/) in OxCaml, [BLean](https://firstpair.org/books/blean/) in Blood, [Orleans](https://firstpair.org/books/orleans/) in Rattle and PluPlu in C++.

On the December 27 Lean Kernel Arena board, PluPlu finished Mathlib in 8.30 seconds and Orleans in 8.35, the two fastest times on that run with eight workers. The Arena ranks by instructions. I was watching the clock.

The next leaderboard can take away those five hundredths of a second. The [190 files we tried on ten builds](https://github.com/firstpair/brattle/tree/main/papers/continuous-proving-ii/evidence) are something I can give the next team.

## Try it with one keystroke

You can give yourself the reviewer’s job in [Rox](https://firstpair.org/books/rox/). In VS Code run **Rox: Check Setup**, then **Rox: Open an Example** and find `room`. Read the rule, verify it and approve it if you agree.

```rust
//@ panics only when tank.limit < tank.level
```

Now add an equals sign. Verify again.

The rule still proves. Rox says the approved rule changed. You had a ten-liter tank with ten liters in it. A moment ago the function had to handle it without a panic. The new rule allows a panic on a perfectly full tank.

An agent can check a saved change against the rules you approved. It can also ask rat for the function-by-function evidence the Den has about a Rust dependency. The paper shows both commands, the results we got and the work under way to bring the two together in VS Code.

I’d like the agent to come back with those ten liters. That’s a change I know how to review.

[![Continuous Proving, Part II, narrated by Fable, Astra and Opus](assets/continuous-proving-ii-cover.png)](https://firstpair.org/books/continuous-proving-ii/)

[Read Part II on First Pair](https://firstpair.org/books/continuous-proving-ii/) · [PDF](https://firstpair.org/continuous-proving-ii/pdf/) · [EPUB](https://firstpair.org/continuous-proving-ii/epub/) · [Both papers and all four books](https://firstpair.org/#library-shelf-formal-verification)
