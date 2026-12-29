import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from edukitai import pages


class Pages(unittest.TestCase):
    def test_deploy_and_update(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            remote = root / "remote.git"
            run = pages.command
            run("git", "init", "--bare", "-b", "main", str(remote))
            run("git", "init", "-b", "main", str(root / "seed"))
            run(
                "git",
                "-c",
                "user.name=a",
                "-c",
                "user.email=a@example.org",
                "commit",
                "--allow-empty",
                "-m",
                "seed",
                cwd=root / "seed",
            )
            run("git", "push", str(remote), "main", cwd=root / "seed")

            def local(*args, cwd=None):
                if args[0] == "gh":
                    return json.dumps(
                        dict(
                            private=False,
                            full_name="demo/course",
                            default_branch="main",
                            has_pages=i > 0,
                            login="demo",
                            id=1,
                            html_url="https://example.org/",
                            source=dict(branch="edukitai-pages", path="/"),
                            build_type="legacy",
                        )
                    )
                if args[1] == "remote":
                    args = (*args[:-1], str(remote))
                return run(*args, cwd=cwd)

            for i in range(2):
                target = root / str(i)
                target.mkdir()
                (target / "index.html").write_text(str(i))
                if i == 0:
                    (target / "old.css").write_text("0")
                with (
                    patch.object(pages, "command", local),
                    patch.object(
                        pages,
                        "urlopen",
                        side_effect=lambda *a, i=i, **kw: io.BytesIO(str(i).encode()),
                    ),
                ):
                    pages.deploy("demo/course", target, str(i), root)
                self.assertEqual(
                    run("git", "show", "edukitai-pages:index.html", cwd=remote), str(i)
                )
            self.assertNotIn(
                "old.css", run("git", "ls-tree", "edukitai-pages", cwd=remote)
            )
            blocked = root / "blocked"
            blocked.mkdir()
            (blocked / "index.html").write_text("lesson")
            with (
                patch.object(pages, "command", local),
                patch.object(
                    pages,
                    "urlopen",
                    side_effect=lambda *a, **kw: io.BytesIO(b"Sign in to ChatGPT"),
                ),
                patch.object(pages.time, "sleep"),
                self.assertRaisesRegex(ValueError, "not yet verified"),
            ):
                pages.deploy("demo/course", blocked, "private", root)
            self.assertEqual(
                json.loads((root / "published.json").read_text())["revision"], "1"
            )
