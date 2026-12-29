# Init — Learner Profile Setup

Capture the learner's background, preferences, and constraints so every course, website design, and tutoring session adapts to them from turn one.

## Execution Steps

1. Open `.edukitai/private/profile.md` via `edukitai draft profile --title "Learner Profile"`. Reuse any answers already supplied in the user's message.
2. Ask **one focused question at a time** (at most 4 total) covering any missing areas, offering a concise default/recommended option when helpful:
   - **Background & prerequisites** (distinguish prior hands-on experience from self-confidence)
   - **Preferred language & accessibility** (reading language, visual/keyboard/pace preferences)
   - **Learning & feedback style** (visual interactive explorer vs hands-on coding/math drills vs Socratic Q&A; gentle coaching vs concise direct critique)
   - **Schedule & device** (typical session length, desktop vs mobile)
3. Summarize the profile and confirm before overwriting established preferences.
4. Save into `.edukitai/private/profile.md`, run `edukitai validate profile`, and suggest a concrete next command such as `$edukitai goal Learn calculus for optimization`.

## Done When

- [ ] `.edukitai/private/profile.md` populated and passing `edukitai validate profile`
- [ ] Learner confirmed any changed preferences and received a concrete `$edukitai goal` next step
