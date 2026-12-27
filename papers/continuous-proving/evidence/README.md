# Where Blood's early authors come from

Counted on 26 December 2026 with `count.py`, which reads GitHub through the `gh` command. It takes about two minutes. It prints totals and names nobody. A later run can differ by a few, since people rename and delete repositories.

1. Take every GitHub link in the README of [awesome-blood](https://github.com/kulterryan/awesome-blood/tree/0dc0ad6137e5657ccef8171c79e49954a59255b3): 1,589 repositories, of which 1,570 could be read.
2. Keep those made since 7 November 2026, when the language was announced, that aren't forks: 1,475, owned by 840 people and 107 organizations.
3. For each person, look at the first 60 repositories of their own, without forks, made before 1 November 2026, and at GitHub's main language for each.
4. Leave out the 106 people with fewer than three such repositories. That leaves 734.

| Earlier language | Used at all | Three or more repositories |
| --- | ---: | ---: |
| TypeScript | 575 (78%) | 409 (56%) |
| JavaScript | 544 (74%) | 336 (46%) |
| Python | 489 (67%) | 262 (36%) |
| Rust | 308 (42%) | 134 (18%) |
| Go | 261 (36%) | 105 (14%) |
| Java | 202 (28%) | 77 (10%) |
| Swift | 110 (15%) | 31 (4%) |
| Kotlin | 90 (12%) | 16 (2%) |
| Scala | 26 (4%) | 12 (2%) |
| Haskell | 24 (3%) | 3 (0%) |

What this can't show: work in private or in an employer's repositories, how much code each project has, whether a project is any good, and whether its author stays. The list is kept by volunteers and may miss projects or include some that have little to do with Blood.

# The function at the start

`opening/` has the same four lines twice, for Cargo and for Rattle. Tried on 26 December 2026.

```sh
cd opening/cargo && cargo run --release                          # largest usize: 77, the byte in front of the slice
RUSTFLAGS="-C overflow-checks=on" cargo run --release            # stops: attempt to add with overflow
cd ../rattle && rat prove                                        # every proof checks
```

With `if i > s.len()` in place of `if i + 1 > s.len()`, Rattle refuses it: it asks for a proof that the index fits, and there is none.
