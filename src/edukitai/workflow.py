"""Workspace operations. Also installed as .edukitai/scripts/workflow.py."""

import json
import re
from pathlib import Path

BASE = Path(".edukitai")
PRIVATE = BASE / "private"
ACTIVE = PRIVATE / "active"
EMPTY = '{"lessons": {}, "attempts": []}\n'


def safe(path):
    if path.resolve() != path.absolute():
        raise ValueError(f"Unsafe path {path}")
    return path


def slug(name):
    if not re.fullmatch("[a-z0-9][a-z0-9_-]{0,79}", name):
        raise ValueError(
            "Use a lowercase ID with letters, digits, hyphens or underscores"
        )
    return name


def course():
    name = (
        slug(safe(ACTIVE).read_text().strip()) if safe(ACTIVE).exists() else "default"
    )
    return name, safe(PRIVATE if name == "default" else PRIVATE / "courses" / name)


def write(path, content, replace=False):
    safe(path).parent.mkdir(parents=True, exist_ok=True)
    if replace:
        temp = safe(path.with_suffix(path.suffix + ".new"))
        write(temp, content)
        temp.replace(path)
    else:
        with path.open("x", encoding="utf8") as stream:
            stream.write(content)


def template(kind):
    name = slug(kind) + "-template.md"
    for directory in ("overrides", "templates"):
        path = safe(BASE / directory / name)
        if path.exists():
            return path.read_text(encoding="utf8")
    raise ValueError(f"Missing template {name}")


def register(commands):
    commands.add_parser("course", help="Create or select a course").add_argument(
        "id", nargs="?"
    )
    doc = commands.add_parser("draft", help="Create or reopen a private document")
    doc.add_argument("kind")
    doc.add_argument("id", nargs="?")
    doc.add_argument("--title")
    track = commands.add_parser("record")
    track.add_argument("lesson")
    track.add_argument("event", choices=["planned", "active", "done", "pass", "fail"])
    track.add_argument("--feedback")
    commands.add_parser("validate").add_argument("kind")
    commands.add_parser("template").add_argument("kind")


def run(args):
    if not safe(PRIVATE / "progress.json").is_file():
        raise ValueError("Run edukitai init --here")
    if args.command == "course" and args.id:
        name = slug(args.id)
        path = PRIVATE / "courses" / name / "progress.json"
        if name != "default" and not safe(path).exists():
            write(path, EMPTY)
        write(ACTIVE, name, True)
    name, folder = course()
    if args.command == "course":
        print(name, folder, f"site/{name}")
    elif args.command == "template":
        print(template(args.kind))
    elif args.command == "draft":
        kind = slug(args.kind)
        if (
            kind
            not in "profile goal roadmap design architecture tasks checklist progress deployment".split()
            and not args.id
        ):
            raise ValueError("Supply a stable document ID")
        if kind == "profile" and args.id:
            raise ValueError("Profile is shared")
        key = slug(args.id) if args.id else kind
        path = safe(
            (PRIVATE if kind == "profile" else folder)
            / (Path(kind) / (key + ".md") if args.id else Path(kind + ".md"))
        )
        content = template(kind).replace("{{title}}", args.title or key)
        if not path.exists():
            write(path, content)
        print(path)
    elif args.command == "validate":
        kind = slug(args.kind)
        base = PRIVATE if kind == "profile" else folder
        paths = [base / (kind + ".md"), *safe(base / kind).glob("*.md")]
        docs = [safe(p) for p in paths if p.is_file()]
        if not docs:
            raise ValueError("No matching documents")
        for path in docs:
            text = path.read_text(encoding="utf8")
            visible = re.sub(r"<!--.*?-->", "", text, flags=re.S)
            if (
                "{{fill}}" in visible
                or "{{title}}" in visible
                or "[NEEDS CLARIFICATION" in visible
                or not visible.strip()
                or re.search(r"^## [^\n]+\n\s*(?=^## |\Z)", visible, re.M)
            ):
                raise ValueError(f"Incomplete document {path}")
        print("Validated", len(docs))
    elif args.command == "record":
        path = safe(folder / "progress.json")
        data = json.loads(path.read_text(encoding="utf8"))
        key = slug(args.lesson)
        if args.event in ("pass", "fail"):
            if key not in data["lessons"] or not (args.feedback or "").strip():
                raise ValueError("Supply a registered lesson and --feedback")
            data["attempts"].append(
                dict(lesson=key, passed=args.event == "pass", feedback=args.feedback)
            )
        else:
            states = ["planned", "active", "done"]
            if states.index(args.event) >= states.index(
                data["lessons"].get(key, "planned")
            ):
                data["lessons"][key] = args.event
        write(path, json.dumps(data, indent=2) + "\n", True)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    register(parser.add_subparsers(dest="command", required=True))
    run(parser.parse_args())
