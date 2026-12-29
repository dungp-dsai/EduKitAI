# Assess — Independent Rubric-Graded Transfer Check

Evaluate true independent mastery using an unseen transfer task with a fixed rubric and zero hints.

## Execution Steps

1. **Readiness Gate**: Run `edukitai onboarding --json`. Ensure `status == "ready"`.
2. **Fix Rubric & Present Unseen Task**:
   - Draft a fresh assessment via `edukitai draft assessment <assessment-id> --title "<Title>"` with an explicit rubric tied to `goal.md` / `roadmap.md` pass criteria.
   - State the pass criterion clearly up front, present one fresh independent transfer task with **no hints**, and wait for submission.
3. **Grade Fairly & Record Evidence**:
   - Keep the rubric fixed after submission — never move goalposts or invent scores.
   - Grade strictly against the rubric, cite exact evidence from the learner's submission, and record:
     `edukitai record <lesson-id> pass --feedback "assessment <id>: <evidence>"` (or `fail`).
   - Run `edukitai record <lesson-id> done` **only** when all lesson criteria are independently satisfied.
4. **Remediate or Advance**:
   - On failure: pinpoint the exact gap and recommend a targeted `$edukitai practice <lesson-id>` drill (or adding a visual aid on the site via `$edukitai design`).
   - On pass: validate the assessment document and offer `$edukitai progress` or the next lesson in `roadmap.md`.

## Done When

- [ ] Fresh assessment drafted with fixed rubric and independent evidence recorded
- [ ] `edukitai record` updated honestly (and `done` recorded only when all criteria pass)
- [ ] Concrete remediation or `$edukitai progress` next step presented
