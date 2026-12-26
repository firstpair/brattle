#!/usr/bin/env python3
"""The papers in this folder.

  paper.py new NAME "Title" "Subtitle"   start a paper
  paper.py art NAME HEADBOARD [COVER]    give it a headboard, and a cover, or make the cover from the headboard
  paper.py cover NAME                    make the cover again, for example after a new title
  paper.py check [NAME...]               check the text, the sources and the settings
  paper.py build NAME                    check it, and build the PDF, the EPUB and the web pages with First Pair's tools
"""
import json, re, shutil, subprocess, sys
from pathlib import Path

here = Path(__file__).resolve().parent
press = here.parents[1] / "firstpair/publishing/scripts/build-library-book.sh"


def papers():
    return sorted(p.parent.name for p in here.glob("*/paper.md"))


def meta(name):
    lines = (here / name / "metadata.yaml").read_text().splitlines()
    return dict(line.split(": ", 1) for line in lines if ": " in line)


def new(name, title, subtitle):
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        sys.exit("A name has small letters, digits and hyphens")
    to, like = here / name, here / "continuous-proving"
    to.mkdir()
    (to / "art").mkdir()
    (to / "paper.md").write_text("# Executive summary\n\nTODO\n\n# Sources\n\n1. TODO\n")
    old = meta(like.name)
    text = {**old, "title": title, "subtitle": subtitle, "title_stem": name, "author": "Alexy Khrabrov", "date": "TODO", "description": "TODO"}
    (to / "metadata.yaml").write_text("".join(f"{k}: {v}\n" for k, v in text.items() if not k.startswith("headboard")))
    config = json.loads((like / "book.build.json").read_text())
    config.pop("headboardImage", None)
    config |= {"stem": name, "version": {"source": "literal", "value": "0.1.0"}}
    (to / "book.build.json").write_text(json.dumps(config, indent=2) + "\n")
    (to / "FIRSTPAIR.md").write_text((like / "FIRSTPAIR.md").read_text().split("## Published")[0].replace(like.name, name).replace(old["title"], title).replace(old["subtitle"], subtitle).replace(old["description"], "TODO"))
    cover(name)
    print(f"Write papers/{name}/paper.md, fill in each TODO, and add the paper to papers/README.md")


def cover(name):
    picture = "art/headboard.png" if (here / name / "art/headboard.png").exists() else ""
    subprocess.run(["typst", "compile", "--root", here, "--ppi", "200", "--input", f"paper={name}", "--input", f"art={picture}",
                    here / "house/cover.typ", here / name / "art/cover.png"], check=True)


def art(name, picture, front=None):
    shutil.copyfile(picture, here / name / "art/headboard.png")
    path = here / name / "metadata.yaml"
    kept = [line for line in path.read_text().splitlines() if not line.startswith("headboard")]
    path.write_text("\n".join([*kept, "headboard_image: art/headboard.png", "headboard_layout: banner"]) + "\n")
    path = here / name / "book.build.json"
    config = json.loads(path.read_text())
    path.write_text(json.dumps(config | {"headboardImage": "art/headboard.png"}, indent=2) + "\n")
    shutil.copyfile(front, here / name / "art/cover.png") if front else cover(name)


def check(name):
    bad, text = [], (here / name / "paper.md").read_text()
    body, _, end = text.partition("\n# Sources")
    listed = [int(n) for n in re.findall(r"(?m)^(\d+)\. ", end)]
    prose = re.sub(r"(?ms)^```.*?^```", "", body)
    used = {int(n) for group in re.findall(r"\[(\d+(?:, \d+)*)\]", prose) for n in group.split(", ")}
    if listed != list(range(1, len(listed) + 1)):
        bad.append("the sources aren't numbered 1, 2, 3")
    bad += [f"[{n}] isn't among the sources" for n in sorted(used - set(listed))]
    bad += [f"source {n} is never used" for n in sorted(set(listed) - used)]
    for file in ("paper.md", "metadata.yaml", "FIRSTPAIR.md"):
        if "TODO" in (here / name / file).read_text():
            bad.append(f"{file} has a TODO")
    about, contract = meta(name), (here / name / "FIRSTPAIR.md").read_text()
    config = json.loads((here / name / "book.build.json").read_text())
    if f"slug: {name}\n" not in contract or config["stem"] != name or about["title_stem"] != name:
        bad.append("the name differs between the folder, metadata.yaml, book.build.json and FIRSTPAIR.md")
    if about["title"] not in contract or about["description"] not in contract:
        bad.append("FIRSTPAIR.md has another title or description than metadata.yaml")
    if f"({name}/paper.md)" not in (here / "README.md").read_text():
        bad.append("README.md doesn't list it")
    if not (here / name / "art/cover.png").exists():
        bad.append("it has no cover")
    print(f"{name}: {len(body.split())} words, {len(listed)} sources" + "".join(f"\n  NO: {b}" for b in bad))
    return not bad


def build(name):
    if not check(name):
        sys.exit(1)
    subprocess.run([press, "--repo-root", here / name], check=True)


match sys.argv[1:]:
    case ["new", name, title, subtitle]:
        new(name, title, subtitle)
    case ["art", name, picture, *front] if len(front) < 2:
        art(name, picture, *front)
    case ["cover", name]:
        cover(name)
    case ["check", *names]:
        sys.exit(not all([check(n) for n in names or papers()]))
    case ["build", name]:
        build(name)
    case _:
        sys.exit(__doc__)
