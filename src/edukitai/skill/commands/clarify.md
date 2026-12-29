# Clarify — Structured Ambiguity Resolution

Detect and resolve high-impact ambiguities in `goal.md` or `design.md` before building or redesigning, then write every decision directly back into the affected document.

## Execution Steps

### 1. Load Active Context

- Run `edukitai course` and read `goal.md`, `design.md`, `roadmap.md`, and `profile.md` (whichever exist).
- Never ask about facts already answered in the conversation or saved documents.

### 2. Perform Structured Ambiguity Scan (Internal Coverage Map)

Scan these 9 categories and mark each **Clear**, **Partial**, or **Missing** internally (do not dump the raw map unless 0 questions are needed):

1. **Learning Outcomes & Mastery**: concrete skills the learner wants to demonstrate independently.
2. **Starting Level & Prerequisites**: current experience vs confidence; gaps to bridge vs skip.
3. **Session Flow & Pacing**: ideal 10–30 min loop (intuition → explorer → worked example → exercise).
4. **Interactive Mechanics**: what domain-specific interactive tool makes the concept click (live graph, code/math sandbox, step-by-step simulator, visual diagram, flashcards, case debugger).
5. **Feedback & Hint Philosophy**: graduated hints vs immediate explanation; strict grading vs coaching tone.
6. **Visual & Aesthetic Direction**: mood, density, light/dark preference, textbook vs studio vs playful lab feel.
7. **Device & Accessibility**: primary device (desktop/laptop/mobile), keyboard/screen-reader or font-size needs.
8. **Scope & Exclusions**: what belongs in Lesson 1 MVP vs later milestones vs out of scope.
9. **Preview & Sharing**: default to fast local/agent preview; note whether public hosting is even desired later.

### 3. Build Prioritized Question Queue (Max 5 Questions Total)

- Rank candidate questions by **Impact × Uncertainty**.
- Keep **only** questions whose answers materially change the curriculum, interactive website mechanics, visual direction, or acceptance criteria.
- Use smart, well-documented defaults for minor details instead of interrogating the learner.
- Never reveal future queued questions in advance.

### 4. Sequential Questioning Loop (ONE Question at a Time)

Ask **EXACTLY ONE** question per turn. Every question MUST follow this quality contract:

- Lead with `**Question:** <full interrogative ending with ?>` — never use a cryptic label or section heading as the question.
- Immediately add one plain-language `**Why it matters:**` line explaining how the answer shapes the website or learning session.
- Analyze the options and state your best default prominently:
  `**Recommended:** Option [X] — <1–2 sentence rationale tailored to their goal>`
- Render 2–4 distinct, mutually exclusive options in a clean Markdown table:

  | Option | Description | Learning / Website Tradeoff |
  | --- | --- | --- |
  | A | Concrete option A | What this enables / trades off |
  | B | Concrete option B | What this enables / trades off |
  | C | Concrete option C | What this enables / trades off |

- End with: `Reply with an option letter (e.g. "A"), say "recommended" to accept my suggestion, or describe your own preference.`

Stop the loop early if:
- All high-impact ambiguities are resolved, OR
- The learner says "done", "proceed", or "just build it" (document reasonable defaults for remaining items), OR
- You reach 5 asked questions.

### 5. Atomic Integration After Each Answer

Immediately after each accepted answer:
1. Record `- Q: <question> -> A: <decision>` under `## Clarifications` → `### Session YYYY-MM-DD` in the target document (`goal.md` or `design.md`).
2. Update the relevant substantive section (outcomes, learning flow, learner journeys, visual system, or constraints) so the document is the clean single source of truth.
3. Replace or delete any contradictory earlier wording or `[NEEDS CLARIFICATION: ...]` markers — never leave conflicting statements behind.

### 6. Validate & Resume

- Verify no unresolved `[NEEDS CLARIFICATION` markers remain in the sections just clarified.
- Briefly summarize what was locked in (1–3 bullets) and resume the interrupted workflow (`goal.md`, `design.md`, or `roadmap.md`) automatically.

## Done When

- [ ] All high-impact ambiguities resolved or explicitly defaulted with rationale
- [ ] Every answer written into `## Clarifications` and applied to the affected sections without contradictions
- [ ] Interrupted workflow resumed immediately
