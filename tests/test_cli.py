import json
import os
import shutil
import subprocess
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path
from unittest.mock import patch
from urllib.request import urlopen

from edukitai import hosting

VALID_SITE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Slope Lesson</title>
</head>
<body>
  <main>
    <h1>Instantaneous Slope</h1>
    <button type="button" onclick="this.textContent='Checked'">Check</button>
  </main>
</body>
</html>
"""


class Workspace(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.private = self.root / ".edukitai/private"

    def cli(self, *args, ok=True):
        result = subprocess.run(
            ["edukitai", *args], cwd=self.root, capture_output=True, text=True
        )
        self.assertEqual(result.returncode == 0, ok, result.stderr + result.stdout)
        return result.stdout

    def test_install(self):
        self.cli("init", "course", "--ai", "codex")
        self.root /= "course"
        self.assertIn("Workspace OK", self.cli("check"))
        commands = self.root / ".agents/skills/edukitai/commands"
        self.assertEqual(len(list(commands.glob("*.md"))), 14)
        for name in ("tasks.md", "checklist.md", "review.md"):
            self.assertTrue((commands / name).is_file())
        (commands / "learn.md").unlink()
        self.cli("check", ok=False)

    def test_repeat(self):
        self.cli("init", "--here")
        profile = self.private / "profile.md"
        profile.write_text("existing")
        self.cli("init", "--here")
        self.assertEqual(profile.read_text(), "existing")
        self.assertEqual((self.root / ".gitignore").read_text().count("private/"), 1)

    def test_private(self):
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        self.cli("init", "--here")
        subprocess.run(
            ["git", "check-ignore", "-q", ".edukitai/private/profile.md"],
            cwd=self.root,
            check=True,
        )

    def test_progress(self):
        self.cli("init", "--here")
        path = self.private / "progress.json"
        path.write_text(
            json.dumps(
                {
                    "lessons": {"a": "done", "b": "active"},
                    "attempts": [{"lesson": "a", "passed": True}],
                }
            )
        )
        self.assertIn("1/2", self.cli("progress"))
        path.write_text("{}")
        self.cli("check", ok=False)

    def test_missing(self):
        self.cli("check", ok=False)

    def test_symlink(self):
        (self.root / ".agents").symlink_to(self.root, target_is_directory=True)
        self.cli("init", "--here", ok=False)

    def test_course_lifecycle(self):
        self.cli("init", "--here")
        self.cli("course", "math")
        self.cli("record", "slope", "planned")
        self.cli("record", "slope", "fail", "--feedback", "mixed axes")
        self.cli("record", "slope", "pass", "--feedback", "correct transfer")
        self.cli("record", "slope", "done")
        self.cli("record", "slope", "active")
        self.assertIn("1/2", self.cli("progress"))
        self.cli("course", "default")
        self.assertIn("0/0", self.cli("progress"))
        self.cli("course", "math")
        self.assertIn("1/1", self.cli("progress"))
        self.cli("course", "../unsafe", ok=False)

    def test_templates_and_spec_docs(self):
        self.cli("init", "--here")
        override = self.root / ".edukitai/overrides/lesson-template.md"
        override.parent.mkdir()
        override.write_text("# {{title}}\n{{fill}}")
        path = (
            self.root / self.cli("draft", "lesson", "one", "--title", "Slope").strip()
        )
        self.assertEqual(path.read_text(), "# Slope\n{{fill}}")
        self.cli("validate", "lesson", ok=False)
        path.write_text("# Slope\n## Section\n<!-- only comment -->\n")
        self.cli("validate", "lesson", ok=False)
        path.write_text("# Slope\n## Section\n[NEEDS CLARIFICATION: pace?]\n")
        self.cli("validate", "lesson", ok=False)
        path.write_text("# Slope\n## Section\nRise over run\n")
        self.cli("draft", "lesson", "one")
        self.cli("validate", "lesson")
        self.assertIn("Rise", path.read_text())

        tasks_path = (
            self.root / self.cli("draft", "tasks", "--title", "Calculus").strip()
        )
        self.assertEqual(tasks_path.name, "tasks.md")
        self.cli("validate", "tasks", ok=False)

        checklist_path = (
            self.root / self.cli("draft", "checklist", "--title", "Quality").strip()
        )
        self.assertEqual(checklist_path.name, "checklist.md")
        ux_checklist = (
            self.root / self.cli("draft", "checklist", "ux", "--title", "UX").strip()
        )
        self.assertEqual(ux_checklist.parent.name, "checklist")

    def test_live_url_iteration_and_optional_pages_loop(self):
        self.cli("init", "--here")
        before = json.loads(self.cli("onboarding", "--json"))
        self.assertEqual(before["status"], "not_built")

        site = self.root / "site/default"
        site.mkdir(parents=True)
        index = site / "index.html"
        index.write_text(VALID_SITE)

        unreviewed = json.loads(self.cli("onboarding", "--json"))
        self.assertEqual(unreviewed["status"], "needs_audit")
        revision1 = unreviewed["revision"]
        self.cli("approve", revision1, ok=False)
        self.cli("export", ok=False)

        audit_out = json.loads(self.cli("audit", "--json"))
        self.assertTrue(audit_out["ok"])
        self.assertEqual(audit_out["revision"], revision1)

        needs_live = json.loads(self.cli("onboarding", "--json"))
        self.assertEqual(needs_live["status"], "needs_live_url")
        self.assertTrue(needs_live["audited"])

        # Local preview is QA-only and does NOT satisfy the live URL requirement
        proc = subprocess.Popen(
            ["edukitai", "preview", "--port", "0"],
            cwd=self.root,
            stdout=subprocess.PIPE,
            text=True,
        )
        try:
            words = proc.stdout.readline().split()
            self.assertEqual(words[2], revision1)
            port = int(words[5].rstrip("."))
            with urlopen(f"http://127.0.0.1:{port}/", timeout=5) as response:
                self.assertIn("Instantaneous Slope", response.read().decode())
        finally:
            proc.terminate()
            proc.wait(timeout=5)
            proc.stdout.close()
        self.cli("approve", revision1, ok=False)

        # Reject loopback/localhost and file:// URLs
        self.cli(
            "publish",
            "--url",
            "http://127.0.0.1:8000/",
            "--revision",
            revision1,
            ok=False,
        )
        self.cli(
            "publish",
            "--url",
            "http://localhost:3000/",
            "--revision",
            revision1,
            ok=False,
        )
        self.cli(
            "publish",
            "--url",
            "file:///tmp/index.html",
            "--revision",
            revision1,
            ok=False,
        )

        # Publish via any reachable live URL (e.g. agent/ChatGPT/Codex/Cloud Run preview)
        self.cli(
            "publish",
            "--url",
            "https://live-preview.example.app/calculus/",
            "--revision",
            revision1,
            "--provider",
            "agent-preview",
        )
        awaiting = json.loads(self.cli("onboarding", "--json"))
        self.assertEqual(awaiting["status"], "awaiting_feedback")
        self.assertEqual(awaiting["url"], "https://live-preview.example.app/calculus/")
        self.assertEqual(awaiting["provider"], "agent-preview")

        # Learner requests an iteration via feedback
        self.cli("feedback", "Make the interactive button clearer")
        after_fb = json.loads(self.cli("onboarding", "--json"))
        self.assertEqual(after_fb["feedback_count"], 1)
        self.assertFalse(after_fb["approved"])

        # Agent iterates, rebuilds, re-audits, republishes live URL, and learner approves
        revised = VALID_SITE.replace("Instantaneous Slope", "Tangent Slope Explorer")
        index.write_text(revised)
        revision2 = self.cli("revision").strip()
        self.assertNotEqual(revision1, revision2)
        self.cli("approve", revision2, ok=False)
        self.cli("audit", "--strict")
        self.cli("approve", revision2, ok=False)
        self.cli(
            "publish",
            "--url",
            "https://live-preview.example.app/calculus/",
            "--revision",
            revision2,
            "--provider",
            "agent-preview",
        )
        self.cli("approve", "wrong", ok=False)
        self.cli("approve", revision2)

        ready = json.loads(self.cli("onboarding", "--json"))
        self.assertEqual(ready["status"], "ready")
        self.assertEqual(ready["iterations"], 2)

        exported = Path(self.cli("export").strip())
        self.addCleanup(shutil.rmtree, exported)
        self.assertIn("Tangent Slope Explorer", (exported / "index.html").read_text())

        # Optional GitHub Pages publish still works if explicitly requested
        old = os.getcwd()
        try:
            os.chdir(self.root)
            args = Namespace(
                command="publish",
                url=None,
                pages="demo/course",
                provider="github-pages",
                revision=revision2,
            )
            with patch(
                "edukitai.pages.deploy",
                return_value="https://demo.github.io/course/",
            ):
                hosting.run(args)
        finally:
            os.chdir(old)
        published = json.loads(self.cli("onboarding", "--json"))
        self.assertEqual(published["url"], "https://demo.github.io/course/")

        # Modifying site invalidates approval until re-audited, republished, and re-approved
        index.write_text(revised + "\n<!-- tweak -->\n")
        self.cli("export", ok=False)
        index.write_text(revised)
        (site / "secret.js").symlink_to(self.private / "profile.md")
        self.cli("export", ok=False)

    def test_upgrade(self):
        self.cli("init", "--here")
        cmd = self.root / ".agents/skills/edukitai/commands/design.md"
        cmd.write_text("custom")
        self.cli("upgrade")
        self.assertEqual(cmd.read_text(), "custom")
