# Continuous Proving, Part I. Can I take the proof home?

**Part I · The vision**  ·  [Read Part II · What survives a rewrite?](https://querygraph.ai/continuous-proving-ii/)

![A rat carries a package on a rattlesnake above the Den. The lights make a figure eight over San Francisco.](assets/continuous-proving-headboard.png)

*December 27, 2026 · Alexy Khrabrov*

I have a Rust function with a proof that it never reads outside a slice. We built it with Cargo, asked for a byte a very long way away and got 77. That was the byte just before the slice.

The proof checks.

```rust
pub fn get(s: &[u8], i: usize) -> u8 {
    if i + 1 > s.len() { return 0; }
    unsafe { *s.get_unchecked(i) }
}
```

Rattle can read Rust. In the build it checked, an addition that overflows stops the program. In our Cargo release build we passed the largest possible `usize`. Adding one gave us zero. The test let us through.

Calling `get_unchecked` with that index is undefined behavior. You have no reason to expect 77. I would be very unhappy to see it in a specification.

For a while the registry I built would have put the word *proved* next to a package like this one. We changed the registry. We also learned to ask a question I wish I’d asked on the first day.

**When I install your package on my machine, do I get the proof too?**

## The work starts before the code

What do you want `get` to do? I want the byte at the index I give it, and zero if there’s no such byte. An agent could give me a much smaller function that satisfies the safety claim at the top of this page. It could always return zero.

I would like that conversation to happen while we’re designing the program. The agent can write a first draft of the promise, try to break it and propose a fix. Somebody who depends on the answer should read the promise.

Then comes Sunday. You shipped your library on Friday. On Sunday a dependency gets a new release. On Monday I install your library. The name and version on your package haven’t changed. The arithmetic underneath it might have.

CI tests it. CD ships it. **Continuous Proving** keeps asking which promises hold for the program people actually use.

## What I want to see on Monday

I built [rat](https://github.com/querygraph/rat) to work with the versions in my project and [the Den](https://den.rattle.fast/) to remember what we’ve checked. On December 26 we ran all 27 Rattle releases then in the Den against the newest dependencies each allowed. That took fourteen minutes on one machine.

Here’s what I want [Rox](https://firstpair.org/books/rox/) to do with those fourteen minutes. Let me click the check mark in VS Code and see the promise I approved, what the prover established, and whether the evidence fits the build in front of me. Give the agent at the command line the same answers. If the answers differ, bring me the smallest case that explains why.

For `get` I’d like two calls on my desk. Try the largest index. Then try index zero on a slice containing just the byte 77. This time I insist on getting it back.

[![Continuous Proving, a white paper by Alexy Khrabrov](assets/continuous-proving-cover.png)](https://firstpair.org/books/continuous-proving/)

[Read Part I on First Pair](https://firstpair.org/books/continuous-proving/) · [PDF](https://firstpair.org/continuous-proving/pdf/) · [EPUB](https://firstpair.org/continuous-proving/epub/)

In [Part II](https://querygraph.ai/continuous-proving-ii/) we change the proof checker itself. We had four of them to try. Their books are together on the [Formal Verification shelf](https://firstpair.org/#library-shelf-formal-verification).
