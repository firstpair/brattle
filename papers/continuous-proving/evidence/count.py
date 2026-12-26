#!/usr/bin/env python3
"""Which languages did the people behind the first Blood projects use before? Prints totals, no names. Needs `gh`, logged in."""
import collections, json, re, subprocess
from concurrent.futures import ThreadPoolExecutor

LIST = "repos/kulterryan/awesome-blood/contents/README.md?ref=0dc0ad6137e5657ccef8171c79e49954a59255b3"
SHOWN = ["TypeScript", "JavaScript", "Python", "Rust", "Go", "Java", "Swift", "Kotlin", "Scala", "Haskell"]


def ask(parts):
    query = "query{" + " ".join(f"a{i}:{part}" for i, part in enumerate(parts)) + "}"
    # Some repositories are gone. gh then fails, and still prints the others.
    done = subprocess.run(["gh", "api", "graphql", "-f", "query=" + query], capture_output=True, text=True, timeout=120)
    return [v for v in json.loads(done.stdout)["data"].values() if v]


def ask_all(parts, at_once):
    groups = [parts[i:i + at_once] for i in range(0, len(parts), at_once)]
    with ThreadPoolExecutor(6) as pool:
        return [v for group in pool.map(ask, groups) for v in group]


text = subprocess.run(["gh", "api", "-H", "Accept: application/vnd.github.raw", LIST], capture_output=True, text=True, check=True).stdout
links = sorted({(owner, re.sub(r"\.git$", "", name)) for owner, name in re.findall(r"github\.com/([A-Za-z0-9-]+)/([A-Za-z0-9._-]+)", text)})
found = ask_all([f'repository(owner:"{o}",name:"{n}"){{createdAt isFork owner{{login __typename}}}}' for o, n in links], 40)
new = [r["owner"] for r in found if r["createdAt"] >= "2026-11-07" and not r["isFork"]]
people = sorted({o["login"] for o in new if o["__typename"] == "User"})
groups = {o["login"] for o in new if o["__typename"] != "User"}
print(f"{len(links)} links, {len(found)} read, {len(new)} made since 7 November by {len(people)} people and {len(groups)} organizations")

own = "repositories(first:60,ownerAffiliations:OWNER,isFork:false,orderBy:{field:CREATED_AT,direction:ASC}){nodes{createdAt primaryLanguage{name}}}"
used, often, counted = collections.Counter(), collections.Counter(), 0
for person in ask_all([f'user(login:"{p}"){{{own}}}' for p in people], 10):
    before = collections.Counter(r["primaryLanguage"]["name"] for r in person["repositories"]["nodes"] if r["createdAt"] < "2026-11-01" and r["primaryLanguage"])
    if before.total() < 3:
        continue
    counted += 1
    used.update(before.keys())
    often.update(language for language, n in before.items() if n >= 3)
print(f"{counted} people with three or more earlier repositories")
for language in SHOWN:
    print(f"{language:11} used {used[language]:4} ({100 * used[language] / counted:.0f}%)   three or more {often[language]:4} ({100 * often[language] / counted:.0f}%)")
