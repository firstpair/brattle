# A full tank

On 27 December 2026 we checked just `room`, using [the first 14 lines of Rox v0.2.1’s example](https://github.com/querygraph/rox/blob/v0.2.1/editors/vscode/example/tank.rs#L1-L14). It subtracts the level from the limit. With `<` a full tank must never cause a panic. With `<=` it may panic.

We copied the original rule’s digest from `rox check tank.rs --json` into a test fixture in the editor’s export format. No person approved a rule in these runs. Here `approved` means the digest matched that fixture. We kept it fixed and ran `rox check tank.rs --approved rox-approvals.json --json` four times.

| Change from the original | Panic allowed only when | Rule proved | Approval | Exit |
| --- | --- | --- | --- | ---: |
| None | `tank.limit < tank.level` | yes | approved | 0 |
| Read the limit into a local variable | `tank.limit < tank.level` | yes | approved | 0 |
| Weaken the rule | `tank.limit <= tank.level` | yes | changed | 1 |
| Restore the original file | `tank.limit < tank.level` | yes | approved | 0 |

With [Rox v0.2.1 set up](https://github.com/querygraph/rox/blob/v0.2.1/README.md#setup) and Docker running, run `python3 tank.py` here. The [script](tank.py) repeats the checks in a temporary directory and compares each answer with the table.
