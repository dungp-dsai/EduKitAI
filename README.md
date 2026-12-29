# EduKitAI

Build a learning website and study with Codex. Python 3.10+ and a Codex client with skills support are required for the full experience.

## Quick start

Install from a local checkout with `uv tool install .` or use `uv tool install edukitai` after the first PyPI release.

```sh
edukitai init my-learning --ai codex
cd my-learning
edukitai check
codex
```

Use `edukitai init --here` in an existing project. Initialization adds missing files and preserves existing ones, including customized skills. Restart Codex after installation.

## Inside Codex

Invoke the project skill with any of these prompts in any order.

| Prompt | Result |
| --- | --- |
| `$edukitai init` | Interview me about my learning preferences |
| `$edukitai goal Learn calculus for optimization` | Define measurable outcomes |
| `$edukitai clarify` | Resolve open questions |
| `$edukitai roadmap` | Plan milestones |
| `$edukitai design An interactive visual textbook` | Prototype the experience |
| `$edukitai build` | Implement lessons and features |
| `$edukitai publish` | Guide an authorized public deployment to GitHub Pages |
| `$edukitai learn Derivatives` | Start a guided lesson |
| `$edukitai practice` | Try an exercise with hints |
| `$edukitai assess` | Demonstrate understanding |
| `$edukitai progress` | Review evidence and next steps |

Ask Codex to revise any feature in plain language. The skill guides the agent. Website generation and publishing require Codex and appropriate hosting permissions. Review public output before deploying. Local learner records live under `.edukitai/private/` and are ignored by Git. This does not encrypt them or untrack previously committed files. Browser storage is separate.

The terminal provides `init`, `check`, `version` and `progress`. Run checks and progress from the learning workspace root.

## Development

```sh
uv sync --locked
uv run ruff check .
uv run ruff format --check .
uv run python -m unittest discover -s tests -v
uv build
uv run twine check --strict dist/*
```

## Maintainer release

Configure a pending GitHub publisher at https://pypi.org/manage/account/publishing/ for project edukitai, owner dungp-dsai, repository EduKitAI, workflow release.yml and environment pypi. Restrict the GitHub environment to protected release tags and require review where available. After CI passes, tag the reviewed main commit with v followed by the exact package version. Pushing that tag runs tests, checks a wheel installation, publishes to PyPI using OIDC and creates a GitHub Release from the same artifacts. PyPI uploads are permanent. No PyPI token is needed.
