"""Audit, local QA preview, publish to any live URL, iterate, approve, and export course sites."""

import hashlib
import json
import shutil
import tempfile
from datetime import datetime, timezone
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from .audit import audit_site, checklist_summary, count_checkboxes, format_report
from .workflow import course, safe, write

PUBLIC = (
    ".html .css .js .mjs .json .png .jpg .jpeg .webp .avif .gif .svg .ico "
    ".woff .woff2 .mp4 .webm .mp3 .vtt .webmanifest"
).split()
LOOPBACK_HOSTS = {"localhost", "127.0.0.1", "0.0.0.0", "::1"}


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


def _validate_live_url(raw_url: str) -> str:
    url = raw_url.strip()
    parsed = urlsplit(url)
    host = (parsed.hostname or "").lower()
    if parsed.scheme not in ("https", "http") or not host:
        raise ValueError("Provide a valid http(s) live URL")
    if host in LOOPBACK_HOSTS or host.endswith(".localhost"):
        raise ValueError(
            "Refusing loopback/localhost URL for learner review; publish to a reachable live URL"
        )
    return url


def _upsert_review(history, revision, **updates):
    if history and history[-1].get("revision") == revision:
        entry = history[-1]
    else:
        entry = {
            "revision": revision,
            "approved": False,
            "audited": False,
            "mode": "local",
            "provider": None,
            "url": None,
            "feedback": [],
        }
        history.append(entry)
    for key, value in updates.items():
        if value is not None:
            entry[key] = value
    return entry


def register(commands):
    preview = commands.add_parser(
        "preview",
        help="Serve locally for agent QA only (not for remote learner review)",
    )
    preview.add_argument("--port", type=int, default=8000)
    preview.add_argument(
        "--host", choices=["127.0.0.1", "0.0.0.0"], default="127.0.0.1"
    )
    audit = commands.add_parser(
        "audit",
        help="Run deterministic quality, link, accessibility, and syntax checks",
    )
    audit.add_argument("--json", action="store_true", dest="as_json")
    audit.add_argument(
        "--strict", action="store_true", help="Fail on warnings as well as errors"
    )
    feedback = commands.add_parser(
        "feedback", help="Log learner feedback for the current website iteration"
    )
    feedback.add_argument("message")
    commands.add_parser("revision", help="Print the SHA-256 digest of the current site")
    onboarding = commands.add_parser(
        "onboarding", help="Show website review and learning readiness status"
    )
    onboarding.add_argument("--json", action="store_true", dest="as_json")
    commands.add_parser(
        "approve", help="Accept the live reviewed site revision"
    ).add_argument("revision")
    commands.add_parser(
        "export", help="Export the approved site snapshot to a clean directory"
    )
    publish = commands.add_parser(
        "publish",
        help="Record any reachable live URL (--url) or optionally deploy to GitHub Pages (--pages)",
    )
    dest = publish.add_mutually_exclusive_group(required=True)
    dest.add_argument(
        "--url",
        help="Reachable live/public URL from your agent preview, Cloud Run, Vercel, Netlify, Cloudflare, or tunnel",
    )
    dest.add_argument(
        "--pages",
        help="Optional GitHub Pages repository (OWNER/REPO)",
    )
    publish.add_argument(
        "--provider",
        default="live",
        help="Hosting or preview provider label (e.g. agent-preview, cloud-run, vercel, netlify, cloudflare)",
    )
    publish.add_argument("--revision", required=True)


def run(args):
    name, folder = course()
    state = safe(folder / "reviews.json")
    source = safe(Path("site") / name)
    history = json.loads(state.read_text(encoding="utf8")) if state.exists() else []
    last = history[-1] if history else {}

    if args.command == "onboarding":
        tasks_info = count_checkboxes(folder / "tasks.md")
        checklist_info = checklist_summary(folder)
        if (
            not safe(source / "index.html").is_file()
            or not (source / "index.html").stat().st_size
        ):
            payload = {
                "status": "not_built",
                "course": name,
                "site": str(source),
                "revision": None,
                "approved": False,
                "audited": False,
                "url": None,
                "provider": None,
                "iterations": len(history),
                "tasks": tasks_info,
                "checklist": checklist_info,
            }
            if args.as_json:
                print(json.dumps(payload, indent=2))
            else:
                print(f"Site not built yet ({source}/index.html missing)")
            return

    with tempfile.TemporaryDirectory() as temp:
        target = Path(temp)
        revision = snapshot(source, target)

        if args.command == "revision":
            print(revision)
            return

        if args.command == "audit":
            report = audit_site(name, source, target, revision, folder)
            passed = report["ok"] and (not args.strict or not report["warnings"])
            report["passed"] = passed
            if passed:
                _upsert_review(history, revision, audited=True)
                write(state, json.dumps(history, indent=2) + "\n", True)
            if args.as_json:
                print(json.dumps(report, indent=2))
            else:
                print(format_report(report))
            if not passed:
                raise SystemExit(1)
            return

        if args.command == "feedback":
            message = args.message.strip()
            if not message:
                raise ValueError("Provide a non-empty feedback message")
            entry = _upsert_review(history, revision, approved=False)
            items = entry.setdefault("feedback", [])
            items.append(
                {
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "message": message,
                }
            )
            write(state, json.dumps(history, indent=2) + "\n", True)
            print(
                f"Recorded feedback #{len(items)} for {revision[:12]} "
                f"(iteration {len(history)}). Update design.md, append tasks, rebuild, re-audit, and republish live."
            )
            return

        if args.command == "publish":
            if revision != args.revision:
                raise ValueError("Publication revision mismatch")
            published = safe(folder / "published.json")
            if args.url:
                url = _validate_live_url(args.url)
                provider = (args.provider or "live").strip() or "live"
                write(
                    published,
                    json.dumps(
                        dict(url=url, provider=provider, revision=revision), indent=2
                    )
                    + "\n",
                    True,
                )
                _upsert_review(
                    history, revision, url=url, provider=provider, mode="live"
                )
                write(state, json.dumps(history, indent=2) + "\n", True)
                print(
                    f"Live site ({provider}): {url} — share with learner to iterate, "
                    f"or approve with edukitai approve {revision}"
                )
                return

            from .pages import deploy

            previous = (
                json.loads(published.read_text(encoding="utf8"))
                if published.exists()
                else {}
            )
            if previous.get("repo", args.pages).lower() != args.pages.lower():
                raise ValueError(
                    "Use the existing course repository " + previous["repo"]
                )
            url = deploy(args.pages, target, revision, folder)
            if not url:
                raise ValueError("Anonymous access unverified")
            _upsert_review(
                history, revision, url=url, provider="github-pages", mode="pages"
            )
            write(state, json.dumps(history, indent=2) + "\n", True)
            print(
                "Open",
                url,
                "and request changes or accept this design with edukitai approve",
                revision,
            )
            return

        if args.command == "preview":
            with ThreadingHTTPServer(
                (args.host, args.port),
                partial(SimpleHTTPRequestHandler, directory=str(target)),
            ) as server:
                print(
                    f"Local QA {revision} on port {server.server_port}. "
                    f"Publish to a reachable live URL before learner review.",
                    flush=True,
                )
                server.serve_forever()
            return

        if args.command == "onboarding":
            tasks_info = count_checkboxes(folder / "tasks.md")
            checklist_info = checklist_summary(folder)
            matched = revision == last.get("revision")
            approved = bool(matched and last.get("approved"))
            audited = bool(matched and last.get("audited"))
            url = last.get("url") if matched else None
            provider = last.get("provider") if matched else None
            if approved:
                status = "ready"
                label = "Ready for learning"
            elif matched and url:
                status = "awaiting_feedback"
                label = "Awaiting design feedback"
            elif matched and audited:
                status = "needs_live_url"
                label = "Audited — publish to a reachable live URL for learner review"
            else:
                status = "needs_audit"
                label = "Needs audit and live publication"
            payload = {
                "status": status,
                "course": name,
                "site": str(source),
                "revision": revision,
                "approved": approved,
                "audited": audited,
                "url": url,
                "provider": provider,
                "iterations": len(history),
                "feedback_count": sum(
                    len(item.get("feedback", [])) for item in history
                ),
                "tasks": tasks_info,
                "checklist": checklist_info,
            }
            if args.as_json:
                print(json.dumps(payload, indent=2))
            else:
                parts = [label, url, revision]
                print(" ".join(p for p in parts if p))
            return

        if revision != last.get("revision") or not last.get("url"):
            raise ValueError(
                "Publish the current revision to a reachable live URL first (edukitai publish --url <LIVE_URL> --revision <DIGEST>)"
            )

        if args.command == "approve":
            if revision != args.revision:
                raise ValueError("Revision mismatch")
            last["approved"] = True
            write(state, json.dumps(history, indent=2) + "\n", True)
            print(f"Design accepted. {last['url']} Start with $edukitai learn")
            return

        if last.get("approved"):
            dest = Path(tempfile.mkdtemp(prefix="edukitai-public-"))
            shutil.copytree(target, dest, dirs_exist_ok=True)
            print(dest)
        else:
            raise ValueError("Waiting for learner approval")
