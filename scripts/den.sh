#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
repo=$PWD
lab=$(mktemp -d)
trap 'rm -rf "$lab"' EXIT
mkdir -p "$lab/den/index"
export RAT_DEN="$lab/den"
RAT_DEN_KEY=$(rat den keygen "$lab/lab.key")
export RAT_DEN_KEY
(cd examples/rattle && rat publish --to "$lab/den")
cd "$lab"
rat den check den
rat den prove den brattle_ferry 0.1.0
rat den site den
rat den sign den --key lab.key
rat new gate --bin
cd gate
rat add brattle_ferry@=0.1.0
python3 "$repo/scripts/client.py" rattle src/main.rt
rat tree
rat audit
rat lock --check
output=$(rat run)
printf '%s\n' "$output"
test "$output" = 'line 1 2
charter false 5'
rat prove
