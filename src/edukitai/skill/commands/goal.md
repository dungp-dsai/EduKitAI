# Goal — From Learning Intent to Converged Website Preview

Orchestrate the full onboarding pipeline automatically without making the learner type intermediate commands. Do **not** require GitHub Pages — preview and iterate using the fastest runtime or preview resource available in the user's environment.

## Execution Steps

### 1. Capture Learning Goal & Ideal Session Feel

- Read `.edukitai/private/profile.md` and existing `goal.md` (if present). Reuse everything the learner already stated; never ask them to repeat themselves.
- If the learner's request is brief or underspecified, ask:
  > **What do you want to achieve, and what should a typical session feel like from opening the site to finishing a lesson?**
  Offer 3 concrete examples tailored to their topic (e.g., an interactive visual textbook with live sliders/diagrams, a guided hands-on lab/sandbox, or concept micro-lessons with diagnostic challenges) and wait for their reply.

### 2. Run Inline Clarification (`commands/clarify.md`)

- Draft/open `goal.md` via `edukitai draft goal --title "<Course Title>"`.
- Populate known sections immediately and mark only genuinely high-impact unknowns with `[NEEDS CLARIFICATION: ...]` (max 3–5).
- Execute `commands/clarify.md` inline (1 question at a time, with **Recommended** option + tradeoff table) to lock down:
  1. Target mastery outcomes & starting level,
  2. Core learning flow & interactive style (what widget/sandbox will make the topic click),
  3. Visual aesthetic/vibe & device context (desktop/mobile),
  4. Feedback & hint preference.
- Note in `goal.md` that the website will be delivered on a **real reachable live/public URL** using whatever hosting or preview resource the user's agent/platform has available (e.g., ChatGPT/Codex/IDE hosted preview, Cloud Run, Vercel, Netlify, Cloudflare, or tunnel — **not** unreachable `localhost` and **not** forced GitHub Pages), and that `.edukitai/private/` stays strictly private.
- Run `edukitai validate goal` once every `[NEEDS CLARIFICATION]` marker is resolved.

### 3. Plan Curriculum (`commands/roadmap.md`)

- Run `commands/roadmap.md` internally to produce a prerequisite-safe milestone plan with stable lowercase lesson IDs, interactive widget ideas per lesson, and pass criteria.
- Register planned lessons with `edukitai record <lesson-id> planned` and validate with `edukitai validate roadmap`.

### 4. Draft Website Design Contract & Quality Gates (`commands/design.md` Mode A + `commands/checklist.md`)

- Run `commands/design.md` **Mode A** to write `design.md` (Prioritized Learner Journeys `LJ1` P1 MVP + `LJ2` P2 with Given/When/Then scenarios, Visual Design System tokens, Interactive Learning Mechanics & UI states, Measurable Quality Criteria).
- Validate `design.md` against the Design Spec Clarity items in `commands/checklist.md` (max 2 auto-refinement passes if vague adjectives or missing states remain) and run `edukitai validate design`.

### 5. Generate Phased Build Tasks (`commands/tasks.md`)

- Run `commands/tasks.md` to create `architecture.md` and a file-specific, dependency-ordered `tasks.md` covering Design System, App Shell, P1 MVP Interactive Lesson, Accessibility/Responsive Polish, and Audit Checkpoints.

### 6. Build, Self-Audit, and Converge (`commands/build.md` → `commands/review.md`)

- Run `commands/build.md` to implement all phases in `site/<course>/`, checking off each `- [x] T###` as completed.
- **MANDATORY GATE**: Run `commands/review.md` immediately after building. Execute `edukitai audit`, inspect via local QA, grade against the 6-dimension rubric, and loop through up to **3 automatic Convergence rounds** until 0 CRITICAL and 0 HIGH gaps remain.
- Never present an unaudited or un-converged draft to the learner.

### 7. Publish to a Reachable Live URL & Enter Learner Iteration Loop (`commands/publish.md` → `commands/design.md` Mode B)

- Run `commands/publish.md` to deliver `site/<course>/` to a **real reachable live/public URL** via the best hosting or preview resource available in the user's environment (never `localhost`, never forced GitHub Pages) and record it with `edukitai publish --url <LIVE_URL> --revision <DIGEST>`.
- Hand off directly to `commands/design.md` **Mode B**: share the verified live URL, give a 60-second interactive walkthrough, and invite critique and multi-round iteration until the learner explicitly accepts the site.

## Done When

- [ ] `goal.md`, `roadmap.md`, `design.md`, `architecture.md`, `tasks.md`, and `checklist.md` are drafted and validated
- [ ] Initial learning website is built in `site/<course>/` with a real interactive lesson and zero placeholders
- [ ] `commands/review.md` converged with `edukitai audit` passing (0 CRITICAL / 0 HIGH gaps)
- [ ] Converged site is live at a verified reachable URL via `commands/publish.md` (never `localhost`)
- [ ] Learner is presented with the live URL and guided walkthrough under `commands/design.md` Mode B
