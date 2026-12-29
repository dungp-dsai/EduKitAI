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

Start with `$edukitai goal`. The agent clarifies your goals one question at a time with recommended defaults, authors a concrete Website Design Contract, generates file-level tasks, builds a real interactive first lesson, runs an automatic **self-audit & convergence loop** (up to 3 rounds), and delivers a **real, clickable live website URL** using whatever hosting or preview resource your agent/platform has available (ChatGPT/Codex/IDE hosted preview, Cloud Run, Vercel, Netlify, Cloudflare Pages, or an HTTPS tunnel) — **never unreachable `localhost`, and no forced GitHub Pages**.

| Prompt | Result |
| --- | --- |
| `$edukitai init` | Capture learner background, language, accessibility, and feedback style |
| `$edukitai goal Learn calculus for optimization` | Run the full onboarding pipeline from goal to converged live website URL |
| `$edukitai clarify` | Resolve high-impact ambiguities one question at a time with recommended option tables |
| `$edukitai roadmap` | Plan prerequisite-safe milestones, stable lesson IDs, and per-lesson interactive widgets |
| `$edukitai design An interactive visual textbook` | Author the Website Design Contract or iterate live on the built website across multiple rounds |
| `$edukitai tasks` | Generate dependency-ordered, file-specific build & iteration tasks (`tasks.md`) |
| `$edukitai build` | Implement unchecked tasks phase-by-phase and hand off to self-audit |
| `$edukitai checklist` | Create or update Design Spec Clarity and Website Quality checklists (`checklist.md`) |
| `$edukitai review` | Run `edukitai audit`, local QA inspection, 6-dimension grading, and append-only convergence fixes |
| `$edukitai publish` | Deliver `site/<course>/` to a reachable live/public URL via your agent or cloud host (no forced GitHub Pages) |
| `$edukitai learn Derivatives` | Start a guided Socratic lesson grounded in your learning site |
| `$edukitai practice` | Practice with a 3-tier private hint ladder and recorded attempt evidence |
| `$edukitai assess` | Take an independent rubric-graded transfer check |
| `$edukitai progress` | Review completion vs. mastery evidence and one concrete next step |

Ask to revise any part of the website in plain language at any time — even vague critiques like *"this feels boring"* or *"the diagram didn't click"* trigger concrete redesign options, append-only iteration tasks, regression protection for accepted features, a fresh self-audit, and an automatic update to your live URL.

Local learner records live under `.edukitai/private/` and are ignored by Git. Browser progress in `localStorage` is scoped per course and stays device-local.

## Website self-audit, live URL delivery, and iteration loop

`edukitai preview` is for agent-only local QA during self-audit. Learner review and approval require a real reachable live URL recorded via `edukitai publish --url` (which rejects `localhost`/`127.0.0.1` and works with any agent preview, Cloud Run, Vercel, Netlify, Cloudflare, or tunnel URL — no GitHub Pages required):

```sh
edukitai audit --json
edukitai revision
edukitai publish --url "https://your-live-preview.example.com/" --revision DIGEST --provider agent-preview
edukitai feedback "Make the derivative graph larger and add a misconception hint for sign errors"
# After the agent updates design.md, appends tasks, rebuilds, re-audits, and republishes live:
edukitai onboarding --json
edukitai approve DIGEST
```

`edukitai export` exports a clean static snapshot of the approved revision for any static host, and `edukitai publish --pages OWNER/REPO --revision DIGEST` remains available as an optional GitHub Pages provider if you specifically want it.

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
