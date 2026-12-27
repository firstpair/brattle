"""Repeat the four room checks from tank.md with Rox v0.2.1."""
import hashlib
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

# querygraph/rox v0.2.1, editors/vscode/example/tank.rs, lines 1–14.
ORIGINAL = b'''//! Click **Verify** above a function, or choose "Rox: Verify Every Function in This File". This copy is yours to change.

pub struct Tank {
    pub level: u32,
    pub limit: u32,
}

/// Rox reads the rule in the comment and holds the code to it. Read it, and then choose "Approve this rule".
/// Then change `<` to `<=`, and verify again.
//@ panics only when tank.limit < tank.level
pub fn room(tank: &Tank) -> u32 {
    tank.limit - tank.level
}

'''
BODY = ORIGINAL.replace(b"tank.limit - tank.level", b"let limit = tank.limit; limit - tank.level")
WEAK = ORIGINAL.replace(b"limit < tank", b"limit <= tank")


def check(folder, source, *options):
    (folder / "tank.rs").write_bytes(source)
    run = subprocess.run(["rox", "check", "tank.rs", *options, "--json"],
                         cwd=folder, stdout=subprocess.PIPE)
    report = json.loads(run.stdout)
    if report["format"] != "rox-check-1" or report["sources"]["tank.rs"] != hashlib.sha256(source).hexdigest():
        raise SystemExit("Expected a Rox report for this exact tank.rs")
    return run.returncode, report


def replay(folder):
    # A test fixture stands in for an export of a person's approvals.
    code, start = check(folder, ORIGINAL)
    if code != 0:
        raise SystemExit(f"Initial check exited with {code}")
    function, = start["functions"]
    fixture = {"format": "approved-rules-1", "tool": "rox", "rules": [
        {"file": function["file"], "function": function["name"], "digest": function["promise"]["digest"]}
    ]}
    (folder / "rox-approvals.json").write_text(json.dumps(fixture))
    for case, source, op, standing, expected in [
        ("base", ORIGINAL, "<", "approved", 0),
        ("body", BODY, "<", "approved", 0),
        ("weak", WEAK, "<=", "changed", 1),
        ("restored", ORIGINAL, "<", "approved", 0),
    ]:
        code, report = check(folder, source, "--approved", "rox-approvals.json")
        function, = report["functions"]
        rule, = function["rules"]
        approval, = report["approvals"]
        actual = (code, rule["text"], rule["proved"], approval)
        print(case, *actual)
        if actual != (expected, f"panics only when tank.limit {op} tank.level", "yes",
                      {"file": "tank.rs", "function": "room", "standing": standing}):
            raise SystemExit(f"Unexpected result for {case}")


if __name__ == "__main__":
    with TemporaryDirectory() as lab:
        replay(Path(lab))
