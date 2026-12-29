# EduKitAI

Build a learning website and study with Codex. Python 3.10+ and a Codex client with skills support are required for the full experience.

## Quick start

Install from a local checkout with `uv tool install .` for v0.0.3 development. The PyPI command `uv tool install edukitai` installs the latest published release.

```sh
edukitai init my-learning --ai codex
cd my-learning
edukitai check
codex
```

Use `edukitai init --here` in an existing project. Initialization adds missing files and preserves existing ones, including customized skills. Restart Codex after installation.

## Inside Codex

Start with goal. Codex handles clarification and the first public draft before design review and tutoring.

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

## From first draft to a public course

Start with `$edukitai goal`. Codex asks how a typical learning session should work, clarifies requirements, builds a roadmap and creates a working first lesson. With permission it publishes the draft to a dedicated public GitHub Pages site. Visitors need neither GitHub nor ChatGPT credentials. Review that URL, request changes and repeat until satisfied. Codex then records acceptance and guides you to the first lesson.

The publishing agent needs Git, an authenticated GitHub CLI and Pages permissions on an initialized public repository per course. Every draft and its Git history are public. Inspect all output for sensitive information before uploading. Keep learner records private. Local preview is for development only.

```sh
edukitai revision
edukitai publish --pages OWNER/REPO --revision DIGEST
edukitai onboarding
# After the learner accepts the published version
edukitai approve DIGEST
```

Use the digest printed by revision. Publish replaces the dedicated edukitai-pages branch contents and verifies the public page and assets without login. Reuse the repository on each iteration. Changes require another publication and review. Only accepted output can be exported. The Codex skill enforces the tutoring sequence. CLI record keeping remains available independently.

## Workspace tools

Upgrade your installed CLI first, then run `edukitai upgrade` at the existing workspace root and restart Codex. Unmodified 0.0.1 and 0.0.2 skills are refreshed by checksum. Customized instructions are reported for manual merging. Existing private files remain in the default course. Move any legacy public build into site/default after reviewing it.

```sh
edukitai course calculus
edukitai draft goal --title "Understand derivatives"
edukitai draft lesson slope --title "Instantaneous change"
edukitai record slope planned
edukitai progress
edukitai course default
```

Initialization installs twelve Markdown templates and a standalone helper at .edukitai/scripts/workflow.py. Copy a template from .edukitai/templates to .edukitai/overrides with the same filename to customize future drafts. `edukitai template lesson` displays the effective template. Codex edits the document returned by draft. Reopening it never resets it. Run `edukitai validate lesson` after filling all lesson drafts. Validation checks blank sections and remaining placeholders, not factual accuracy.

The learner profile is shared. Named courses keep separate private documents, attempts and session history under .edukitai/private/courses/ID. Run one writer at a time. Lesson states advance from planned to active to done. Pass and fail events require --feedback and append independently of completion.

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
