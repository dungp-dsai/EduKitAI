# Checklist — Design Spec & Learning Website Quality Gates

Generate or update a structured quality checklist (`checklist.md` or domain-specific `checklist/<domain>.md`) that tests **both** requirement clarity before coding ("unit tests for the design spec") and concrete learning-website quality gates during `commands/review.md`.

## Execution Steps

### 1. Load Context

- Run `edukitai course` and read `goal.md`, `design.md`, and `architecture.md` (if present).
- Determine target file:
  - Default course quality gate: `edukitai draft checklist --title "<Course Title>"` (`checklist.md`)
  - Domain-specific focus (e.g., `$edukitai checklist ux`, `a11y`, `pedagogy`, `mobile`): `edukitai draft checklist <domain> --title "<Domain> Quality"` (`checklist/<domain>.md`).
- If appending to an existing checklist, **preserve all prior items** and continue numbering from the next `CHK###` ID.

### 2. Populate High-Signal `CHK###` Items

Every item MUST have a sequential ID (`CHK001`, `CHK002`, ...), a concise verifiable question or gate, and a traceability tag (`[Spec §...]`, `[LJ1]`, `[SC-W01]`, `[Constitution I]`, or `[Gap]`).

Cover all five gate categories:

1. **Design Spec Clarity (Pre-Build "Unit Tests for Requirements")**
   - Are the target learner journey (`LJ1`) and its Given/When/Then acceptance scenarios unambiguous and independently testable?
   - Are visual tokens (palette contrast, typography scale, desktop & 375px mobile layout) defined concretely instead of vague adjectives?
   - Are the exact interactive widget controls, feedback states, and 3-tier hint ladder specified?
   - Are mistake/error states, empty states, and preserved accepted features explicitly documented?
2. **Pedagogy & Interactivity**
   - Does Lesson 1 open with a clear intuitive hook instead of a wall of text?
   - Does the interactive concept explorer genuinely demonstrate cause-and-effect for this topic (not a decorative widget)?
   - Does the worked example let the learner inspect steps and understand *why* each step holds?
   - Does the active exercise provide graduated hints and misconception-specific feedback?
3. **Visual Craft & Responsive Layout**
   - Does the site exhibit a cohesive visual identity with clear hierarchy between explanation, interactive explorer, worked example, and exercise?
   - Does the layout work cleanly at both desktop (`≥ 1280px`) and mobile (`375px`) widths with zero horizontal overflow or overlapping controls?
4. **Accessibility & Keyboard Flow**
   - Can a learner complete `LJ1` end-to-end using keyboard only with visible focus rings?
   - Are semantic landmarks (`<main>`, headings, labels, `alt` text) and `aria-live` feedback announcements implemented?
5. **Technical, Link & Privacy Hygiene**
   - Does `edukitai audit` pass with 0 errors (and 0 unaddressed HIGH warnings)?
   - Are all links/assets strictly relative, `localStorage` keys course-scoped with a device-local note, and zero `.edukitai/private/` leaks present?

### 3. Checkbox Lifecycle Rules

- Leave newly generated items unchecked (`- [ ]`).
- During `commands/design.md` Mode A, evaluate and check off (`- [x]`) **Design Spec Clarity** items only after verifying `design.md` satisfies them.
- During `commands/review.md`, evaluate the remaining implementation categories against the **actual built code and live preview** — never check off an item from memory or assumption!

## Done When

- [ ] Checklist created or updated with numbered `CHK###` items traceable to `design.md` and the Constitution
- [ ] Unsatisfied items clearly left `[ ]` so `build.md` and `review.md` can close every gap
