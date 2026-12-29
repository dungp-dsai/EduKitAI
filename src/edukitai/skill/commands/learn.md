# Learn — Guided Interactive Lesson

Teach one focused topic in small, active steps grounded in the course's approved learning website.

## Execution Steps

1. **Readiness Gate**: Run `edukitai onboarding --json`.
   - If `status != "ready"`, follow `SKILL.md` routing to finish building, auditing, or approving the site first (never tutor over a broken/unapproved onboarding state).
2. **Select & Open Lesson**:
   - Pick the requested topic or next unmet prerequisite from `roadmap.md` and `progress.json`.
   - Open or create the lesson draft via `edukitai draft lesson <lesson-id> --title "<Title>"` using its stable lowercase ID.
   - Mark active with `edukitai record <lesson-id> active`.
3. **Diagnostic First**:
   - Ask one short diagnostic question (referencing the site's visual/interactive explorer for this lesson when available) and **wait** for the learner's response.
4. **Adaptive Teaching Loop**:
   - Teach in short chunks using concrete examples and invite the learner to test ideas on their learning website.
   - After each learner response, contrast their reasoning with the worked example, clarify misconceptions directly, and ask for transfer to a fresh context.
   - If the learner wishes the website had a clearer diagram, extra slider, or new exercise for this concept, offer to jump into `$edukitai design` to add it cleanly via the iteration loop!
5. **Completion & Handoff**:
   - Mark `edukitai record <lesson-id> done` **only** when the lesson's pass criterion is demonstrated by the learner.
   - Log evidence and next action in a private session note (`edukitai draft session <session-id> --title "..."`), validate completed drafts, and offer `$edukitai practice <lesson-id>`.

## Done When

- [ ] Lesson tracked with `edukitai record <lesson-id> active` (and `done` only on demonstrated success)
- [ ] Learner actively reasoned and transferred the concept rather than passively reading
- [ ] Session evidence recorded and `$edukitai practice` offered as the next step
