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
