"""Recompute the tables in Continuous Proving II from the archived observations."""
from collections import Counter
import csv
from pathlib import Path
from statistics import median


def read(name):
    with Path(__file__).with_name(name + ".csv").open() as f:
        return list(csv.DictReader(f))


def check(condition, message):
    if not condition:
        raise ValueError(message)


def replay():
    runs = read("replay")
    check(len(runs) == len({r["file"] for r in runs}) == 190, "Unexpected replay inventory")
    check(all(r["expected"] == r["lean"] for r in runs), "Stock Lean disagreed")
    print("False acceptances with all five definitions, none, and one at a time on pair 1")
    for name in ("leanox", "blean", "orleans", "orleans_6dd2fb5", "5f089bb", "e61f5d0",
                 "f3b352e", "300d6f8", "fd9ab82"):
        check(all(r[name] in ("0", "1") for r in runs), f"{name} did not decide every file")
        check(all(r[name] == "0" for r in runs if r["expected"] == "0"), f"{name} refused a good file")
        totals = []
        for variant in ("all", "none", "only1", "only2", "only3", "only4", "only5"):
            bad = [r for r in runs if r["file"].endswith(f"-bad-{variant}.ndjson")]
            check(len(bad) == (1 if variant.startswith("only") else 45), variant)
            totals.append(sum(r[name] == "0" for r in bad))
        print(name, *totals)
        check(totals == ([40, 4, 1, 0, 0, 0, 0] if name == "300d6f8" else [0]*7), name)


def arena():
    data = read("arena")
    public = ("leanox", "blean", "orleans")
    submissions = ("ced652e", "5f089bb")
    check(len(data) == len({r["test"] for r in data}) == 514, "Expected 514 Arena tests")
    check(all(bool(r["ced652e_status"]) == bool(r["5f089bb_status"]) for r in data), "PR sets differ")
    common = [r for r in data if r["5f089bb_status"]]
    check(len(common) == 505, "Missing PR observations")
    mathlib, = [r for r in data if r["test"] == "mathlib"]
    print("\nEntry, right, declined, Mathlib seconds and billions of instructions")
    for name in public + submissions:
        scored = [r for r in (data if name in public else common) if r["expected"] != "either"]
        counts = Counter(r[name + "_status"] for r in scored)
        right = sum(r[name + "_status"] == r["expected"] + "ed" for r in scored)
        check(right + counts["declined"] == len(scored), f"Unexpected verdict for {name}")
        print(name, right, counts["declined"], end=" ")
        if name in public:
            print("%.2f %.0f" % (float(mathlib[name + "_seconds"]), int(mathlib[name + "_instructions"]) / 1e9))
        else:
            print("PR only")
    perf = [r for r in common if r["test"].startswith("perf/")]
    check(Counter(r["expected"] for r in perf) == {"accept": 45, "reject": 8}, "Performance set changed")
    for label, rows in (("All 53", perf), ("Shared 52", [r for r in perf if r["orleans_status"] != "declined"])):
        print(f"\n{label}, seconds to accept, reject and decide all")
        for name in public + submissions:
            if any(r[name + "_status"] == "declined" for r in rows):
                print(name, "incomplete")
                continue
            times = [sum(float(r[name + "_seconds"]) for r in rows if r["expected"] == result)
                     for result in ("accept", "reject")]
            print(name, *(f"{v:.2f}" for v in times + [sum(times)]))


def morning():
    evening = {r["test"]: r for r in read("arena")}
    data = read("arena-morning")
    names = ("leanox", "blean", "orleans", "pluplu")
    check(len(data) == len({r["test"] for r in data}) == 514, "Expected 514 Arena tests")
    check(all(r["test_hash"] == evening[r["test"]]["test_hash"] for r in data), "A test changed overnight")
    # The board reuses a run while neither the checker nor the test changes.
    check(all(r[n + k] == evening[r["test"]][n + k] for r in data for n in ("leanox", "blean")
              for k in ("_status", "_seconds", "_instructions")), "LeanOx or BLean ran again")
    mathlib, = [r for r in data if r["test"] == "mathlib"]
    print("\nThe next morning: entry, right, declined, Mathlib seconds and billions of instructions")
    scored = [r for r in data if r["expected"] != "either"]
    for name in names:
        right = sum(r[name + "_status"] == r["expected"] + "ed" for r in scored)
        declined = sum(r[name + "_status"] == "declined" for r in scored)
        check(len(scored) == 502 and right + declined == 502, f"Unexpected verdict for {name}")
        print(name, right, declined, "%.2f %.0f" % (float(mathlib[name + "_seconds"]), int(mathlib[name + "_instructions"]) / 1e9))
    # The 52 performance files that all four decided on the evening before.
    shared = [r for r in data if r["test"].startswith("perf/") and evening[r["test"]]["5f089bb_status"]
              and evening[r["test"]]["orleans_status"] != "declined"]
    check(len(shared) == 52 and all(r[n + "_status"] == r["expected"] + "ed" for r in shared for n in names), "Shared set changed")
    print("\nThe same 52: seconds and billions of instructions to accept, then to reject")
    for name in names:
        print(name, *("%.2f %.1f" % (sum(float(r[name + "_seconds"]) for r in shared if r["expected"] == result),
                                     sum(int(r[name + "_instructions"]) for r in shared if r["expected"] == result) / 1e9)
                      for result in ("accept", "reject")))
    for name, was in (("orleans", "orleans"), ("pluplu", "5f089bb")):
        print(name, "the evening before", *("%.1f" % (sum(int(evening[r["test"]][was + "_instructions"]) for r in shared
              if r["expected"] == result) / 1e9) for result in ("accept", "reject")))


def later():
    before = {r["test"]: r for r in read("arena-morning")}
    data = read("arena-later")
    check(len(data) == 514 and all(r["test_hash"] == before[r["test"]]["test_hash"] for r in data), "A test changed")
    check(all(r[n + "_status"] == before[r["test"]][n + "_status"] for r in data for n in ("orleans", "pluplu")), "A verdict changed")
    mathlib, = [r for r in data if r["test"] == "mathlib"]
    evening = {r["test"]: r for r in read("arena")}
    bad = [r for r in data if r["test"].startswith("perf/") and r["expected"] == "reject" and evening[r["test"]]["5f089bb_status"]]
    check(len(bad) == 8, "Expected eight bad performance files")
    print("\nLater that morning: Mathlib seconds, idle share, billions of instructions, and those for the eight bad files")
    for name in ("orleans", "pluplu"):
        seconds = float(mathlib[name + "_seconds"])
        print(name, "%.2f %.2f %.0f %.1f" % (seconds, 1 - float(mathlib[name + "_cpu_seconds"]) / 8 / seconds,
              int(mathlib[name + "_instructions"]) / 1e9, sum(int(r[name + "_instructions"]) for r in bad) / 1e9))


if __name__ == "__main__":
    replay()
    arena()
    morning()
    later()
    print("\nBuild medians in seconds")
    for compiler in ("ftlc", "clang++"):
        samples = [float(r["seconds"]) for r in read("build") if r["compiler"] == compiler]
        check(len(samples) == 4, compiler)
        print(compiler, round(median(samples), 2))
    print("\nMixed comparison, medians in millions of instructions")
    for variant in ("base", "cap", "scoped"):
        samples = [int(r["instructions"]) for r in read("mixed") if r["variant"] == variant]
        check(len(samples) == 3, variant)
        print(variant, round(median(samples) / 1e6, 1))
