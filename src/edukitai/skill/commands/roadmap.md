# Roadmap — Prerequisite-Safe Curriculum & Interactive Map

Translate `goal.md` into an ordered, realistic curriculum where every lesson has a stable ID, clear prerequisites, a concrete interactive website widget idea, and an observable pass criterion.

## Execution Steps

### 1. Load Context

- Run `edukitai course` and read `goal.md`, `profile.md`, and any existing `roadmap.md` and `progress.json`.
- **Preserve Stability**: Never rename existing lesson IDs or discard completed progress.

### 2. Design Ordered Milestones

- Open `roadmap.md` via `edukitai draft roadmap --title "<Course Title>"`.
- Group learning outcomes (`LO-001`, ...) into 2–5 coherent milestones sized to the learner's schedule.
- For each lesson inside each milestone, define:
  - **Stable lowercase ID** (e.g., `tangent-slope`, `chain-rule`, `gradient-step`)
  - **Title** and **estimated duration** (10–30 minutes per lesson)
  - **Prerequisites** (explicit lesson IDs or `none`)
  - **Interactive Website Widget** (the specific manipulative, visualizer, sandbox, or simulator that makes this lesson's core idea tangible)
  - **Pass Criterion** (observable independent performance required to mark `done`)
- Draft module documents (`edukitai draft module <module-id> --title "..."`) when the course has multiple multi-lesson modules.

### 3. Dependency & Realism Sanity Check

Before finalizing `roadmap.md`, verify:
- Zero dependency cycles and zero missing prerequisite IDs.
- Lesson 1 is self-contained enough to serve as a compelling **P1 MVP** on the learning website right away.
- Total time matches the learner's stated constraints.

### 4. Register Planned Lessons & Validate

- Run `edukitai record <lesson-id> planned` for each planned lesson ID.
- Run `edukitai validate roadmap`.
- During onboarding, continue directly into `commands/design.md` (Mode A) without pausing unless a critical scope conflict arose.

## Done When

- [ ] `roadmap.md` written with milestones, stable IDs, prerequisites, interactive widget concepts, and pass criteria
- [ ] Dependency graph verified cycle-free
- [ ] Planned lessons registered via `edukitai record` and `edukitai validate roadmap` passed
