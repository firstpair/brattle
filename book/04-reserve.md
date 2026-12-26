# 4. Who owes the subtraction?

The clerk has decided to take three passengers. There are five seats. Two will remain. Put the subtraction in a function whose caller has already checked that the party fits.

@@pair reserve

Both versions say that if you add the party back to the remainder, you get the original capacity. It is a more useful promise than "the result is small." We can audit a receipt with addition, independently of the code that made it.

## The same words, different times

Blood accepts the call syntax `reserve(2, 3)`. In a temporary test the VM reported `requires_violation` at execution time. If refusal is ordinary business, handle it before making that call. A stopped program is a poor substitute for "come back for the next boat."

In a proved Rattle caller, the call generates an obligation to establish `3 ≤ 2`. That proposition is false. The `requires` clause has no runtime instruction waiting to sell or refuse a seat. Running a build that skipped the proof tells you nothing about this obligation. There is no need to execute a bad call to learn what is wrong with it.

The ordinary subtraction and the assertion about its result also live in different arithmetic worlds. Blood's `n + party` operates on machine integers. Even a check can contain an addition that needs to fit. AnTT describes the equation over natural numbers. Rattle still needs a proof that the *program's* subtraction fits its result type.

@@pair test-split_or_stay

The two reservation calls probe different boundaries. An exact fit consumes the final seat. A reservation of zero is legal arithmetic and leaves 255 unchanged. Later, the public boarding operation will refuse an empty party. These rules coexist because they answer different questions.

## Reading a Blood safety report

In the `blood profile --prove .` output for the published library, find `reserve`. Two sites appear. The line numbers below belong to the package file, which also holds the other functions.

```
def brattle_ferry.reserve (ferry.blood)
PROVED  int_sub  ferry.blood:16:5
PROVED  int_add  ferry.blood:14:20
```

The first is the subtraction in the body. The second is the addition in the postcondition. The report says the compiler established arithmetic safety for these operations. It gives no theorem that a ferry must respect the order in which families arrived.

A useful review habit is to give every number a unit. Here, adding a count of people back to a count of available seats works because every passenger takes one seat. If a child can travel on a parent's lap, this is the first equation to revisit. Neither language can fix a mistaken unit just because the operands fit in a byte.
