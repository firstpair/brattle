# 12. Change the sailing order

A week later the captain offers the two spare seats to the couple. The new instruction sounds like a one-line change. Continue searching when a party is too large. Before touching the loop, draw the new receipt.

## Exercise 1. A cursor that lies

For `332` and five seats, the desk now serves the first and third parties. Write down the number of groups served, the number of bytes inspected and the number of seats left. Which number should a passenger agent use to find the first party left behind?

**Worked answer.** Two groups boarded. The clerk examined three bytes. Zero seats remain. The first refused party is at offset one. No two of those four facts describe the whole outcome.

In the old program, `i` meant both the number boarded and the position in the input. That equality made returning the pair sufficient. In the revised design give the cursor and the accepted count different names. If the clerk must call the waiting passengers back, also save the rejected indices. One number cannot identify multiple gaps.

In Blood, add the new case to the tests before changing the loop. Check that a jump over a party still advances the cursor. In Rattle, write the new recursive model first. Its refusal branch now recurses on the tail with unchanged seats. The measure still decreases because inspection consumes input. The existing `exact` clause is exactly what should stop the old model from passing silently.

One more trap. If the new function returns the number **inspected** where `charter` expects the number **accepted**, a refused order can be billed as complete. Keep the old operation for charters or give the new operation a result with named fields. This is a reason to resist reusing a convenient integer.

## Exercise 2. Split the input in two

The scanner delivers `3` and then `32`. Start with five places. Can you run `load` twice, passing the remaining seats forward and adding the two party counts?

**Worked answer.** Here the first call returns `(1, 2)`. It accepted its entire chunk. The second call returns `(0, 2)`, giving the correct combined answer `(1, 2)`.

Reverse the cut. The first chunk is `33`. Its answer is again `(1, 2)`. But the first chunk did **not** finish. Continuing with the final `2` would jump the queue. Under the original rule the second call is legal only if the first count equals the first chunk's length.

This gives a useful property for a streaming version. If the prefix was consumed, combine its count with the count for the suffix starting from the prefix's remaining seats. Otherwise return the prefix result unchanged. Test both cuts in Blood. In AnTT, split the argument by cases on the first byte of the prefix and use the recursive calculation on the shorter prefix. The empty prefix is the base case. The proof obligation is about concatenation and order, beyond the single-call theorem in this release.

## Exercise 3. Make bad tickets visible

The office wants three messages on the receipt. "Complete," "unreadable ticket" and "next party too large." Must we change the library?

**Worked answer.** As long as the caller retains the original byte slice, it can reconstruct the reason. When the count equals the length, return complete. Otherwise examine the byte at that count using `decode`. An absent value identifies bad input. A valid digit identifies an oversized party because a valid positive party that fits would have boarded.

The order of those checks matters. Looking up the next byte on a completed queue is an out-of-bounds access. Blood can diagnose or guard that index. Plain Rattle asks why it is in bounds. In either language compare the control flow against `load` before relying on the interpretation. The optional policy change in the first exercise would invalidate it.

## Where I would start a port

For a small service that already uses Blood, I would start with `board`. Its whole byte domain fits in a routine test. I would keep the protocol examples at the application boundary and use `blood profile --prove` on the arithmetic and indexing that actually ship.

For a customer asking specifically whether an arbitrary queue can ever lose an unserved family's place, I would take the model to the customer first. Have them trace `332` and the damaged ticket. Then use Rattle to check the implementation against that agreed model. A proof is most valuable here because the order requirement spans any number of steps.

If two implementations must stay in use, keep the same small receipts in both test suites. Have each build its own client. A shared typo in a specification is easier to spot in a passenger story than in a green column of check marks.
