# Tasks — Actionable Phased Website Build Plan

Generate an immediately executable, dependency-ordered `tasks.md` (and `architecture.md` if missing) from `design.md` and `roadmap.md`.

## Execution Steps

### 1. Load Design Context

- Run `edukitai course` and read `goal.md`, `roadmap.md`, and `design.md`.
- If `design.md` is missing or unfilled, run `commands/design.md` Mode A first.
- Draft and validate `architecture.md` (`edukitai draft architecture --title "<Course Title>"`) if missing or unfilled:
  - Default to zero-build, self-contained semantic HTML5 + modern CSS + vanilla ES modules JS in `site/<course>/` with strictly relative paths (`./styles.css`, `./app.js`) so local and agent previews work instantaneously without toolchain friction.
  - Define the exact `localStorage` key prefix (`edukitai:<course>:v1`) and JSON state schema.
  - Run `edukitai validate architecture`.

### 2. Draft Phased `tasks.md`

Open `tasks.md` via `edukitai draft tasks --title "<Course Title>"` and generate concrete tasks following this **strict checklist format**:

```text
- [ ] T001 [P?] [LJ#?] Imperative action with exact file path(s)
```

Format rules:
- **Checkbox**: Always `- [ ]` when generated.
- **Task ID**: Sequential zero-padded (`T001`, `T002`, `T003`, ...).
- **`[P]` marker**: Only when the task touches independent files with no unmet dependency.
- **`[LJ#]` label**: Required on Learner Journey phase tasks (`[LJ1]`, `[LJ2]`, ...) tracing directly to `design.md`.
- **Exact file path**: Every task MUST name the concrete file(s) it creates or edits (e.g., `site/<course>/styles.css`, `site/<course>/app.js`, `site/<course>/index.html`).

### 3. Required Phase Organization

1. **Phase 1: Design System and Semantic Shell** — CSS custom property tokens, typography scale, responsive grid, semantic landmarks (`<header>`, `<nav>`, `<main>`), and base `index.html` structure matching `design.md`.
2. **Phase 2: Foundational State and Navigation** — Course-scoped `localStorage` module, lesson navigation/progress bar, accessible ARIA live-region feedback helper, and keyboard focus styling.
3. **Phase 3: Learner Journey 1 (`[LJ1]` — P1 MVP First Lesson)** — Complete, independently testable Lesson 1:
   - Real domain intuition & clear concise prose (zero placeholders)
   - Domain-specific interactive concept explorer / visualizer / simulator
   - Step-by-step worked example stepper with "why?" explanations
   - Active exercise with 3-tier graduated hint ladder & misconception-specific diagnostic feedback
   - Explicit notice that browser progress is saved locally on this device
4. **Phase 4: Secondary Journeys (`[LJ2]+`), Accessibility & Responsive Polish** — Additional requested views/features, 375px mobile layout polish, full keyboard navigation, empty/error/mastery states.
5. **Phase 5: Verification & Convergence Checkpoint** — Run `edukitai audit`, live preview check, and execute `commands/review.md`.

### 4. Coverage & Traceability Gate

Before finishing `tasks.md`, verify:
- Every `LJ#` acceptance scenario in `design.md` maps to at least one task.
- Every visual token requirement, interactive widget, and `SC-W##` criterion has an implementing task.
- Run `edukitai validate tasks`.

### 5. Append-Only Rule for Later Loops

When `commands/review.md` or `commands/design.md` Mode B adds remediation or iteration work later:
- **NEVER** delete, reorder, or renumber existing tasks.
- Always scan the highest existing `T###` ID and Phase number `N`, and append a new `## Phase N+1: Convergence (Round R)` or `## Phase N+1: Iteration K — <focus>` section at the bottom.

## Done When

- [ ] `architecture.md` and `tasks.md` drafted and validated (`edukitai validate`)
- [ ] Every Learner Journey and measurable criterion in `design.md` is covered by concrete file-level tasks
- [ ] Ready to execute `commands/build.md`
