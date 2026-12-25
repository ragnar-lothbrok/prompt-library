#!/usr/bin/env python3
"""List, print, fill and check the prompts in this repo. Standard library only."""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = ("title", "description", "tags")
START, END = "<!-- index:start -->", "<!-- index:end -->"


def load(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        raise ValueError(f"{path.name}: no header block")
    meta = dict(line.split(": ", 1) for line in match[1].splitlines() if ": " in line)
    missing = [f for f in FIELDS if not meta.get(f)]
    if missing:
        raise ValueError(f"{path.name}: missing {', '.join(missing)}")
    section = re.search(r"^## Prompt\n(.*?)(?=^## Notes\n|\Z)", match[2], re.S | re.M)
    blocks = re.findall(r"^```text\n(.*?)\n```$", section[1], re.S | re.M) if section else []
    if not blocks:
        raise ValueError(f"{path.name}: no ```text block under ## Prompt")
    names = list(dict.fromkeys(re.findall(r"\{\{(\w+)\}\}", "\n".join(blocks))))
    return {"name": path.stem, "path": path, "blocks": blocks, "vars": names, **meta}


def load_all():
    prompts = [load(p) for p in sorted((ROOT / "prompts").rglob("*.md"))]
    names = [p["name"] for p in prompts]
    repeated = {n for n in names if names.count(n) > 1}
    if repeated:
        raise ValueError(f"file names used twice: {', '.join(sorted(repeated))}")
    return prompts


def index(prompts):
    folders = {}
    for p in prompts:
        folders.setdefault(p["path"].parent.name, []).append(p)
    links = [f"[{f.capitalize()}](#{f}) ({len(items)})" for f, items in folders.items()]
    lines = [f"**{len(prompts)} prompts:** " + " · ".join(links)]
    for folder, items in folders.items():
        lines += ["", f"### {folder.capitalize()}", "", "| Prompt | What it does |", "|---|---|"]
        for p in items:
            link = p["path"].relative_to(ROOT).as_posix()
            lines.append(f"| [{p['title']}]({link}) | {p['description']} |")
    return "\n".join(lines)


def with_index(readme, prompts):
    before, rest = readme.split(START)
    return f"{before}{START}\n{index(prompts)}\n{END}{rest.split(END)[1]}"


def fill(text, values):
    return re.sub(r"\{\{(\w+)\}\}", lambda m: values.get(m[1], m[0]), text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    find = sub.add_parser("list", help="list prompts, optionally matching a word")
    find.add_argument("word", nargs="?", default="")
    get = sub.add_parser("get", help="print a prompt, filling any name=value given")
    get.add_argument("name")
    get.add_argument("values", nargs="*", metavar="name=value")
    sub.add_parser("index", help="rewrite the table in README.md")
    sub.add_parser("check", help="check every prompt and the README table")
    args = parser.parse_args()

    prompts, readme = load_all(), ROOT / "README.md"
    if args.cmd == "list":
        for p in prompts:
            if args.word.lower() in f"{p['name']} {p['title']} {p['description']} {p['tags']}".lower():
                print(f"{p['name']:<28}{p['description']}")
    elif args.cmd == "get":
        prompt = next((p for p in prompts if p["name"] == args.name), None)
        if not prompt:
            raise ValueError(f"no prompt called {args.name}; try: python3 prompts.py list")
        if any("=" not in v for v in args.values):
            raise ValueError("values must look like name=value")
        values = dict(v.split("=", 1) for v in args.values)
        unknown = [v for v in values if v not in prompt["vars"]]
        if unknown:
            raise ValueError(f"unknown: {', '.join(unknown)}. This prompt takes: {', '.join(prompt['vars']) or 'nothing'}")
        print("\n\n---\n\n".join(fill(b, values) for b in prompt["blocks"]))
        left = [v for v in prompt["vars"] if v not in values]
        if left:
            print(f"Still to fill in: {', '.join(left)}", file=sys.stderr)
    elif args.cmd == "index":
        readme.write_text(with_index(readme.read_text(encoding="utf-8"), prompts), encoding="utf-8")
    elif args.cmd == "check":
        text = readme.read_text(encoding="utf-8")
        if with_index(text, prompts) != text:
            raise ValueError("README table is out of date; run: python3 prompts.py index")
        print(f"{len(prompts)} prompts OK")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        sys.exit(f"Error: {error}")
