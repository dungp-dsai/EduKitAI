# Publish — Deliver a Reachable Live Website (Any Available Host or Agent Resource)

Every learner review and iteration MUST happen on a **real, clickable, live/public website URL** — never an unreachable `localhost` / `127.0.0.1` address or a raw file path, and never forced onto GitHub Pages.

## Resource Priority Order (Detect & Use What's Available)

Inspect what live hosting or preview capability is available in the current environment and pick the fastest, cleanest reachable option (do **NOT** force GitHub Pages):

1. **Agent / Platform Built-In Live Preview or Hosted URL** — e.g., ChatGPT/Codex/IDE hosted preview URL, cloud sandbox public preview URL, or built-in live app publishing tool provided by the user's platform.
2. **Connected Cloud or Static Host** — e.g., Google Cloud Run, Vercel, Netlify, Cloudflare Pages, Surge, Fly.io, or any hosting CLI/plugin already authenticated in the environment.
3. **Live Public HTTPS Tunnel** — e.g., exposing `edukitai preview` through an authenticated HTTPS tunnel (Cloudflare Tunnel, ngrok, Tailscale Funnel, etc.) when no direct static host is configured.
4. **Optional GitHub Pages (Only If Explicitly Chosen)** — `edukitai publish --pages OWNER/REPO --revision <DIGEST>` only when the learner specifically asks to use GitHub Pages.

**Forbidden**:
- Never give the learner `http://localhost:...`, `http://127.0.0.1:...`, `http://0.0.0.0:...`, or `file://...` as the review URL. (`edukitai publish --url` explicitly rejects loopback URLs.)
- Never push to the EduKitAI toolkit repository or upload `.edukitai/private/` or the workspace root.

## Execution Steps

### 1. Pre-Publish Audit & Privacy Gate

- Run `edukitai check`, `edukitai audit --json`, and `edukitai revision`.
- Require `edukitai audit` to pass with 0 errors. Verify `site/<course>/` contains zero personal learner data, private answers, API keys, or secrets.
- Confirm with the learner if deploying to a public internet URL for the first time (explain that static files under `site/<course>/` will be viewable at that URL, while `.edukitai/private/` stays strictly private). Reuse the same live destination across subsequent iterations so the learner keeps one consistent URL.

### 2. Deploy & Verify Reachability

- Deploy ONLY the clean static directory `site/<course>/` (never the workspace root) using the highest-priority live resource available above.
- **Verify the live URL before sharing**: confirm the URL returns HTTP 200 with the expected `index.html` and sibling assets (CSS/JS) and is reachable without a broken redirect or unexpected login wall.
- If no hosting/preview tool is connected yet in the environment, tell the learner clearly which live hosting/preview resource is missing and ask which one they want to connect — do **not** fall back to a broken `localhost` link.

### 3. Record the Live URL & Revision

- Run:
  ```sh
  edukitai publish --url "<LIVE_URL>" --revision "<DIGEST>" --provider "<provider-name>"
  ```
  (Or, only if the learner chose GitHub Pages: `edukitai publish --pages OWNER/REPO --revision "<DIGEST>"`.)
- Draft/update `deployment.md` via `edukitai draft deployment --title "<Course Title>"` recording the revision digest, provider, live URL, verification result, and rollback/update note, then run `edukitai validate deployment`.

### 4. Hand Off to Learner Review

- Return the verified clickable live URL and continue immediately into `commands/design.md` **Mode B** (Step 1) so the learner can test the site and iterate!

## Done When

- [ ] `edukitai audit` passed with 0 errors and zero private data leaks
- [ ] `site/<course>/` is deployed to a real reachable live/public URL (never `localhost`) using the best available agent/hosting resource
- [ ] Live URL verified returning HTTP 200 and expected assets
- [ ] Recorded via `edukitai publish --url ... --revision <DIGEST>` and `deployment.md` validated
- [ ] Handed off to `commands/design.md` Mode B with the live URL
