"""Deploy a reviewed static snapshot to a dedicated Pages branch."""

import json
import re
import subprocess
import time
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import urlopen

from .workflow import write


def command(*argv, cwd=None):
    return subprocess.run(
        argv, cwd=cwd, check=True, text=True, stdout=subprocess.PIPE
    ).stdout.strip()


def deploy(repo, target, revision, folder):
    if not re.fullmatch(r"[\w-]+/[\w.-]+", repo, re.ASCII) or repo.split("/")[1] in (
        ".",
        "..",
    ):
        raise ValueError("Specify OWNER/REPOSITORY")
    api = f"repos/{repo}"
    meta = json.loads(command("gh", "api", api))
    if (
        meta["private"]
        or meta["full_name"].lower() != repo.lower()
        or not meta["default_branch"]
    ):
        raise ValueError(
            "Choose an existing public GitHub repository with a default branch"
        )
    branch = "edukitai-pages"
    remote = f"https://github.com/{repo}.git"
    if meta["has_pages"]:
        settings = json.loads(command("gh", "api", api + "/pages"))
        if (
            settings.get("source") != {"branch": branch, "path": "/"}
            or settings.get("build_type") != "legacy"
        ):
            raise ValueError("Existing Pages deployment is managed separately")

    def git(*args):
        return command("git", *args, cwd=target)

    git("init", "-q", "-b", branch)
    git("remote", "add", "origin", remote)
    if not git("ls-remote", "origin", "HEAD"):
        raise ValueError("Initialize the hosting repository first")
    if git("ls-remote", "origin", f"refs/heads/{branch}"):
        git("fetch", "origin", branch)
        if not git("log", "-1", "--format=%s", "FETCH_HEAD").startswith(
            "EduKitAI site "
        ):
            raise ValueError("Refusing to replace an unmanaged branch")
        git("update-ref", "HEAD", "FETCH_HEAD")
        git("read-tree", "FETCH_HEAD")
    (target / ".nojekyll").touch()
    git("add", "-f", "--all")
    if git("status", "--porcelain"):
        user = json.loads(command("gh", "api", "user"))
        login = user["login"]
        git(
            "-c",
            f"user.name={login}",
            "-c",
            f"user.email={user['id']}+{login}@users.noreply.github.com",
            "commit",
            "-m",
            f"EduKitAI site {revision}",
        )
        git("push", "origin", branch)
    if not meta["has_pages"]:
        command(
            "gh",
            "api",
            "-X",
            "POST",
            api + "/pages",
            "-f",
            f"source[branch]={branch}",
            "-f",
            "source[path]=/",
        )
    url = json.loads(command("gh", "api", api + "/pages"))["html_url"]
    files = [
        path
        for path in target.rglob("*")
        if path.is_file()
        and ".git" not in path.relative_to(target).parts
        and path.name != ".nojekyll"
    ]

    def matches(path):
        suffix = (
            ""
            if path == target / "index.html"
            else quote(path.relative_to(target).as_posix())
        )
        with urlopen(
            url.rstrip("/") + "/" + suffix + "?revision=" + revision, timeout=10
        ) as response:
            return response.read() == path.read_bytes()

    print("Checking public deployment", url, flush=True)
    for _ in range(30):
        try:
            if all(matches(path) for path in files):
                write(
                    folder / "published.json",
                    json.dumps(
                        dict(
                            url=url,
                            repo=repo,
                            revision=revision,
                            commit=git("rev-parse", "HEAD"),
                        )
                    ),
                    True,
                )
                print("Verified public site", url)
                return url
        except HTTPError as error:
            if error.code not in (404, 503):
                raise
        time.sleep(5)
    raise ValueError(
        "Public homepage not yet verified. Check GitHub Pages build status."
    )
