# EduKitAI

Build an interactive learning website and study with an AI coding agent (such as Codex or ChatGPT with skills support). Inspired by [Spec Kit](https://github.com/github/spec-kit), EduKitAI guides the agent through a disciplined **Clarify → Website Design Contract → Phased Tasks → Build → Self-Audit Convergence Loop → Live Preview & Multi-Round Learner Iteration** workflow so your learning site actually teaches well before you start studying.

Python 3.10+ is required.

## Quick start

Install from a local checkout with `uv tool install .` (or `uv tool install edukitai` for the published PyPI release):

```sh
edukitai init my-learning --ai codex
cd my-learning
edukitai check
codex
```

Use `edukitai init --here` in an existing project. Initialization adds missing files and preserves existing ones, including customized skills. Restart Codex after installation.

## Inside your AI agent

Start with `$edukitai goal`. The agent clarifies your goals one question at a time with recommended defaults, authors a concrete Website Design Contract, generates file-level tasks, builds a real interactive first lesson, runs an automatic **self-audit & convergence loop** (up to 3 rounds), and opens a live preview using whatever local or agent preview resource you have — **no GitHub Pages required**.

| Prompt | Result |
| --- | --- |
| `$edukitai init` | Capture learner background, language, accessibility, and feedback style |
| `$edukitai goal Learn calculus for optimization` | Run the full onboarding pipeline from goal to converged live website preview |
| `$edukitai clarify` | Resolve high-impact ambiguities one question at a time with recommended option tables |
| `$edukitai roadmap` | Plan prerequisite-safe milestones, stable lesson IDs, and per-lesson interactive widgets |
| `$edukitai design An interactive visual textbook` | Author the Website Design Contract or iterate live on the built website across multiple rounds |
| `$edukitai tasks` | Generate dependency-ordered, file-specific build & iteration tasks (`tasks.md`) |
| `$edukitai build` | Implement unchecked tasks phase-by-phase and hand off to self-audit |
| `$edukitai checklist` | Create or update Design Spec Clarity and Website Quality checklists (`checklist.md`) |
| `$edukitai review` | Run `edukitai audit`, live inspection, 6-dimension grading, and append-only convergence fixes |
| `$edukitai publish` | Optional: export a clean static bundle (`edukitai export`) or deploy to GitHub Pages |
| `$edukitai learn Derivatives` | Start a guided Socratic lesson grounded in your learning site |
| `$edukitai practice` | Practice with a 3-tier private hint ladder and recorded attempt evidence |
| `$edukitai assess` | Take an independent rubric-graded transfer check |
| `$edukitai progress` | Review completion vs. mastery evidence and one concrete next step |

Ask to revise any part of the website in plain language at any time — even vague critiques like *"this feels boring"* or *"the diagram didn't click"* trigger concrete redesign options, append-only iteration tasks, regression protection for accepted features, and a fresh self-audit before showing you the update.

Local learner records live under `.edukitai/private/` and are ignored by Git. Browser progress in `localStorage` is scoped per course and stays device-local.

## Website self-audit and iteration loop

No GitHub Pages setup is required to preview, iterate, approve, or learn. Use your agent's native preview/browser resource or `edukitai preview` locally:

```sh
edukitai audit --json
edukitai preview --port 8000
edukitai feedback "Make the derivative graph larger and add a misconception hint for sign errors"
# After the agent updates design.md, appends tasks, rebuilds, and re-audits:
edukitai onboarding --json
edukitai approve DIGEST
```

When you later want to share or host your approved site publicly, export a clean static snapshot (`edukitai export`) for any static host or optionally deploy to GitHub Pages (`edukitai publish --pages OWNER/REPO --revision DIGEST`).

## Workspace tools

Upgrade your installed CLI first, then run `edukitai upgrade` at the existing workspace root and restart your agent. Unmodified prior skills and templates are refreshed automatically by checksum; customized files are preserved and reported for manual merging.

```sh
edukitai course calculus
edukitai draft goal --title "Understand derivatives"
edukitai draft design --title "Calculus Interactive Textbook"
edukitai draft tasks --title "Calculus Site Build"
edukitai draft checklist --title "Calculus Site Quality"
edukitai draft lesson slope --title "Instantaneous change"
edukitai record slope planned
edukitai progress
edukitai course default
```

Initialization installs fourteen Markdown templates and a standalone helper at `.edukitai/scripts/workflow.py`. Copy any template from `.edukitai/templates` to `.edukitai/overrides` with the same filename to customize future drafts. `edukitai template design` prints the active template. Run `edukitai validate KIND` after completing drafts (`validate` catches unfilled `{{fill}}`, `{{title}}`, `[NEEDS CLARIFICATION`, and empty sections).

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

Configure a pending GitHub publisher at https://pypi.org/manage/account/publishing/ for project edukitai, owner dungp-dsai, repository EduKitAI, workflow release.yml and environment pypi. Restrict the GitHub environment to protected release tags and require review where available. After CI passes, tag the reviewed main commit with `v` followed by the exact package version. Pushing that tag runs tests, checks a wheel installation, publishes to PyPI using OIDC and creates a GitHub Release from the same artifacts. PyPI uploads are permanent. No PyPI token is needed.
