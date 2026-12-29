# Website Design Contract — {{title}}

<!--
  WEBSITE DESIGN CONTRACT (SPEC-KIT STYLE):
  This document is the single source of truth for what the learning website must deliver,
  how it looks and behaves, and how every iteration improves it without regressing accepted work.
  Every Learner Journey (LJ) and Success Criterion (SC-W) must be independently verifiable.
-->

## Audience, pedagogy, and aesthetic direction

<!--
  - Target learner level and tone (e.g., visual interactive textbook, hands-on studio, guided lab)
  - Core pedagogical loop (Intuition -> Interactive Explorer -> Worked Example -> Active Exercise -> Transfer)
  - Aesthetic direction suited to the subject (avoid generic boilerplate templates)
-->

{{fill}}

## Prioritized learner journeys

<!--
  Define independently testable journeys in priority order (P1 = MVP first lesson).
  Include concrete Given / When / Then acceptance scenarios and edge states!

  ### LJ1 — [Core Lesson & Interactive Discovery] (Priority: P1 — MVP)
  - Goal: ...
  - Independent Test: ...
  - Acceptance Scenarios:
    1. Given ..., When ..., Then ...
    2. Given ..., When ..., Then ...
    3. Edge/Error state: Given an incorrect learner input, When submitted, Then ...

  ### LJ2 — [Guided Practice, Hint Ladder & Mastery Feedback] (Priority: P2)
  ...
-->

{{fill}}

## Visual design system and layout

<!--
  Specify concrete tokens and layout rules (not vague adjectives):
  - Color palette tokens (surface, ink, muted ink, primary accent, semantic success/warning/error with >=4.5:1 contrast)
  - Typography scale (display, body, code/math font stack, readable measure 60-72ch, line-height)
  - Layout structure & responsive breakpoints (desktop >=1024px, tablet, mobile 375px; zero horizontal overflow)
  - Visual anti-patterns explicitly banned (e.g., wall-of-text paragraphs, unstyled native inputs, cluttered chrome)
-->

{{fill}}

## Interactive learning mechanics and UI states

<!--
  Specify the exact interactive components that make learning click — NOT just a static quiz:
  - Interactive concept explorer / visualizer / simulator (inputs, live visual output, reset/presets)
  - Worked example stepper (revealable steps, "why this step?" annotations)
  - Active exercise & graduated hint ladder (Hint 1 nudge -> Hint 2 strategy -> Hint 3 worked scaffold)
  - Diagnostic feedback for common misconceptions (specific guidance per error class, not just "Wrong!")
  - UI states covered: initial/empty, active interaction, hint revealed, wrong attempt, mastery/completed, keyboard focus
-->

{{fill}}

## Accessibility and measurable website criteria

<!--
  Measurable, testable criteria (SC-W01, SC-W02, ...):
  - SC-W01: Complete LJ1 end-to-end using keyboard only (Tab, Enter, Space, Arrow keys) with visible focus rings.
  - SC-W02: Zero broken links/assets, zero console errors, zero placeholders via `edukitai audit`.
  - SC-W03: Readable and interactive at 375px mobile width without horizontal scrolling.
  - SC-W04: Learner progress persists across reload in course-scoped localStorage (explicitly noted as device-local).
-->

{{fill}}

## Preserved accepted features

<!--
  Explicit list of elements the learner liked or accepted in prior rounds.
  Future iterations MUST preserve every item listed here unless the learner explicitly asks to change it.
-->

{{fill}}

## Iteration and feedback log

<!--
  Append one entry per preview/review cycle:
  ### Iteration N — Revision `<short-digest>` (YYYY-MM-DD)
  - Preview method: (local preview / agent webview / optional URL)
  - Learner feedback: ...
  - Changes applied: ...
  - Verification: (`edukitai audit` result + self-audit summary)
  - Status: iterating | approved
-->

{{fill}}
