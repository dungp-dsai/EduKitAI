# Review — Self-Audit & Automatic Convergence Loop

Assess the actual built website in `site/<course>/` against `goal.md`, `design.md`, `architecture.md`, `tasks.md`, `checklist.md`, and the Learning Website Constitution. Close every CRITICAL and HIGH gap automatically in a structured **Audit → Append Convergence Tasks → Fix → Re-Audit** loop (up to **3 self-iteration rounds**) BEFORE presenting the website to the learner.

**Core Discipline**: Completion claims in `tasks.md` are **not** evidence. Inspect the actual HTML/CSS/JS files, CLI audit output, and live rendered behavior every single round.

## Execution Loop (Up to 3 Automatic Convergence Rounds)

Start at `Round = 1`.

### Step 1: Deterministic CLI Audit

Run:

```sh
edukitai audit --json
```

Inspect every returned error and warning:
- Broken links/assets, unsafe paths, JS syntax errors, placeholder text (`Lorem ipsum`, `{{fill}}`, `[NEEDS CLARIFICATION]`), missing `<title>`/`viewport`/`alt` → **CRITICAL / HIGH** findings.
- `no-interactivity` warning → **HIGH** finding (violates Constitution Principle I).
- `root-relative-path`, `missing-main`, `missing-h1`, `missing-lang`, `unfinished-copy`, `open-tasks` → **MEDIUM** (or **HIGH** if blocking usability).

### Step 2: Local QA & Behavioral Verification (Agent-Only)

Verify the actual site behavior before publishing to a live URL (never judge solely by reading code when runtime checks are available):
- Start a temporary local QA server (`edukitai preview --port 0`) or open the site in an available headless/browser inspection tool for your own verification. **Do NOT share this `localhost` URL with the learner.**
- Verify:
  1. Page loads with HTTP 200 and zero console/runtime errors; all CSS/JS/media assets resolve.
  2. Every `LJ1` Given/When/Then acceptance scenario in `design.md` actually works end-to-end:
     - Interactive concept explorer updates visibly on user input.
     - Worked example stepper reveals steps and rationales.
     - Active exercise reacts differently to a wrong answer (misconception-specific feedback + graduated hints) vs a correct answer (mastery state + localStorage persistence across reload).
  3. Layout & visual craft on desktop (`~1280px`) and mobile (`~375px`): readable typography, strong contrast, clear spacing, zero horizontal overflow, zero clipped/overlapping elements.
  4. Keyboard navigation: Tab order, Enter/Space activation, visible focus outlines, accessible labels.
  5. **Regression Check**: Every item listed under `## Preserved accepted features` in `design.md` still works as agreed.
- Stop the temporary local QA server after inspecting.

### Step 3: Grade Against the 6-Dimension Learning Website Rubric

Build an Intent Inventory from `design.md` (`LJ#`, acceptance scenarios, visual tokens, interactive mechanics, `SC-W##`) and grade the actual site across all 6 dimensions:

1. **Pedagogical Effectiveness**: Real domain intuition, worked example, active exercise, graduated hints — zero filler or textbook walls-of-text.
2. **Interactive Utility**: Interactive widget genuinely clarifies the concept and gives immediate meaningful feedback.
3. **Visual Craft & Hierarchy**: Intentional subject-fit styling, balanced spacing, crisp hierarchy, unmistakable distinction between explanation / explorer / exercise / feedback.
4. **Spec & Journey Coverage**: Every P1 acceptance scenario and preserved accepted feature works cleanly.
5. **Accessibility & Responsiveness**: Semantic HTML, contrast, keyboard operability, ARIA feedback, clean 375px mobile fit.
6. **Technical & Privacy Hygiene**: `edukitai audit` passes, clean relative URLs, scoped `localStorage`, zero private leaks.

Update checkboxes (`[x]` / `[ ]`) in `checklist.md` honestly to match what you observed — toggle only changed items.

### Step 4: Classify Gaps & Produce Compact Findings Table

Classify every concrete gap by **Gap Type**:
- `broken` — runtime error, syntax bug, dead control, broken link/asset, layout overflow.
- `missing` — required journey, interactive widget, hint tier, or state absent.
- `partial` — exists but incomplete (e.g., generic "Wrong!" instead of diagnostic feedback, or only 1 hint instead of 3).
- `contradicts` — conflicts with `design.md`, `Preserved accepted features`, or the Constitution.
- `low-craft` — technically works but feels generic, cramped, low-contrast, wall-of-text, or clunky to learn with.

Assign **Severity**:
- **CRITICAL**: Constitution violation, `edukitai audit` error, broken P1 core flow, privacy leak, or regression of a preserved feature.
- **HIGH**: Missing/partial P1 acceptance scenario, weak/static interactivity (`no-interactivity`), generic/unhelpful exercise feedback, mobile overflow, or noticeably low visual craft.
- **MEDIUM**: Minor visual polish, secondary edge-case state, non-blocking warnings.
- **LOW**: Small wording or micro-polish improvements.

Output a compact summary table internally/in-session:

| ID | Gap Type | Severity | Source | Evidence | Fix Needed |
| --- | --- | --- | --- | --- | --- |
| F1 | partial | HIGH | design.md LJ1/AC3 | Wrong input shows "Try again" with no misconception hint | Add misconception checks + 3-tier hint ladder in `site/<course>/app.js` |

### Step 5: Converge or Loop

- **If 0 CRITICAL and 0 HIGH findings AND `edukitai audit` passed**:
  - Do **NOT** modify `tasks.md` with an empty header.
  - Report: **Converged (Round R)** with checklist pass count and `edukitai audit` digest.
  - Hand off immediately to `commands/publish.md` (to publish to a real reachable live URL — never `localhost`) and then `commands/design.md` **Mode B**!

- **If ANY CRITICAL or HIGH finding exists (or `edukitai audit` failed)**:
  - If `Round <= 3`:
    1. **Append-Only Convergence Phase**: Scan the highest existing `T###` ID and Phase number `N` in `tasks.md`. Append `## Phase N+1: Convergence (Round R)` with one traceable task per CRITICAL/HIGH finding (CRITICAL first):
       ```markdown
       - [ ] T042 [CRITICAL] Fix <concrete issue> in <exact file path> per <source-ref> (<gap-type>)
       ```
       Never delete, reorder, or renumber existing tasks.
    2. **Execute & Verify**: Immediately implement every appended task via `commands/build.md`, marking each `- [x]` as completed.
    3. Increment `Round` and **return to Step 1**!
  - If `Round > 3` and CRITICAL/HIGH blockers still remain:
    - Do not silently pretend it converged. Summarize the exact remaining findings, what was tried, and ask the learner how they want to proceed.

## Done When

- [ ] `edukitai audit` passes with 0 errors and records the audited revision in `reviews.json`
- [ ] Local QA behavior, visual craft, mobile/keyboard usability, and preserved features inspected honestly
- [ ] `checklist.md` updated to reflect verified state
- [ ] Either converged (0 CRITICAL / 0 HIGH) and handed off to `commands/publish.md` → `commands/design.md` Mode B, OR remaining blockers transparently reported after 3 rounds
