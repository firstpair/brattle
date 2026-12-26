#!/bin/bash
# Each mode may run on its own host. The two Rattle tools use the same sources.
set -eu
cd "$(dirname "$0")/.."
repo=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
expected='line 1 2
charter false 5'
report() {
  printf '%s\n' "$1"
  test "$1" = "$expected" || { echo "unexpected client output" >&2; exit 1; }
}
case "${1:-all}" in
  blood)
    cd examples/blood
    blood --version
    blood check
    blood test --engine native
    blood test --engine vm
    blood profile --prove .
    cp -R . "$tmp/brattle_ferry"
    cd "$tmp"
    blood new pier
    echo 'Workspace { members: ["pier", "brattle_ferry"] }' > workspace.blood
    cd pier
    blood pkg add ../brattle_ferry
    python3 "$repo/scripts/client.py" blood main.blood
    blood build -o ./receipt
    output=$(./receipt)
    report "$output";;
  rat|foundation)
    mkdir "$tmp/brattle_ferry"
    cp -R examples/rattle/{src,specs,proofs,Rattle.json,rat.toml,rat.lock,LICENSE,README.md} "$tmp/brattle_ferry/"
    cd "$tmp/brattle_ferry"
    if [ "$1" = rat ]; then
      rat --version
      rat lock --check
      rat test --prove
      rat prove
      cd ..
      rat new pier --bin
      cd pier
      rat add brattle_ferry --path ../brattle_ferry
      python3 "$repo/scripts/replay.py" src/main.rt
      output=$(rat run)
      report "$output"
      rat prove
    else
      cargo rattle --version
      cargo rattle prove --no-cache -j 2
      cd ..
      cargo rattle new --no-agents pier
      cd pier
      cargo rattle add --path ../brattle_ferry
      python3 - <<'PY'
import json
from pathlib import Path
p=Path("Rattle.json")
data=json.loads(p.read_text())
deps=data["crates"]["pier"]["deps"]
if "brattle_ferry" not in deps:
    deps.append("brattle_ferry")
p.write_text(json.dumps(data,indent=2)+"\n")
PY
      python3 "$repo/scripts/replay.py" src/main.rt
      output=$(cargo rattle run)
      report "$output"
      cargo rattle prove --no-cache -j 2
      output=$(target/prove/bin/pier)
      report "$output"
    fi;;
  all) for mode in blood rat foundation; do "$repo/scripts/check.sh" "$mode"; done;;
  *) echo 'usage: scripts/check.sh [blood|rat|foundation|all]' >&2; exit 2;;
esac
