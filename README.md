# EduKitAI

Build a learning website and study with Codex. Python 3.10+ and a Codex client with skills support are required for the full experience.

## Quick start

Install from a local checkout with `uv tool install .` for v0.0.2 development. The PyPI command `uv tool install edukitai` installs the latest published release.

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

## From first draft to a public course

Start with `$edukitai design` and describe what you want learners to do. Codex builds a working slice, tests it and offers a hosted preview. Try the exercise. Reply with changes as often as needed. Each revision gets its own snapshot. Say “this version is ready” when satisfied. Codex then suggests finishing features, publishing publicly or starting a lesson. You can return to design anytime.

Public hosting uses the agent's Sites integration when it supports anonymous access. The fallback needs Git, an authenticated GitHub CLI with Pages permissions and a dedicated initialized public repository per course. Always review the output for sensitive content. Public Git history retains earlier deployments.

For manual operation, put static files in the directory reported by `edukitai course`. Start `edukitai preview` in one terminal. Only use `--host 0.0.0.0` on a trusted agent network with managed preview access. In another terminal run the following after review, substituting the printed digest and your repository.

```sh
edukitai approve DIGEST
edukitai export
edukitai publish --pages OWNER/REPO --revision DIGEST
```

Export creates a temporary directory for static hosting. Pages replaces the dedicated edukitai-pages branch contents, checks the anonymous site against all approved files and saves published.json privately. Edits require a fresh preview and approval. The checks reject links, hidden files and unexpected extensions. They cannot detect every secret. Servers and databases need a separate hosting plan.

## Workspace tools

Upgrade your installed CLI first, then run `edukitai upgrade` at the existing workspace root and restart Codex. Unmodified 0.0.1 skills are refreshed by checksum. Customized instructions are reported for manual merging. Existing private files remain in the default course. Move any legacy public build into site/default after reviewing it.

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
