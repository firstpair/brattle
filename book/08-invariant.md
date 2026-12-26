# 8. A proof you can walk through

On a busy day the clerk can hand over the window halfway through the line. The next clerk knows the original capacity, the line, how far the first clerk got and how many seats are left. What statement makes this a safe handover?

Finish the remaining line from the current state. The answer must be exactly the answer you would have obtained by starting again at the beginning.

## The handover, written down

@@file examples/rattle/proofs/Invariants.antt

The name `load-given` comes from Rattle's generated interface for the function. The record supplies a fact about `loop-i` and a decreasing number for that loop. The field name depends on the source. When adapting the example, let the prover print the name before typing it.

In the equality, `drop now.i now.queue.now` means the suffix after removing the first `i` elements. The first `now` is a snapshot of the loop variables. The last `.now` reads through an immutable reference in that snapshot. An easy transcription mistake is to give `length` the reference where it expects a list. Inside the invariant use `length now.queue.now`. The generated context for the measure has `length now.queue`, as the file shows.

## Four places to check

**Arrival.** Before the first iteration, `i` is zero and `free` equals capacity. Dropping zero bytes leaves the whole queue. The left side and right side of the equality are identical. This explains why the invariant can start without a special case for an empty line.

**Success.** Suppose the next byte decodes to three and the boat has five places. The model advances the count once and removes three seats. The program does the same through `board`, whose contract supplies the new state. The remaining input shrinks by one byte. Finishing that shorter input from the new state still gives the original answer.

**Refusal.** There are two exits here. A bad byte fails one of the model's first two comparisons. A valid group that cannot board fails the last one. In both cases the model returns the current pair. The `kept` clause is essential on the second path. Without it we would know the sale failed, with no assurance about the register.

**End of input.** The cursor is bounded above by the length and the loop condition has become false. Together those facts force equality. Dropping that many elements leaves the empty list. The first equation of `manifest` returns exactly the two locals that the program returns.

There is a separate question about whether the loop can continue forever. Every path back to the top consumes one byte. The quantity `length - i` gets smaller on each such path. A failed booking exits instead. If you ever change a refusal into a retry, account for what decreases on the retry path.

## The proof search

@@file examples/rattle/proofs/Lib.antt

The default tactic uses facts about elements, a step relating consecutive dropped prefixes, and a fact about dropping at least the length of a list. Those facts connect the list in the specification to the indexed access in the program. The word `Unsafe` in an upstream module path is part of that module's name. No foreign code, extra axioms or unproved application modules were requested by this package.

On a new problem, start with a claim you could explain to the second clerk. Let the checker show which premise it lacks. A loop bound is a good first fact. Only the equality above ties all the sales already made to the sales yet to come.

## Put Blood's report alongside it

| Function | Safety sites reported by Blood 0.0.24 | What to inspect separately |
|:---|:---|:---|
| `reserve` | Subtraction and addition | Charge exactly the party size |
| `decode` | Subtraction | Admit precisely digits 1 to 9 |
| `load` | Slice index and cursor increment | Stop on the first refusal |

The profile of this package printed `5 proved, 0 checked` and also excluded six of twelve definitions from its body counts. Five is a count of safety sites. It is neither the number of functions proved correct nor the number of possible waiting lines. Blood has runtime postconditions for the bounds of `load`. In this library the functional behavior of `board`, `decode` and `charter` is covered by tests. Rattle proves `load` and `charter` against the recursive model for all inputs within its target and execution assumptions. In Blood, put the ordinary examples and the arithmetic report next to each other. In Rattle, put the proved postcondition next to the definition it names. In both cases, read the captain's rule one more time.
