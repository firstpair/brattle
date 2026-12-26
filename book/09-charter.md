# 9. The refund that never happened

A charter clerk handles a single invoice for all the groups. Suppose the clerk starts with five places, processes the first family and runs out of room for the next. A passenger checks the receipt. It says the charter failed. They ask for proof that all five seats are available for sale again.

In this implementation there is no refund routine. The calculation can spend imaginary seats for as long as it likes. Only the final assignment spends a real one.

@@pair charter

The crucial design choice predates both implementations. `load` accepts a starting number, keeps a private counter and returns a proposed result. Calling it cannot spend the seat balance stored by its caller. The charter function has the exclusive borrow that could change that balance. It exercises that authority in one place.

## What does atomic mean here?

Success commits the entire booking. Failure preserves the caller's original byte. This describes what a *single caller* sees on return. It provides no protection against power loss halfway through a database update. It says nothing about two clerks looking at separate replicas. If you take this function to a shared store, put the read, decision and write in a transaction with appropriate concurrency control.

The proof has three distinct parts. `sold` ties the Boolean to the count reaching the end. `cost` connects the successful balance to the model's remainder. `intact` keeps the old balance available for any refusal. The empty invoice exercises a subtle intersection of the first two. It succeeds and costs zero.

@@pair test-charter_sale

## Make the bug

Use a disposable copy. Leave the original assignment in place and add a second assignment immediately after the call to `load`, before the comparison. The changed lines in the two copies are these.

| Blood | Rattle |
|:---|:---|
| `free = left` | `*free = left;` |

In both programs the premature write makes the line's partial result visible even on a refusal. The happy path writes the right number twice. An exact-fit test will happily report success.

```sh
scripts/refusal.sh blood
scripts/refusal.sh rat
scripts/refusal.sh foundation
```

Each command makes its own temporary copy, requires the expected failure, and exits successfully only when it sees the diagnostic. You can read the test by itself without running the script.

| Moment | Correct | Premature write |
|:---|---:|---:|
| Before `charter` | 5 | 5 |
| After computing `load` | 5 | 5 |
| Just before the failed return | 5 | 2 |
| Boolean seen by the clerk | false | false |
| Seats seen by the next customer | 5 | 2 |

Both Blood engines caught the first discrepancy in the charter test. The VM reported `assertion_failed: 2 != 5`. The test's first line, which checks refusal, passed. The next assertion, which reads inventory, located the damage.

Both Rattle runs identified the goal `returns-then-count-len-clause-intact`. In the context printed above it, the end balance equals the second component of the result of `load`. The goal asks that it equal the original balance. These facts need not agree. The queue `332` and capacity 5 are a counterexample you can hand to a colleague.

An open proof goal alone can also mean the checker needs help. Here a concrete input settles the question. A new lemma could not honestly bridge the gap. Move the write back below the comparison.

## What each failure buys you

A test gives the next engineer a short path to the broken sale. The contract gives that engineer a rule for every refusal, including a damaged byte late in a longer queue. Keep both. They explain different parts of the repair, and the test makes a fine first demonstration for a clerk who has never read AnTT.
