# 5. Lend the clerk a counter

A sign above the window says that parties travel together. We need a function that can refuse a sale, tell the clerk what happened, and update the real count exactly once. The name `free` must refer to the caller's inventory.

@@pair board

Blood marks the argument `mut free`. The caller writes `board(mut free, 3)`. A plain parameter gives the function read access. An explicit `move` transfers ownership where needed. For a local variable, `let` already allows change. In particular, the word `mut` on the call is about lending the caller's storage to this operation.

Rattle takes `&mut u8`. The body reads and writes the byte through `*free`. A local binding needs `let mut` if we intend to change it. At the call site, `&mut free` lends exclusive access for the call. Writing `mut` on a local copy inside a function would never give us the caller's seat counter.

| Action | Blood | Rattle |
|:---|:---|:---|
| Start with five | `let free: u8 = 5` | `let mut free = 5;` |
| Lend it | `board(mut free, 3)` | `board(&mut free, 3)` |
| Store the remainder | `free = reserve(free, party)` | `*free = reserve(*free, party);` |
| Read again after the call | `free` | `free` |

## What happened on a refusal?

@@pair test-two_refusals

The second and third calls both return false. The reasons differ. One is an invalid request. The other is a perfectly good request for a boat with more space. The fourth assertion asks about a value that neither call returned.

This is why the Rattle code has three named clauses. `yes` uses a double implication. Success is permitted exactly for a positive party that fits. The reverse direction rules out a clerk who always refuses. `paid` says how much a success costs. `kept` says what the next customer can rely on after a failure. The names appear in diagnostics when an implementation breaks its promises.

The mathematical reference has two observations. `free.old` is the byte on entry. `free.new` describes it at the end of the mutable borrow. These names let the contract relate states without allocating an undo buffer. No corresponding historic value is hidden in the Blood function. Its tests take responsibility for inspecting the byte after each call.

## A complete experiment on two bytes

A seat count fits in a byte. So does a party size. There are only 256 times 256 combinations. Blood can afford to try them all.

@@blood test-all_byte_pairs

The loop endpoints are exclusive. Converting each loop value to `u8` is safe because the largest value reached is 255. The check adds the charged amount in a wider type, so a bad result cannot hide behind a wrapped sum. The first assertion prevents a program that always refuses from passing the accounting test.

This is exhaustive for a single call on two bytes under the tested semantics. It leaves open the order of an arbitrary line and what a caller might do after this function returns. If we change the inputs to `u32`, the same nested loops have more than eighteen quintillion cases. The Rattle statement about one call barely changes. The cost of enumeration does.

## What changes for a ticket you cannot copy?

The counter is a convenient first example because the byte itself is easy to copy. A ticket with a unique right of passage would need a different design. In Blood the usual owned value can be discarded, and `linear` can require consumption. In plain Rattle a newly declared type is linear by default. Implementing `Drop` lets a value go out of scope. A `Copy` value can also be duplicated.

This matters when porting a queue of real tickets. Start by asking who must destroy an unused ticket. A byte count tells us how many places remain. It cannot prevent the same passenger from presenting the same ticket twice.
