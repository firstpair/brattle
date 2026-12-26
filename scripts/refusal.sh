#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
case "$1" in
  blood) cp examples/blood/*.blood "$tmp";;
  rat|foundation) cp -R examples/rattle/{src,proofs,specs,rat.toml,Rattle.json} "$tmp";;
  *) echo 'usage: scripts/refusal.sh blood|rat|foundation' >&2; exit 2;;
esac
cd "$tmp"
python3 - <<'PY'
from pathlib import Path
b=Path('ferry.blood').exists()
p=Path('ferry.blood' if b else 'src/lib.rt')
needle='    if count != queue.len()'
s=p.read_text()
assert s.count(needle)==1
p.write_text(s.replace(needle,('    free = left' if b else '    *free = left;')+'\n'+needle))
PY
expect_failure() {
  pattern=$1
  shift
  if "$@" > result.log 2>&1; then echo "Unexpected success" >&2; exit 1; fi
  grep -F "$pattern" result.log || { cat result.log >&2; exit 1; }
}
goal=returns-then-count-len-clause-intact
case "$1" in
  blood) blood check; for engine in native vm; do
    expect_failure '2 != 5' blood test -k charter --engine "$engine"
  done;;
  rat) expect_failure "$goal" rat prove;;
  foundation) expect_failure "$goal" cargo rattle prove -j 2;;
esac
