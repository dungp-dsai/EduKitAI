import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


class SiteAudit(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        subprocess.run(
            ["edukitai", "init", "--here"],
            cwd=self.root,
            check=True,
            capture_output=True,
        )
        self.site = self.root / "site/default"
        self.site.mkdir(parents=True)
        self.private = self.root / ".edukitai/private"

    def audit(self, *extra):
        return subprocess.run(
            ["edukitai", "audit", "--json", *extra],
            cwd=self.root,
            capture_output=True,
            text=True,
        )

    def test_clean_interactive_site_passes_strict(self):
        (self.site / "styles.css").write_text("body { margin: 0; color: #111; }\n")
        (self.site / "app.js").write_text(
            "document.querySelector('button').addEventListener('click', () => {});\n"
        )
        (self.site / "index.html").write_text(
            """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Calculus Explorer</title>
  <link rel="stylesheet" href="./styles.css">
</head>
<body>
  <main id="lesson">
    <h1>Derivatives</h1>
    <a href="#lesson">Top</a>
    <button type="button">Explore</button>
  </main>
  <script type="module" src="./app.js"></script>
</body>
</html>
"""
        )
        (self.private / "tasks.md").write_text("- [x] T001 Build shell\n")
        (self.private / "checklist.md").write_text("- [x] CHK001 Verified\n")

        res = self.audit("--strict")
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertTrue(data["ok"])
        self.assertEqual(data["errors"], [])
        self.assertEqual(data["warnings"], [])
        self.assertEqual(data["artifacts"]["tasks"]["done"], 1)
        self.assertEqual(data["artifacts"]["checklist"]["done"], 1)
        self.assertGreater(data["stats"]["interactive_signals"], 0)

    def test_detects_broken_links_placeholders_missing_meta_and_alt(self):
        (self.site / "styles.css").write_text(
            "body { background: url('./missing.png'); }\n"
        )
        (self.site / "index.html").write_text(
            """<html>
<body>
  <img src="photo.png">
  <a href="missing-lesson.html">Next</a>
  <a href="file:///etc/passwd">Bad</a>
  <p>Lorem ipsum dolor sit amet</p>
</body>
</html>
"""
        )
        res = self.audit()
        self.assertNotEqual(res.returncode, 0)
        data = json.loads(res.stdout)
        codes = {item["code"] for item in data["errors"]}
        self.assertIn("missing-title", codes)
        self.assertIn("missing-viewport", codes)
        self.assertIn("missing-alt", codes)
        self.assertIn("broken-link", codes)
        self.assertIn("broken-asset", codes)
        self.assertIn("unsafe-path", codes)
        self.assertIn("placeholder-content", codes)

        warn_codes = {item["code"] for item in data["warnings"]}
        self.assertIn("no-interactivity", warn_codes)
        self.assertIn("missing-main", warn_codes)
        self.assertIn("missing-h1", warn_codes)

    def test_strict_fails_on_open_tasks_and_root_relative_paths(self):
        (self.site / "app.css").write_text("body { color: #222; }\n")
        (self.site / "index.html").write_text(
            """<!DOCTYPE html>
<html lang="en">
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Test</title>
  <link rel="stylesheet" href="/app.css">
</head>
<body>
  <main><h1>Hello</h1><button>Go</button></main>
</body>
</html>
"""
        )
        (self.private / "tasks.md").write_text("- [ ] T001 Unfinished task\n")
        normal = self.audit()
        self.assertEqual(normal.returncode, 0, normal.stdout)
        strict = self.audit("--strict")
        self.assertNotEqual(strict.returncode, 0)
        warn_codes = {w["code"] for w in json.loads(strict.stdout)["warnings"]}
        self.assertIn("root-relative-path", warn_codes)
        self.assertIn("open-tasks", warn_codes)

    @unittest.skipUnless(shutil.which("node"), "node required for JS syntax check")
    def test_detects_js_syntax_error(self):
        (self.site / "bad.js").write_text("function broken( { return 1; }\n")
        (self.site / "index.html").write_text(
            """<!DOCTYPE html>
<html lang="en">
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>JS Check</title>
</head>
<body>
  <main><h1>Hi</h1><button>Go</button></main>
  <script src="./bad.js"></script>
</body>
</html>
"""
        )
        res = self.audit()
        self.assertNotEqual(res.returncode, 0)
        codes = {e["code"] for e in json.loads(res.stdout)["errors"]}
        self.assertIn("js-syntax", codes)
