# brattle_ferry for Blood

Six worked examples from [Blood and Rattle, Side by Side](https://github.com/firstpair/brattle).
Blood 0.0.24. Apache-2.0. No dependencies or host capabilities.

* `offer` permits splitting a party. `reserve` requires a party that fits.
* `board` changes the caller's free seats on success only. A party must be positive.
* `decode` accepts one ASCII digit from 1 to 9. A queue has one byte per party.
* `load` takes the longest admissible prefix, returning (parties boarded, seats left).
* `charter` sells the whole queue or leaves the caller's seats untouched. An empty order succeeds.

Run `blood check`, `blood test --engine native`, `blood test --engine vm` and `blood profile --prove .`.
In a client with this dependency, use the following as main.blood in a package named pier.

```blood
namespace pier
pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let (count, left) = brattle_ferry.load("332", 5)
    let free: u8 = 5
    let sold = brattle_ferry.charter(mut free, "332")
    std.sys.Stdio.write_out("line $count $left\ncharter $sold $free\n")?
}
```
