# Publish — Optional Static Export or Public Hosting

**Publishing is strictly OPTIONAL.** Learners never need GitHub Pages or public hosting to preview, iterate on, approve, or learn from their course website. Run this command **only** when the learner explicitly asks to export or share their site publicly.

## Execution Steps

### 1. Confirm Destination & Privacy Consent

- Run `edukitai onboarding --json` and `edukitai audit`. Require a clean audit before exporting or publishing.
- Offer the learner clear sharing options (if they did not specify one):
  - **Option A — Clean Static Export (`edukitai export`)**: Produces a self-contained static directory ready to drop onto any host (Netlify, Vercel, Cloudflare Pages, university/personal server, or local archive) with zero GitHub requirement.
  - **Option B — GitHub Pages (`edukitai publish --pages OWNER/REPO --revision DIGEST`)**: Deploys `site/<course>/` to a dedicated `edukitai-pages` branch of a learner-chosen public GitHub repository.
- Before any public upload, explicitly remind the learner that everything in `site/<course>/` (and Git history if using Pages) becomes publicly readable, and confirm consent. Never upload `.edukitai/private/`, learner records, or personal keys.

### 2. Audit & Execute Chosen Option

- Inspect `site/<course>/` and run `edukitai check`, `edukitai audit --strict` (resolve or confirm any warnings), and `edukitai revision`.
- **If Static Export**:
  - Require learner approval (`edukitai approve <DIGEST>`) if not yet approved, then run `edukitai export` and return the exported directory path.
- **If GitHub Pages**:
  - Verify `gh auth status` and agree on a dedicated initialized public repository (`OWNER/REPO`) — never push to the EduKitAI toolkit repository or upload the workspace root.
  - Run `edukitai publish --pages OWNER/REPO --revision <DIGEST>`.
  - Require successful unauthenticated verification of the deployed page and assets. If hosting access is missing, explain precisely what permission is needed and offer Static Export as an instant alternative.

### 3. Record Deployment

- Draft/update `deployment.md` via `edukitai draft deployment --title "<Course Title>"` with the revision digest, destination/URL, verification check, and rollback steps.
- Run `edukitai validate deployment` and return the resulting export path or live public URL.

## Done When

- [ ] Explicit learner consent confirmed for the chosen export/hosting destination
- [ ] `edukitai audit` passed with zero private leaks
- [ ] Export path or verified public URL recorded in `deployment.md` and shared with the learner
