# 7. Stop at the first refusal

There is room for a quiet mistake here. Software that counts only the number of seats filled will reward a clerk for skipping a family. Our receipt reports two quantities, the number of groups served from the front and the seats left. The first quantity is also the offset of the next byte.

@@pair load

## Walking the counter

Read the bodies from the bottom up. The only way to increase `i` is to have decoded the ticket and completed the sale. Both exits preserve the position. The code never needs to decrement the cursor to rediscover the party that was refused.

| Before the attempt | Byte | Decision | After the attempt |
|:---|:---|:---|:---|
| `i = 0`, five free | `3` | Valid and fits | `i = 1`, two free |
| `i = 1`, two free | `3` | Valid, too large | `i = 1`, two free |
| `i = 2` | `2` | Never reached | No change |

The queue parameter in Blood is a borrowed byte slice. A string can supply it directly. The Rattle parameter `&[u8]` also borrows the data. Use a byte string such as `b"332"`. Counting bytes is exactly what the wire format calls for here. For a line of people's names, it would be a different choice.

Blood uses `u64` for our cursor and Rattle uses `usize`, the target's indexing type. Look at the first line of `src/lib.rt`. We selected `x86_64-linux`. That target choice is part of the result we report. It should travel with a port of these proofs.

## Two true statements that let a bad clerk through

The count cannot exceed the length of the input. The remaining seats cannot exceed capacity. Blood checks both conditions on return. Rattle proves both conditions for the loop. Imagine replacing the entire body with an immediate return of `(0, capacity)`. Both bounds survive.

Blood has another line of defense. The following test knows what a successful sale looks like. The Rattle test runs the same examples.

@@pair test-no_queue_jumping

The important input here is `32`. Three other cases either stop early or start empty. If all we ever tested were refusals, a clerk who quit early might look very efficient.

Rattle's `exact` clause adds something else. It says that the pair equals the result of a mathematical function called `manifest` on the *entire original line*. A constant answer must agree with that function even on inputs absent from the tests.

## The mathematics of a waiting line

The complete definition lives in `specs/Lib.antt`.

@@file examples/rattle/specs/Lib.antt

The first two arguments are the number of parties already through and the seats currently free. The last argument is a list of bytes still waiting. Each clause removes a layer of that list. `[]` is empty. `b ∷ rest` has a first byte and a tail. `ℕ × ℕ` is one ordered pair of natural numbers.

Follow the recursive call for `332`. The notation below uses short digit strings for lists of their ASCII bytes.

```
manifest 0 5 "332"
    = manifest 1 2 "32"
    = (1, 2)
```

In the second state the first pending byte still represents three people. Its size fails the final comparison against two, and the definition selects the existing pair. There is no recursive call on the tail in that branch. That missing step is the captain's rule.

The model has no mutable reference and no indexing operation. The executable has both. Agreement between them can rule out an off-by-one error in the cursor. They do still share the assumption about ASCII. A reader sending binary party sizes can defeat both at once.
