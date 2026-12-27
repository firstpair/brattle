"""Time the same complete PluPlu build with each compiler in a disposable tree."""
import csv
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from time import perf_counter

REV = "5f089bbe50ff41a3846738ee872bc60dc5ccb0eb"
if len(sys.argv) != 2:
    sys.exit("build_time.py PATH_TO_PLUPLU_GIT")
tools = {name: shutil.which(name) for name in ("ftlc", "clang++")}
for compiler, path in tools.items():
    if not path:
        sys.exit(f"Put {compiler} on PATH.")
    subprocess.run([path, "--version"], stdout=sys.stderr, check=True)

rows = csv.writer(sys.stdout, lineterminator="\n")
rows.writerow(["round", "compiler", "seconds"])
with tempfile.TemporaryDirectory() as temp:
    archive = subprocess.check_output(["git", "-C", sys.argv[1], "archive", REV])
    subprocess.run(["tar", "-xf", "-"], cwd=temp, input=archive, check=True)
    for i in range(5):
        for compiler in (list(tools) if i % 2 == 0 else list(reversed(tools))):
            exe = Path(temp) / "pluplu"
            exe.unlink(missing_ok=True)
            start = perf_counter()
            subprocess.run(["make", "-s", "pluplu", f"FTLC={tools[compiler]}"],
                           cwd=temp, stdout=sys.stderr, check=True)
            elapsed = perf_counter() - start
            if not exe.is_file():
                sys.exit("Missing output")
            if i:  # Exclude one warmup per compiler.
                rows.writerow([i, compiler, f"{elapsed:.6f}"])
                sys.stdout.flush()
