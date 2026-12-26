# 6. The byte at the gate

A working system eventually meets a ticket reader. Ours sends one byte per party, using ASCII digits 1 through 9. The character `3` arrives as 51. A reader that sends the integer 3 is speaking a different protocol.

@@pair decode

The ranges explain the apparently awkward constants. Zero is byte 48. One is 49. Nine is 57. A colon follows at 58. The guard runs before subtraction. Try feeding this function the byte 0 and you can see why that ordering matters.

| Raw byte | On paper | Blood result | Rattle result |
|---:|:---|:---|:---|
| 3 | Control byte | `.None` | `None` |
| 48 | 0 | `.None` | `None` |
| 49 | 1 | `.Some(1)` | `Some(1)` |
| 57 | 9 | `.Some(9)` | `Some(9)` |
| 58 | Colon | `.None` | `None` |
| 255 | Outside ASCII | `.None` | `None` |

Blood can infer the enum from the return type and accept `.Some`. In the test, `Option.Some` spells out the type. Rattle brings `Some` and `None` into scope. Returning an option keeps an unreadable ticket separate from a valid number, even if we later decide to accept zero.

@@pair test-gate_bytes

## An expression with no machine instruction

Read the Rattle contract aloud. If 49 is less than or equal to the byte and the byte is less than or equal to 57, the answer is the byte minus 48, wrapped as a success. Otherwise it is absent. `leb` computes a Boolean comparison and `cond` selects a value. The contract expresses acceptance with an *and*. The program expresses rejection with an *or*. The proof connects those descriptions.

AnTT's natural subtraction stops at zero. A machine byte has its own rules. A mathematical expression for `byte - 48` can therefore make sense where the corresponding instruction in our program would owe a safety check. The guard supplies the needed bound. In Blood's report, find the `int_sub` site in `decode`. In Rattle, look for the contract as well as the absence of an outstanding subtraction goal.

## A decision about bad data

Treat `3?2` as a line with a damaged ticket. Our ordinary service honors the first party, stops at the damage and leaves two seats. Our charter desk rejects the whole invoice. Both policies will reuse this same decoder.

Suppose operations now wants a daily count of damaged tickets. Can the desk compute it by subtracting the boarded count from the queue length? Consider `332` and `3?2`. They produce the same counts. One is undamaged. A caller that kept the source can examine the first unconsumed byte. A caller that kept only the receipt has discarded the evidence.

For a protocol that accepts parties of twelve, do not simply raise the upper bound. The bytes `12` currently mean two parties. A delimiter, a length or a separate numeric field has to enter the format first. The most useful test during that migration will be a real old ticket with exactly those two bytes.
