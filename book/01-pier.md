# 1. Two empty seats

![A jeep bearing the Rattle and Blood emblems crosses from the desert to the mountains.](cover/headboard.png){#ferry-banner width=100%}

Five seats are left on the last ferry. A family of three steps aboard. The next family has three people too. Behind them, a couple can see two empty seats through the window.

Do you wave the couple through?

The captain says no. The line stops at the first party that cannot board together. The ferry leaves with two seats empty. Tomorrow a different captain might make a different choice. Today's program has to get this one right.

Now picture the same eight people on a single charter invoice. The clerk enters the three groups in order. The second group fails to fit. The charter desk must return *all five* seats to inventory, including the first three. The two clerks have the same input, the same arithmetic and different obligations.

## Two lines from the pier

Here is the entire output of the client we will build in both languages.

```
line 1 2
charter false 5
```

Read the first line as one **party** boarded and two **seats** left. Read the second as a refused sale and five seats still available. A surprising number of plausible implementations print `charter false 2`. The customer sees the right answer. The next customer discovers the bug.

We will pass the queue as the three bytes `332`. Each digit stands for one party. The order is part of the data. Try exchanging the second and third digits before looking at the table.

| Queue | Capacity | Parties aboard | Seats left | Whole charter |
|:---|---:|---:|---:|:---|
| `332` | 5 | 1 | 2 | Refused, 5 left |
| `323` | 5 | 2 | 0 | Refused, 5 left |
| `32` | 5 | 2 | 0 | Sold, 0 left |
| `3?2` | 5 | 1 | 2 | Refused, 5 left |
| Empty | 5 | 0 | 5 | Sold, 5 left |

The last row is a decision. An empty order asks for nothing. Every party in it fits. If an empty invoice should be illegal at your counter, reject it before calling this library. That distinction will matter when we write the proof.

## Two ways to read the book

If you want the answer running on your machine, start with the next chapter. If you already write systems software, turn to the chapter on the refund, predict which check catches the mistake, then come back to the loop that makes the prediction possible.

We will use six functions. `offer` answers the couple's question about spare capacity. `reserve` subtracts a known quantity. `board` changes one seat count. `decode` draws the boundary around valid tickets. `load` walks the line. `charter` decides when to make the result permanent. The package called `brattle_ferry` contains all six, their tests and a client in its README, in each language.

Blood and Rattle both let us write a promise alongside a function. Read a Blood promise as a condition the program checks, and a Rattle promise as a statement for a proof checker. We will also watch Blood prove particular safety checks in advance and Rattle run ordinary tests. Those two observations keep the comparison honest.

This is a field guide for the two languages on 26 December 2026. The examples are small enough to audit. There is no concurrency, distributed transaction, passenger database or emergency policy hiding behind the word "sale." The only state we change is one byte in one caller.
