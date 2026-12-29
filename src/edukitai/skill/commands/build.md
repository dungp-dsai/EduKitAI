# Build — Phase-by-Phase Learning Website Implementation

Execute the unchecked tasks in `tasks.md` phase by phase to build or refine the learning website in `site/<course>/`, then hand off immediately to `commands/review.md` for automated auditing and convergence.

## Pre-Build Gates

1. Run `edukitai course` to get the active course ID, private folder, and static site output directory (`site/<course>`).
2. Read `design.md`, `architecture.md`, `tasks.md`, and `checklist.md` (if present):
   - If `design.md` is missing or unfilled → run `commands/design.md` Mode A first.
   - If `tasks.md` is missing or has no open tasks for a new request → run `commands/tasks.md` (or append an Iteration phase via `commands/design.md` Mode B) first.
3. Read `## Preserved accepted features` in `design.md` so you never break previously accepted features, visual traits, or saved browser storage schemas.

## Implementation Standards (Craft Over Boilerplate)

- **Default zero-friction stack**: Semantic HTML5, modern CSS (custom properties, Grid/Flexbox, smooth focus & motion-safe transitions), and vanilla ES modules JS with strictly relative paths (`./styles.css`, `./app.js`) so the site runs cleanly in any local preview, agent webview, or static host.
- **Pedagogical richness**:
  - Lead with a clear visual hook and intuitive explanation in short, scannable blocks (never walls of text).
  - Build a **real, working domain-specific interactive widget** (e.g., live SVG/Canvas plot, draggable/adjustable parameters, interactive state stepper, code/math explorer, or visual simulator) that responds instantaneously to learner input and updates clear explanatory callouts.
  - Include a **step-by-step worked example** where the learner can advance or inspect *why* each step works.
  - Build an **active exercise** with a 3-tier graduated hint ladder and **misconception-specific feedback** (detect likely wrong answers/patterns and explain *why* they happened, not just "Incorrect").
- **Clean state & privacy**:
  - Scope `localStorage` keys by course and stable lesson ID (e.g., `edukitai:<course>:v1`).
  - Show a concise, honest note that progress is stored locally in the learner's browser.
  - Put **only** clean static public assets in `site/<course>/`. Never reference or copy `.edukitai/private/` files, personal learner records, or private secrets.
- **Accessibility & responsiveness**:
  - Include `<!DOCTYPE html>`, `<html lang="...">`, `<title>`, `<meta name="viewport" content="width=device-width, initial-scale=1">`, `<main>`, logical heading hierarchy starting at `<h1>`, `alt` text on all images, visible `:focus-visible` rings, and `aria-live="polite"` regions for exercise feedback and hints.
  - Ensure layout adapts cleanly from desktop (`≥ 1024px`) down to mobile (`375px`) with zero horizontal scrolling.

## Phase-by-Phase Execution Protocol

1. Execute unchecked tasks in `tasks.md` **one phase at a time** in dependency order (parallel `[P]` tasks on independent files may be written together).
2. After finishing each task, verify the file compiles/loads cleanly and immediately mark it `- [x]` in `tasks.md`.
3. If an existing framework/bundler is configured in `architecture.md`, run its build command so `site/<course>/index.html` and all sibling assets are freshly generated.
4. Run `edukitai audit` as a quick sanity check before exiting `build.md`.

## Mandatory Handoff

Immediately execute `commands/review.md` after finishing the build or iteration phase. **Never** present the site to the learner before `commands/review.md` converges.

## Done When

- [ ] All targeted tasks in `tasks.md` are implemented and marked `- [x]`
- [ ] Clean static site exists under `site/<course>/` with zero placeholders and zero private data leaks
- [ ] Handed off immediately to `commands/review.md` for self-audit and convergence
