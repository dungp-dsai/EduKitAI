import json
import subprocess
import tempfile
import unittest
from pathlib import Path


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
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result.stdout

    def test_install(self):
        self.cli("init", "course", "--ai", "codex")
        self.root /= "course"
        self.assertIn("Workspace OK", self.cli("check"))
        commands = self.root / ".agents/skills/edukitai/commands"
        self.assertEqual(len(list(commands.glob("*.md"))), 11)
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

    def test_templates(self):
        self.cli("init", "--here")
        override = self.root / ".edukitai/overrides/lesson-template.md"
        override.parent.mkdir()
        override.write_text("# {{title}}\n{{fill}}")
        path = (
            self.root / self.cli("draft", "lesson", "one", "--title", "Slope").strip()
        )
        self.assertEqual(path.read_text(), "# Slope\n{{fill}}")
        self.cli("validate", "lesson", ok=False)
        path.write_text("# Slope\nRise over run")
        self.cli("draft", "lesson", "one")
        self.cli("validate", "lesson")
        self.assertIn("Rise", path.read_text())

    def test_review_loop(self):
        import shutil
        from urllib.request import urlopen

        self.cli("init", "--here")
        site = self.root / "site/default"
        site.mkdir(parents=True)
        index = site / "index.html"
        for text in ["draft", "revised"]:
            index.write_text(text)
            self.cli("export", ok=False)
            proc = subprocess.Popen(
                ["edukitai", "preview", "--port", "0"],
                cwd=self.root,
                stdout=subprocess.PIPE,
                text=True,
            )
            try:
                words = proc.stdout.readline().split()
                revision = words[2]
                port = int(words[5].rstrip("."))
                with urlopen(f"http://127.0.0.1:{port}/", timeout=5) as response:
                    self.assertEqual(response.read().decode(), text)
            finally:
                proc.terminate()
                proc.wait(timeout=5)
                proc.stdout.close()
            self.cli("export", ok=False)
            self.cli("approve", revision, ok=False)
            self.assertEqual(self.cli("revision").strip(), revision)
            import os
            from argparse import Namespace
            from unittest.mock import patch

            from edukitai import hosting

            old = os.getcwd()
            try:
                os.chdir(self.root)
                args = Namespace(
                    command="publish", pages="demo/course", revision=revision
                )
                with patch(
                    "edukitai.pages.deploy",
                    return_value="https://demo.github.io/course/",
                ):
                    hosting.run(args)
            finally:
                os.chdir(old)
            self.assertIn("Awaiting design feedback", self.cli("onboarding"))
            self.cli("approve", "wrong", ok=False)
            self.cli("approve", revision)
            self.assertIn("Ready for learning", self.cli("onboarding"))
        self.cli("approve", revision)
        exported = Path(self.cli("export").strip())
        self.addCleanup(shutil.rmtree, exported)
        self.assertEqual((exported / "index.html").read_text(), "revised")
        index.write_text("changed")
        self.cli("export", ok=False)
        index.write_text("revised")
        (site / "secret.js").symlink_to(self.private / "profile.md")
        self.cli("export", ok=False)

    def test_upgrade(self):
        self.cli("init", "--here")
        cmd = self.root / ".agents/skills/edukitai/commands/design.md"
        cmd.write_text("custom")
        self.cli("upgrade")
        self.assertEqual(cmd.read_text(), "custom")
