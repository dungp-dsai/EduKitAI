# Design — Website Design Contract & Multi-Round Learner Iteration Loop

This command has two modes:
- **Mode A (Pre-Build Specification)**: Create or overhaul the Website Design Contract (`design.md`) before building.
- **Mode B (Live Preview & Iteration Loop)**: Present the converged website to the learner using their available agent/local preview resource, gather feedback, diagnose vague critiques into concrete upgrades, and loop cleanly until the learner approves.

Check `edukitai onboarding --json` first:
- If `status == "not_built"` (or `design.md` is still unfilled) → run **Mode A**, then automatically chain `checklist.md` → `tasks.md` → `build.md` → `review.md` → **Mode B**.
- If `status == "needs_audit"` → run `commands/review.md` first so the learner never reviews an unaudited build, then enter **Mode B**.
- If `status` is `"awaiting_feedback"` or `"ready"` (and the learner is reviewing or requesting changes) → run **Mode B**.

---

## Mode A: Author the Website Design Contract (Before Building)

1. Read `goal.md`, `roadmap.md`, and `profile.md`. Open `design.md` via `edukitai draft design --title "<Course Title>"`.
2. Specify every section concretely — **ban vague adjectives** like "modern", "clean", "nice", or "interactive" without measurable definitions:
   - **Audience, Pedagogy & Aesthetic Direction**: Pick a distinctive visual identity tailored to the subject (e.g., editorial textbook, dark-room lab console, tactile studio notebook, geometric canvas). Define the exact 5-step lesson cadence: *Hook/Intuition → Interactive Explorer → Worked Example Stepper → Active Exercise with Graduated Hints → Transfer Check*.
   - **Prioritized Learner Journeys (`LJ1` P1 MVP, `LJ2` P2, `LJ3` P3)**:
     - `LJ1` MUST cover the complete Lesson 1 learning experience end-to-end.
     - Each journey MUST include **Why this priority**, **Independent Test**, and **3+ Given / When / Then acceptance scenarios** including at least one **mistake/edge state** (e.g., wrong answer triggers misconception-specific feedback + Hint 1, not a generic "Incorrect").
   - **Visual Design System & Layout**:
     - Explicit CSS custom property tokens (`--bg`, `--surface`, `--ink`, `--muted`, `--accent`, `--success`, `--warn`, `--error`) with ≥ 4.5:1 contrast.
     - Typography scale (display, headings, body 16–18px, `60–72ch` measure, monospace/math font).
     - Desktop (≥ 1024px) and mobile (375px) layout rules with zero horizontal overflow.
     - Explicit anti-patterns banned for this course.
   - **Interactive Learning Mechanics & UI States**:
     - Design at least one **domain-specific interactive concept explorer** (e.g., interactive SVG/Canvas visualization, live parameter sliders, step-by-step trace/debugger, manipulable diagram, interactive playground) that directly builds intuition for Lesson 1.
     - Design the **worked example stepper** (step reveal + "why?" explanation) and **active exercise** (3-tier graduated hint ladder + diagnostic feedback for likely misconceptions).
     - Specify every UI state: initial, interacting, hint revealed, wrong attempt, mastery/completed, and keyboard focus.
   - **Accessibility & Measurable Website Criteria (`SC-W01`, ...)**: Keyboard-only completion, `edukitai audit` pass, 375px mobile legibility, course-scoped `localStorage` persistence.
   - **Preserved Accepted Features**: Initially record core learner preferences from `goal.md`.
   - **Iteration and Feedback Log**: Record `Iteration 0 — Initial Design Contract`.
3. **Spec Quality Self-Check (Max 2 Refinements)**:
   - Run `commands/checklist.md` (Design Spec Clarity section) against `design.md`.
   - Fix any vague, untestable, or missing-state items immediately.
   - Run `edukitai validate design`.
4. Proceed directly to `commands/tasks.md` → `commands/build.md` → `commands/review.md`.

---

## Mode B: Live Preview & Multi-Round Learner Iteration Loop

Never rush the learner out of this loop. Great learning websites are shaped through real feedback cycles!

### Step 1: Present the Converged Site via Agent-Native Preview

1. Verify `edukitai onboarding --json` shows `audited: true` for the current revision. If not, run `commands/review.md` first.
2. Make the site immediately viewable using the best preview resource available in the user's environment (do **NOT** require GitHub Pages):
   - Start or point to local preview (`edukitai preview --port <PORT>`) if the user/agent has a local browser or preview pane, OR
   - Surface the site via the agent/IDE/ChatGPT preview/webview/artifact resource, OR
   - Share the live URL if the learner previously chose to publish (`edukitai publish`).
3. Give the learner a crisp **Review Brief**:
   - **What's Ready** (2–3 bullets mapping directly to their agreed learning flow and Lesson 1 interactive explorer).
   - **60-Second Guided Walkthrough** (3 exact actions to try: e.g., *"1. Drag the X slider to see Y change, 2. Step through the worked example, 3. Deliberately enter a wrong answer in the practice box to test the hint ladder"*).
   - **Ask for Targeted Feedback**:
     > *How does this feel to learn with? Tell me anything you want to improve — visuals, layout, explanation clarity, interactivity, difficulty, or pacing — or let me know if you're happy with it and ready to start learning!*
4. **Wait for the learner.** Never infer approval from silence.

### Step 2: Diagnose & Translate Learner Feedback

When the learner replies with feedback (instead of explicit approval):

1. **Log the feedback** via `edukitai feedback "<concise summary of learner feedback>"`.
2. **Handle concrete vs. vague feedback intelligently**:
   - **Concrete request** (e.g., *"make the graph bigger, add dark mode, and show step-by-step algebra hints"*): Confirm the exact changes and move immediately to Step 3.
   - **Vague or emotional critique** (e.g., *"looks boring"*, *"feels overwhelming"*, *"too simple"*, *"doesn't help me understand"*):
     - Diagnose the specific UX/pedagogical cause in the current site.
     - Present **2–3 concrete redesign directions** in a Spec-Kit table with a **Recommended** option (one focused question, never an interrogation):

       `**Recommended:** Option [A] — <why this directly solves their critique>`

       | Option | Concrete Redesign Direction | How It Changes Your Session |
       | --- | --- | --- |
       | A | ... | ... |
       | B | ... | ... |
       | C | ... | ... |

     - Wait for their choice (or proceed with their custom preference).

### Step 3: Update Contract → Append Delta Tasks → Rebuild → Self-Converge

1. **Protect Accepted Work**: Before editing, review `## Preserved accepted features` in `design.md` and add anything the learner praised in this round. Never regress preserved features.
2. **Update `design.md`**:
   - Update the affected design sections (visual tokens, learner journeys, interactive mechanics) cleanly.
   - Append a new entry under `## Iteration and feedback log` (`### Iteration N — Revision <digest>`) capturing feedback, chosen changes, and preserved elements.
3. **Append Delta Tasks to `tasks.md`** (APPEND-ONLY — never delete or renumber prior tasks):
   - Add `## Phase N: Iteration K — <short focus>` at the bottom of `tasks.md` with sequential `T###` tasks referencing exact files and `design.md` sections, plus a regression-check task for preserved features.
4. **Rebuild & Run Convergence Self-Audit**:
   - Execute the new phase via `commands/build.md` (marking each new task `[x]`).
   - Run `commands/review.md` (`edukitai audit` + live inspection + regression check + convergence loop up to 3 rounds).
5. **Present Before/After Diff & Loop Back to Step 1**:
   - Show a compact **What Changed (Iteration K)** summary: what was upgraded, what accepted features were preserved, and what to try in the updated preview.
   - Repeat Mode B as many rounds as needed — even after a previous approval if the learner wants to refine the site later!

### Step 4: Explicit Approval & Smooth Transition to Learning

Only when the learner explicitly confirms satisfaction with the **current** previewed version:
1. Get the exact digest with `edukitai revision` and run `edukitai approve <DIGEST>`.
2. Update the latest entry in `design.md`'s Iteration Log to `Status: approved` and record any newly loved features in `## Preserved accepted features`.
3. Present the concrete next step: `$edukitai learn <first-lesson-id>` (or start Lesson 1 immediately if they asked), and mention that they can refine the site anytime with `$edukitai design` or optionally share/deploy it anytime with `$edukitai publish`.

## Done When

- [ ] Mode A: `design.md` validated with concrete Learner Journeys, Visual System, Interactive Mechanics, and Measurable Criteria
- [ ] Mode B: Learner reviewed a converged live preview; every feedback round logged via `edukitai feedback`, updated in `design.md`, tracked as append-only tasks, rebuilt, and re-audited via `review.md`
- [ ] On explicit approval: `edukitai approve <DIGEST>` succeeded and learner has a clear next action
