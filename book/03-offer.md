# 3. Offer a seat

The couple asks how many people *could* fit. With two free seats and a party of three, the answer is two. A clerk who mistakes that answer for permission to board will split a family. Give the arithmetic its own small name, `offer`, and keep it away from the seat counter.

@@pair offer

Start with the last line in each body. Both languages let an `if` produce a value. When the whole party fits, return its size. Otherwise return the number of seats. Both inputs are `u8`, unsigned integers from 0 through 255. No allocation or system service is needed.

Now walk back up the listing. Blood names the answer `n` inside `ensures`. Three conditions pin it down. It lies at or below each input, and it equals one of them. If you remove the last condition, a clerk who always says zero satisfies both remaining conditions. That would be a remarkably successful test of an empty ferry.

Rattle can use `min` in the mathematical language AnTT. Application is written with spaces, so `min free party` has two arguments. The symbol `≡` asks for equality. The compiler sees a natural number in the specification where the executable manipulates a byte. The fact that the byte has a ceiling remains available to the proof.

## What counts as success?

| Observation | Blood | Rattle through rat |
|:---|:---|:---|
| Source passes a quick check | `blood check` accepted the definition | `rat build` compiled it |
| A call with 2 and 3 returned 2 | The test and its executed conditions passed | The test passed |
| The answer is the minimum for every input | The postcondition checks each execution that reaches it | `rat prove` discharged the equality for arbitrary input |
| The call finishes | Observe runs or reason about the body | `#[total]` adds a termination and no-panic obligation |

Rattle's totality claim has boundaries. It assumes the execution conditions of its model, including no thread starvation. It cannot promise infinite stack space or a working machine. We use it for the small computational core. Printing a receipt will live elsewhere.

## An equality that tells you less than you think

Change `party <= free` to `party < free` on paper. Which test should fail? None. In the single case that chooses a different arm, both arms return the same number. A test cannot tell the two implementations apart by looking at this result. A proof of the minimum should accept both.

Now change the fallback to zero. The equality case still passes. The input `(2, 3)` exposes the problem at once. When choosing examples for a branch, ask which returned values could be different. Walking every branch with equal answers is a poor way to catch a swapped operand.

You can read the local definitions without hunting through the files.

```sh
(cd examples/blood && blood show brattle_ferry.offer)
(cd examples/rattle && rat show brattle_ferry::offer)
```

Notice the dot in one command and the double colon in the other. Blood uses a namespace. Rattle calls into a crate. The reports are especially useful once the package comes from somebody else's repository.
