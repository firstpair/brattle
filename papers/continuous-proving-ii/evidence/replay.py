"""Replay PluPlu's 45 pairs, then vary only the preceding definitions."""
import csv
import hashlib
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys

GENERATOR = "3b72a84509ab578221e68c085b075710fb61b1fb224aa3cb355e425725661a37"


def histories(data, first):
    # The first five definitions prepare values that test may reuse. Keep
    # every name, expression, axiom and the final definition byte for byte.
    lines = data.splitlines(keepends=True)
    defs = [i for i, line in enumerate(lines) if "def" in json.loads(line)]
    assert len(defs) == 6
    warm = defs[:-1]
    yield "all", data
    yield "none", b"".join(line for i, line in enumerate(lines) if i not in warm)
    if first:
        for n, keep in enumerate(warm, 1):
            yield f"only{n}", b"".join(line for i, line in enumerate(lines)
                                       if i not in warm or i == keep)


def generate(directory, source):
    if hashlib.sha256(source.read_bytes()).hexdigest() != GENERATOR:
        sys.exit("Use tests/left_out.py from firstpair/pluplu at fd9ab82.")
    gen = runpy.run_path(str(source))
    directory.mkdir(exist_ok=False)
    with (directory / "cases.csv").open("w", newline="") as out:
        rows = csv.writer(out, lineterminator="\n")
        rows.writerow(["file", "case", "expected", "sha256"])
        for good in (True, False):
            for i, case in enumerate(gen["cases"](good), 1):
                original = gen["export"](*case).encode()
                for history, data in histories(original, i == 1):
                    name = f"{i:02d}-{'good' if good else 'bad'}-{history}.ndjson"
                    (directory / name).write_bytes(data)
                    rows.writerow([name, case[0], 0 if good else 1, hashlib.sha256(data).hexdigest()])


def run(directory, command):
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(("PLU_", "BLEAN_", "LEANOX_", "ORLEANS_"))}
    rows = csv.writer(sys.stdout, lineterminator="\n")
    rows.writerow(["file", "expected", "actual"])
    failed = 0
    with (directory / "cases.csv").open() as inp:
        for case in csv.DictReader(inp):
            path = directory / case["file"]
            if hashlib.sha256(path.read_bytes()).hexdigest() != case["sha256"]:
                sys.exit(f"Changed export: {path}")
            args = [str(path) if arg == "{}" else arg for arg in command]
            result = subprocess.run(args, capture_output=True, env=env, timeout=60)
            rows.writerow([path.name, case["expected"], result.returncode])
            if result.returncode != int(case["expected"]):
                failed += 1
                print(path.name, case["case"], "exit", result.returncode, file=sys.stderr)
    print(f"{failed} unexpected verdicts", file=sys.stderr)
    sys.exit(int(failed != 0))


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "generate":
        generate(Path(sys.argv[2]), Path(sys.argv[3]))
    elif len(sys.argv) >= 5 and sys.argv[1] == "run" and "{}" in sys.argv[3:]:
        run(Path(sys.argv[2]), sys.argv[3:])
    else:
        sys.exit("replay.py generate DIR left_out.py | replay.py run DIR COMMAND ... {} ...")
