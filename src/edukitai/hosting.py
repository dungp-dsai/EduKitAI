"""Serve immutable review snapshots and export only the approved revision."""

import hashlib
import json
import tempfile
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .workflow import course, safe, write

PUBLIC = ".html .css .js .mjs .png .jpg .jpeg .webp .avif .gif .svg .ico .woff .woff2 .mp4 .webm .mp3 .vtt .webmanifest".split()


def snapshot(source, target):
    digest = hashlib.sha256()
    if (
        not safe(source / "index.html").is_file()
        or not (source / "index.html").stat().st_size
    ):
        raise ValueError(f"Build {source}/index.html first")
    for path in sorted(source.rglob("*")):
        safe(path)
        relative = path.relative_to(source)
        if path.name.startswith(".") or path.is_symlink():
            raise ValueError(f"Remove hidden file or link {path}")
        if path.is_dir():
            continue
        if (
            not path.is_file()
            or path.suffix.lower() not in PUBLIC
            or path.stat().st_nlink > 1
        ):
            raise ValueError(f"Unexpected public file {path}")
        data = path.read_bytes()
        if (
            b".edukitai/private" in data
            or b"{{fill}}" in data
            or b"-----BEGIN PRIVATE KEY" in data
        ):
            raise ValueError(f"Review private or unfinished content in {path}")
        digest.update(
            relative.as_posix().encode() + b"\0" + hashlib.sha256(data).digest()
        )
        out = target / relative
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(data)
    return digest.hexdigest()


def register(commands):
    preview = commands.add_parser("preview")
    preview.add_argument("--port", type=int, default=8000)
    preview.add_argument(
        "--host", choices=["127.0.0.1", "0.0.0.0"], default="127.0.0.1"
    )
    commands.add_parser("revision")
    commands.add_parser("onboarding")
    commands.add_parser("approve").add_argument("revision")
    commands.add_parser("export")
    publish = commands.add_parser("publish")
    publish.add_argument("--pages", required=True)
    publish.add_argument("--revision", required=True)


def run(args):
    name, folder = course()
    state = safe(folder / "reviews.json")
    source = safe(Path("site") / name)
    history = json.loads(state.read_text()) if state.exists() else []
    with tempfile.TemporaryDirectory() as temp:
        target = Path(temp)
        revision = snapshot(source, target)
        last = history[-1] if history else {}
        if args.command == "revision":
            print(revision)
            return
        if args.command == "publish":
            from .pages import deploy

            if revision != args.revision:
                raise ValueError("Publication revision mismatch")
            published = safe(folder / "published.json")
            previous = json.loads(published.read_text()) if published.exists() else {}
            if previous.get("repo", args.pages).lower() != args.pages.lower():
                raise ValueError(
                    "Use the existing course repository " + previous["repo"]
                )
            url = deploy(args.pages, target, revision, folder)
            if not url:
                raise ValueError("Anonymous access unverified")
            if last.get("revision") != revision or last.get("url") != url:
                history.append(dict(revision=revision, url=url, approved=False))
                write(state, json.dumps(history, indent=2), True)
            print(
                "Open",
                url,
                "and request changes or accept this public design with edukitai approve",
                revision,
            )
            return
        if args.command == "preview":
            with ThreadingHTTPServer(
                (args.host, args.port),
                partial(SimpleHTTPRequestHandler, directory=str(target)),
            ) as server:
                print(
                    f"Local QA {revision} on port {server.server_port}. Publish before learner review.",
                    flush=True,
                )
                server.serve_forever()
        elif revision != last.get("revision") or not last.get("url"):
            raise ValueError("Publish the current draft for anonymous review first")
        elif args.command == "approve":
            if revision != args.revision:
                raise ValueError("Revision mismatch")
            last["approved"] = True
            write(state, json.dumps(history, indent=2), True)
            print("Design accepted.", last["url"], "Start with $edukitai learn")
        elif args.command == "onboarding":
            print(
                "Ready for learning"
                if last.get("approved")
                else "Awaiting design feedback",
                last["url"],
                revision,
            )
        elif last.get("approved"):
            import shutil

            dest = Path(tempfile.mkdtemp(prefix="edukitai-public-"))
            shutil.copytree(target, dest, dirs_exist_ok=True)
            print(dest)
        else:
            raise ValueError("Waiting for learner approval")
