# Practice — Targeted Exercises & Graduated Hints

Strengthen mastery on a requested topic or weak skill with calibrated exercises, a private 3-tier hint ladder, and evidence-backed attempt tracking.

## Execution Steps

1. **Readiness Gate**: Run `edukitai onboarding --json`. Ensure `status == "ready"`.
2. **Select & Draft Exercise**:
   - Choose the requested lesson ID or weakest skill from `edukitai progress` and `roadmap.md`.
   - Draft an exercise via `edukitai draft exercise <exercise-id> --title "<Title>"` with an explicit pass criterion and a 3-tier private hint ladder (Hint 1: concept nudge, Hint 2: strategy/setup, Hint 3: partial scaffold). Keep answers private.
3. **Present & Wait**:
   - Present one appropriately challenging problem (referencing the course website's interactive tools if useful) and wait for the learner's attempt.
4. **Coach & Record Evidence**:
   - Give graduated hints one tier at a time before revealing a solution. Clearly separate assisted from independent work.
   - Explain feedback with specific evidence from the learner's attempt.
   - For each graded attempt, record `edukitai record <lesson-id> pass --feedback "<specific evidence>"` or `fail --feedback "<specific misconception>"`.
5. **Next Step**: Offer a fresh transfer variant, a website exercise upgrade via `$edukitai design`, or `$edukitai assess <lesson-id>`.

## Done When

- [ ] Exercise drafted with explicit pass criterion and private hint ladder
- [ ] Attempt graded with concrete evidence via `edukitai record` (pass/fail + `--feedback`)
- [ ] Next variant or `$edukitai assess` offered
