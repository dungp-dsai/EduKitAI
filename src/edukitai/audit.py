"""Deterministic static, structural, and readiness audits for course websites."""

import re
import shutil
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

EXTERNAL_SCHEMES = ("http", "https", "mailto", "tel", "data", "javascript", "blob")
INTERACTIVE_TAGS = {
    "button",
    "input",
    "select",
    "textarea",
    "form",
    "details",
    "canvas",
    "svg",
}
JS_INTERACTIVE_RE = re.compile(
    r"\b(addEventListener|onclick|oninput|onchange|onsubmit|querySelector|getElementById)\b"
)
PLACEHOLDER_ERROR_RE = re.compile(
    r"(\{\{fill\}\}|\{\{title\}\}|\[NEEDS CLARIFICATION\b|lorem\s+ipsum)", re.I
)
PLACEHOLDER_WARN_RE = re.compile(r"(\bTODO\s*:|\bFIXME\s*:|\bcoming\s+soon\b)", re.I)
CSS_URL_RE = re.compile(r"""url\(\s*(['"]?)(.*?)\1\s*\)""", re.I)
WINDOWS_ABS_RE = re.compile(r"^[a-zA-Z]:[\\/]")
CHECKBOX_RE = re.compile(r"^\s*[-*]\s+\[([ xX])\]\s+")


class _HTMLInspector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.has_doctype = False
        self.html_lang = None
        self.in_title = False
        self.title_parts = []
        self.has_viewport = False
        self.has_main = False
        self.has_h1 = False
        self.missing_alt = 0
        self.interactive_signals = 0
        self.ids = set()
        self.refs = []  # list of (tag, attr, value)
        self.in_script = False
        self.inline_scripts = []

    def handle_decl(self, decl):
        if decl.strip().lower().startswith("doctype html"):
            self.has_doctype = True

    def handle_starttag(self, tag, attrs):
        tag_l = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if tag_l == "html":
            self.html_lang = attr_map.get("lang", "").strip()
        elif tag_l == "title":
            self.in_title = True
        elif tag_l == "meta" and attr_map.get("name", "").lower() == "viewport":
            if attr_map.get("content", "").strip():
                self.has_viewport = True
        elif tag_l == "main" or attr_map.get("role", "").lower() == "main":
            self.has_main = True
        elif tag_l == "h1":
            self.has_h1 = True
        elif tag_l == "img" and "alt" not in attr_map:
            self.missing_alt += 1
        elif tag_l == "script":
            self.in_script = True

        if tag_l in INTERACTIVE_TAGS:
            self.interactive_signals += 1
        for k in attr_map:
            if k.startswith("on"):
                self.interactive_signals += 1

        elem_id = attr_map.get("id", "").strip()
        if elem_id:
            self.ids.add(elem_id)

        for attr in ("href", "src"):
            if attr in attr_map:
                self.refs.append((tag_l, attr, attr_map[attr].strip()))

    def handle_endtag(self, tag):
        tag_l = tag.lower()
        if tag_l == "title":
            self.in_title = False
        elif tag_l == "script":
            self.in_script = False

    def handle_data(self, data):
        if self.in_title:
            self.title_parts.append(data)
        elif self.in_script:
            self.inline_scripts.append(data)


def count_checkboxes(path: Path) -> dict:
    """Count markdown task checkboxes outside fenced code blocks."""
    if not path.is_file():
        return {"exists": False, "total": 0, "done": 0, "open": 0}
    total = done = 0
    in_fence = False
    for line in path.read_text(encoding="utf8").splitlines():
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = CHECKBOX_RE.match(line)
        if match:
            total += 1
            if match.group(1).lower() == "x":
                done += 1
    return {"exists": True, "total": total, "done": done, "open": total - done}


def checklist_summary(folder: Path) -> dict:
    """Aggregate checkbox counts across checklist.md and checklist/*.md."""
    files = []
    if (folder / "checklist.md").is_file():
        files.append(folder / "checklist.md")
    sub = folder / "checklist"
    if sub.is_dir():
        files.extend(sorted(p for p in sub.glob("*.md") if p.is_file()))
    if not files:
        return {"exists": False, "files": 0, "total": 0, "done": 0, "open": 0}
    total = done = 0
    for item in files:
        counts = count_checkboxes(item)
        total += counts["total"]
        done += counts["done"]
    return {
        "exists": True,
        "files": len(files),
        "total": total,
        "done": done,
        "open": total - done,
    }


def _issue(code: str, severity: str, file: str, message: str) -> dict:
    return {"code": code, "severity": severity, "file": file, "message": message}


def _check_ref(
    ref: str,
    rel_file: str,
    base_dir: Path,
    root: Path,
    is_asset: bool,
    html_ids: dict,
    errors: list,
    warnings: list,
):
    if not ref or ref == "#":
        return
    parsed = urlsplit(ref)
    if parsed.scheme:
        if parsed.scheme.lower() == "file":
            errors.append(
                _issue("unsafe-path", "CRITICAL", rel_file, f"Local file:// URL: {ref}")
            )
        elif parsed.scheme.lower() not in EXTERNAL_SCHEMES:
            warnings.append(
                _issue("unusual-scheme", "LOW", rel_file, f"Unusual link scheme: {ref}")
            )
        return
    if parsed.netloc:
        return  # protocol-relative external URL
    raw_path = unquote(parsed.path)
    fragment = unquote(parsed.fragment)

    if WINDOWS_ABS_RE.match(raw_path) or raw_path.startswith(
        ("/Users/", "/home/", "/tmp/", "/var/", "/etc/")
    ):
        errors.append(
            _issue(
                "unsafe-path",
                "CRITICAL",
                rel_file,
                f"Machine-local filesystem path: {ref}",
            )
        )
        return

    if not raw_path and fragment:
        if fragment not in html_ids.get(rel_file, set()):
            warnings.append(
                _issue(
                    "missing-anchor",
                    "MEDIUM",
                    rel_file,
                    f"Anchor '#{fragment}' not found in static HTML IDs",
                )
            )
        return

    if raw_path.startswith("/"):
        warnings.append(
            _issue(
                "root-relative-path",
                "MEDIUM",
                rel_file,
                f"Use relative path instead of root-relative '{ref}' so previews work under any subpath",
            )
        )
        candidate = (root / raw_path.lstrip("/")).resolve()
    else:
        candidate = (base_dir / raw_path).resolve()

    root_resolved = root.resolve()
    try:
        candidate.relative_to(root_resolved)
    except ValueError:
        errors.append(
            _issue(
                "unsafe-path",
                "CRITICAL",
                rel_file,
                f"Path escapes site root: {ref}",
            )
        )
        return

    target = candidate / "index.html" if candidate.is_dir() else candidate
    if not target.is_file():
        code = "broken-asset" if is_asset else "broken-link"
        errors.append(_issue(code, "HIGH", rel_file, f"Missing target for '{ref}'"))
        return

    if fragment and target.suffix.lower() == ".html":
        target_rel = target.relative_to(root_resolved).as_posix()
        if fragment not in html_ids.get(target_rel, set()):
            warnings.append(
                _issue(
                    "missing-anchor",
                    "MEDIUM",
                    rel_file,
                    f"Anchor '#{fragment}' not found in '{target_rel}'",
                )
            )


def audit_site(
    name: str, source: Path, target: Path, revision: str, folder: Path
) -> dict:
    """Run deterministic structural, link, syntax, and readiness checks on a snapshot."""
    errors = []
    warnings = []
    files = sorted(p for p in target.rglob("*") if p.is_file())
    html_files = [p for p in files if p.suffix.lower() == ".html"]
    css_files = [p for p in files if p.suffix.lower() == ".css"]
    js_files = [p for p in files if p.suffix.lower() in (".js", ".mjs")]

    html_parsers = {}
    html_ids = {}
    interactive_signals = 0
    total_bytes = sum(p.stat().st_size for p in files)

    for path in html_files:
        rel = path.relative_to(target).as_posix()
        text = path.read_text(encoding="utf8", errors="replace")
        parser = _HTMLInspector()
        parser.feed(text)
        parser.close()
        html_parsers[rel] = (path, parser, text)
        html_ids[rel] = parser.ids
        interactive_signals += parser.interactive_signals
        for script in parser.inline_scripts:
            if JS_INTERACTIVE_RE.search(script):
                interactive_signals += 1

        if not "".join(parser.title_parts).strip():
            errors.append(
                _issue("missing-title", "HIGH", rel, "Missing or empty <title>")
            )
        if not parser.has_viewport:
            errors.append(
                _issue(
                    "missing-viewport",
                    "HIGH",
                    rel,
                    'Missing responsive <meta name="viewport" content="width=device-width, initial-scale=1">',
                )
            )
        if not parser.has_doctype:
            warnings.append(
                _issue(
                    "missing-doctype", "LOW", rel, "Missing <!DOCTYPE html> declaration"
                )
            )
        if not parser.html_lang:
            warnings.append(
                _issue(
                    "missing-lang",
                    "MEDIUM",
                    rel,
                    'Missing lang attribute on <html> (e.g. lang="en")',
                )
            )
        if not parser.has_main:
            warnings.append(
                _issue(
                    "missing-main", "MEDIUM", rel, "Missing semantic <main> landmark"
                )
            )
        if not parser.has_h1:
            warnings.append(
                _issue("missing-h1", "MEDIUM", rel, "Missing primary <h1> heading")
            )
        if parser.missing_alt:
            errors.append(
                _issue(
                    "missing-alt",
                    "HIGH",
                    rel,
                    f"{parser.missing_alt} <img> tag(s) missing alt attribute",
                )
            )

        if PLACEHOLDER_ERROR_RE.search(text):
            errors.append(
                _issue(
                    "placeholder-content",
                    "CRITICAL",
                    rel,
                    "Contains unfinished placeholder text (Lorem ipsum, {{fill}}, or [NEEDS CLARIFICATION])",
                )
            )
        elif PLACEHOLDER_WARN_RE.search(text):
            warnings.append(
                _issue(
                    "unfinished-copy",
                    "MEDIUM",
                    rel,
                    "Contains TODO/FIXME or 'Coming soon' copy — verify before showing learner",
                )
            )

    for rel, (path, parser, _text) in html_parsers.items():
        for tag, attr, ref in parser.refs:
            is_asset = attr == "src" or tag == "link"
            _check_ref(
                ref,
                rel,
                path.parent,
                target,
                is_asset,
                html_ids,
                errors,
                warnings,
            )

    for path in css_files:
        rel = path.relative_to(target).as_posix()
        text = path.read_text(encoding="utf8", errors="replace")
        if PLACEHOLDER_ERROR_RE.search(text):
            errors.append(
                _issue(
                    "placeholder-content",
                    "CRITICAL",
                    rel,
                    "Contains unfinished placeholder token",
                )
            )
        for match in CSS_URL_RE.finditer(text):
            ref = match.group(2).strip()
            if ref and not ref.startswith("#"):
                _check_ref(
                    ref, rel, path.parent, target, True, html_ids, errors, warnings
                )

    node = shutil.which("node")
    for path in js_files:
        rel = path.relative_to(target).as_posix()
        text = path.read_text(encoding="utf8", errors="replace")
        if JS_INTERACTIVE_RE.search(text):
            interactive_signals += 1
        if PLACEHOLDER_ERROR_RE.search(text):
            errors.append(
                _issue(
                    "placeholder-content",
                    "CRITICAL",
                    rel,
                    "Contains unfinished placeholder token",
                )
            )
        elif PLACEHOLDER_WARN_RE.search(text):
            warnings.append(
                _issue(
                    "unfinished-copy",
                    "MEDIUM",
                    rel,
                    "Contains TODO/FIXME marker in script",
                )
            )
        if node:
            check = subprocess.run(
                [node, "--check", str(path)], capture_output=True, text=True
            )
            if check.returncode != 0:
                detail = (check.stderr or check.stdout).strip().splitlines()[:3]
                errors.append(
                    _issue(
                        "js-syntax",
                        "CRITICAL",
                        rel,
                        "JavaScript syntax error: " + " | ".join(detail),
                    )
                )

    if interactive_signals == 0:
        warnings.append(
            _issue(
                "no-interactivity",
                "HIGH",
                "index.html",
                "No interactive controls or scripts detected; add an interactive explainer or active exercise",
            )
        )

    tasks_info = count_checkboxes(folder / "tasks.md")
    checklist_info = checklist_summary(folder)
    if tasks_info["exists"] and tasks_info["open"] > 0:
        warnings.append(
            _issue(
                "open-tasks",
                "MEDIUM",
                str(folder / "tasks.md"),
                f"{tasks_info['open']} unchecked task(s) remain in tasks.md",
            )
        )

    return {
        "course": name,
        "site": str(source),
        "revision": revision,
        "ok": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "stats": {
            "files": len(files),
            "html_files": len(html_files),
            "css_files": len(css_files),
            "js_files": len(js_files),
            "interactive_signals": interactive_signals,
            "total_bytes": total_bytes,
        },
        "artifacts": {
            "design": (folder / "design.md").is_file(),
            "tasks": tasks_info,
            "checklist": checklist_info,
        },
    }


def format_report(report: dict) -> str:
    """Render an audit report in compact, agent- and human-readable text."""
    status = "PASS" if report["ok"] else "FAIL"
    stats = report["stats"]
    lines = [
        f"Audit {status} | course={report['course']} | revision={report['revision'][:12]} ({report['revision']})",
        f"Files: {stats['files']} total ({stats['html_files']} html, {stats['css_files']} css, {stats['js_files']} js) | interactive signals: {stats['interactive_signals']}",
    ]
    tasks = report["artifacts"]["tasks"]
    checklist = report["artifacts"]["checklist"]
    if tasks["exists"]:
        lines.append(
            f"Tasks: {tasks['done']}/{tasks['total']} done ({tasks['open']} open)"
        )
    if checklist["exists"]:
        lines.append(
            f"Checklist: {checklist['done']}/{checklist['total']} checked ({checklist['open']} open)"
        )
    if report["errors"]:
        lines.append(f"Errors ({len(report['errors'])}):")
        for item in report["errors"]:
            lines.append(
                f"  - [{item['severity']}] {item['code']} ({item['file']}): {item['message']}"
            )
    if report["warnings"]:
        lines.append(f"Warnings ({len(report['warnings'])}):")
        for item in report["warnings"]:
            lines.append(
                f"  - [{item['severity']}] {item['code']} ({item['file']}): {item['message']}"
            )
    if not report["errors"] and not report["warnings"]:
        lines.append("No errors or warnings detected.")
    return "\n".join(lines)
