# Progress — Completion vs. Mastery Report

Provide an honest, evidence-based snapshot comparing planned lessons, website readiness, assisted practice, and independent mastery.

## Execution Steps

1. Run `edukitai course`, `edukitai progress`, and `edukitai onboarding --json`.
2. Read `roadmap.md`, `progress.json`, and recent session/assessment notes.
   - If no attempt data exists yet, say so clearly and offer a quick diagnostic or the next onboarding step.
3. Draft/update `progress.md` via `edukitai draft progress --title "<Course Title>"` with:
   - **Completion vs. Mastery**: Separate `planned` / `active` / `done` counts from independent assessment passes vs assisted practice.
   - **Evidence References**: Cite actual assessment/attempt entries — never alter grades or guess unrecorded browser activity.
   - **Unassessed Areas & Gaps**: Highlight weak skills or prerequisites needing transfer checks.
   - **One Concrete Next Action**: Recommend a specific `$edukitai learn <lesson-id>`, `$edukitai practice <lesson-id>`, `$edukitai assess <lesson-id>`, or `$edukitai design` website improvement.
4. Run `edukitai validate progress`.

## Done When

- [ ] `progress.md` updated with honest counts, actual evidence references, and clear gaps
- [ ] `edukitai validate progress` passed and one concrete next action recommended
