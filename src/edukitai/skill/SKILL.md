---
name: edukitai
description: Plan courses, build and iteratively perfect interactive learning websites with a Spec-Kit-style design/tasks/audit/convergence loop, and tutor learners. Use for $edukitai with init, goal, clarify, roadmap, design, tasks, build, checklist, review, publish, learn, practice, assess, or progress — and any plain-language website feedback or learning request.
---

# EduKitAI — Spec-Driven Learning Website & Tutoring Skill

Read `commands/<verb>.md` beside this file and follow its execution protocol rigorously. Route plain-language requests to the closest command. During website review (or whenever the learner comments on the website, asks for visual/interactive changes, or approves the design), route directly to `commands/design.md`.

## Non-Negotiable Principles (Learning Website Constitution)

Every command MUST enforce these principles. Violations are **CRITICAL** and block completion until resolved:

1. **Active Learning Over Walls of Text**: Every lesson page teaches through intuition, an interactive domain-specific visual/manipulative widget, a concrete worked example, and an active exercise with graduated hints and misconception-specific feedback.
2. **Real Content, Zero Placeholders**: Never ship Lorem Ipsum, "Coming soon", `TODO:`, `{{fill}}`, `[NEEDS CLARIFICATION]`, dead buttons, or stub handlers in `site/<course>/`.
3. **Intentional Visual & UX Craft**: Design a cohesive palette, readable typography scale, clear visual hierarchy, responsive desktop + mobile (375px) layout, and full keyboard accessibility. Never dump unstyled boilerplate HTML.
4. **Self-Audit & Convergence Before Showing the Learner**: Never present an unverified build. After every initial build or revision, run `commands/review.md` (`edukitai audit` + live inspection + spec-vs-site convergence loop, up to 3 automatic fix rounds) until 0 CRITICAL and 0 HIGH gaps remain.
5. **Always Deliver a Reachable Live Website (Never Localhost, Never Forced GitHub Pages)**: For learner review and every iteration, ALWAYS publish `site/<course>/` to a real, clickable, live/public URL using whatever hosting or preview resource the user's agent/platform has available (e.g., ChatGPT/Codex/IDE hosted preview URL, Cloud Run, Vercel, Netlify, Cloudflare Pages, or an HTTPS tunnel) and record it with `edukitai publish --url <LIVE_URL> --revision <DIGEST> --provider <PROVIDER>`. **Never** hand a `localhost`/`127.0.0.1` link or raw file path to a learner for review, and **never** force GitHub Pages (`--pages` is only an optional fallback if the learner asks for it). Use `edukitai preview` strictly for the agent's internal QA during `review.md`.
6. **Structured Iteration Without Regressions**: Every round of learner feedback is recorded (`edukitai feedback` + `design.md` Iteration Log), turned into append-only delta tasks in `tasks.md`, verified against **Preserved Accepted Features**, re-audited, re-published to the live URL, and summarized with a clear What Changed diff.
7. **Privacy Separation**: Keep `.edukitai/private/` local and gitignored. Never copy learner profile, private answers, or assessment records into `site/<course>/`. Explain clearly that browser progress in `localStorage` is device-local.

## Command Routing Map

| Command | Role in Lifecycle |
| --- | --- |
| `init` | Profile learner background, language, accessibility, schedule, feedback style |
| `goal` | End-to-end onboarding: goal spec → inline `clarify` → `roadmap` → `design` → `tasks` → `build` → `review` → `publish` (live URL) → learner review |
| `clarify` | Structured ambiguity scan + 1-question-at-a-time recommended option tables |
| `roadmap` | Prerequisite-checked curriculum milestones with stable lesson IDs & interactive widget ideas |
| `design` | Mode A: Website Design Contract (`design.md`); Mode B: Live URL review & multi-round learner iteration loop |
| `tasks` | Dependency-ordered, file-specific, checkable build plan (`tasks.md`) |
| `build` | Phase-by-phase website implementation checking off `tasks.md`, handing off to `review` |
| `checklist` | Generate/update Spec Clarity & Learning Website Quality checklists (`checklist.md`) |
| `review` | Self-audit & Spec-Kit-style convergence loop (`edukitai audit` + local QA inspection + append-only remediation up to 3 rounds) |
| `publish` | Publish `site/<course>/` to a reachable live/public URL using the agent/user's best available hosting or preview resource (never localhost, never forced GitHub Pages) |
| `learn` | Interactive Socratic lesson grounded in the course site |
| `practice` | Targeted exercises with graduated hint ladders and recorded attempts |
| `assess` | Independent rubric-graded transfer assessment |
| `progress` | Evidence-based completion vs mastery report and concrete next step |

## Workspace & State Contract

1. From workspace root, run `edukitai course` to inspect active course ID, private folder, and public site path (`site/<course>`). Switch or create courses with `edukitai course ID`.
2. Load `.edukitai/private/profile.md`, active course documents (`goal.md`, `roadmap.md`, `design.md`, `architecture.md`, `tasks.md`, `checklist.md`), and the latest session note before acting.
3. For each document, use `edukitai draft KIND [ID] --title "Topic"` and read the file before editing. Never edit files inside `.edukitai/templates/` directly.
4. Run `edukitai validate KIND` on completed planning documents and `edukitai audit` on `site/<course>/`. Never claim unfinished drafts or unaudited builds are ready.
5. Before starting `learn`, `practice`, or `assess`, run `edukitai onboarding --json`:
   - `not_built` → guide through `goal` → `design` → `tasks` → `build` → `review` → `publish`.
   - `needs_audit` → run `review.md` to audit and converge, then `publish.md`.
   - `needs_live_url` → run `publish.md` to deliver a reachable live URL, then `design.md` Mode B.
   - `awaiting_feedback` → route to `design.md` Mode B with the live URL to iterate or accept (`edukitai approve DIGEST`).
   - `ready` → proceed with tutoring.
6. End every response with the concrete outcome and **one clear next action**. Pause whenever awaiting learner input — never invent answers, feedback, scores, or approvals.
