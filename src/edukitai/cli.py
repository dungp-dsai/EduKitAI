import argparse
import json
import shutil
from importlib.metadata import version
from pathlib import Path

SKILL = Path(__file__).with_name("skill")
COMMANDS = "init goal clarify roadmap design build publish learn practice assess progress".split()
PRIVATE = Path(".edukitai/private")
DEST = Path(".agents/skills/edukitai")


def workspace_files():
    yield DEST / "SKILL.md", (SKILL / "SKILL.md").read_text(encoding="utf8")
    for cmd in COMMANDS:
        name = Path("commands") / f"{cmd}.md"
        yield DEST / name, (SKILL / name).read_text(encoding="utf8")
    yield PRIVATE / "profile.md", "# Learner\n\n## Background\n\n## Preferences\n"
    yield PRIVATE / "progress.json", '{"lessons": {}, "attempts": []}\n'
    yield PRIVATE / "goal.md", "# Goal\n\n## Outcomes\n\n## Success criteria\n"
    yield PRIVATE / "roadmap.md", "# Roadmap\n\n## Milestones\n"
    yield (
        PRIVATE / "design.md",
        "# Design\n\n## Audience\n\n## Layout and interactions\n",
    )


def initialize(root):
    files = dict(workspace_files())
    ignore = root / ".gitignore"
    for path in [ignore, *(root / key for key in files)]:
        if path.resolve() != path or (path.exists() and not path.is_file()):
            raise ValueError(f"Unsafe destination: {path}")
    root.mkdir(parents=True, exist_ok=True)
    rule = "/.edukitai/private/"
    if (
        not ignore.exists()
        or rule not in ignore.read_text(encoding="utf8").splitlines()
    ):
        with ignore.open("a", encoding="utf8") as stream:
            stream.write(f"\n{rule}\n")
    for key, contents in files.items():
        path = root / key
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            with path.open("x", encoding="utf8") as stream:
                stream.write(contents)
    print(f"Open Codex in {root} and run $edukitai init")


def progress(root):
    data = json.loads((root / PRIVATE / "progress.json").read_text(encoding="utf8"))
    lessons, attempts = data["lessons"], data["attempts"]
    if not isinstance(lessons, dict) or not isinstance(attempts, list):
        raise ValueError("Invalid progress format")
    if any(s not in ("planned", "active", "done") for s in lessons.values()):
        raise ValueError("Invalid lesson status")
    for item in attempts:
        if item["lesson"] not in lessons or type(item["passed"]) is not bool:
            raise ValueError("Invalid attempt")
    print(f"Lessons completed: {list(lessons.values()).count('done')}/{len(lessons)}")
    print(f"Attempts passed: {sum(a['passed'] for a in attempts)}/{len(attempts)}")


def main():
    parser = argparse.ArgumentParser(prog="edukitai")
    commands = parser.add_subparsers(dest="command", required=True)
    init = commands.add_parser("init", help="Create a Codex learning workspace")
    location = init.add_mutually_exclusive_group(required=True)
    location.add_argument("path", nargs="?")
    location.add_argument("--here", action="store_true")
    init.add_argument("--ai", choices=["codex"], default="codex")
    for name in ("check", "progress", "version"):
        commands.add_parser(name)
    args = parser.parse_args()
    root = Path.cwd()
    try:
        if args.command == "version":
            print(version("edukitai"))
        elif args.command == "init":
            initialize((root / (args.path or ".")).resolve())
        else:
            if args.command == "check":
                for key, _ in workspace_files():
                    if not (root / key).is_file() or not (root / key).stat().st_size:
                        raise ValueError(f"Missing or empty file: {key}")
                print(
                    "Workspace OK. Codex CLI:", shutil.which("codex") or "not on PATH"
                )
            progress(root)
    except (OSError, ValueError, KeyError, TypeError, RuntimeError) as exc:
        parser.error(str(exc))
