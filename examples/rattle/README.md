# brattle_ferry for Rattle

Six worked examples from [Blood and Rattle, Side by Side](https://github.com/firstpair/brattle).
Apache-2.0. No external dependencies or IO in the library.

* `offer` permits splitting a party. `reserve` requires a party that fits.
* `board` changes the caller's free seats on success only. A party must be positive.
* `decode` accepts one ASCII digit from 1 to 9. A queue has one byte per party.
* `load` takes the longest admissible prefix, returning (parties boarded, seats left).
* `charter` sells the whole queue or leaves the caller's seats untouched. An empty order succeeds.

Read the queue model in specs/Lib.antt. Run `rat test --prove` and `rat prove`.
With Rattle Foundation preview 3, use the book repository's Rattle.json or the den's Foundation index and run `cargo rattle prove`.
In a client with this dependency, use this as src/main.rt.

```rattle
#[unconfined]
fn main() {
    let (count, left) = brattle_ferry::load(b"332", 5);
    let mut free = 5;
    let sold = brattle_ferry::charter(&mut free, b"332");
    println!("line {} {}", count, left);
    println!("charter {} {}", sold, free);
}
```
