# Architecture — {{title}}

<!--
  TECHNICAL PLAN (SPEC-KIT STYLE):
  Map the Website Design Contract (design.md) into concrete files, modules, state contracts,
  and build/preview commands. Keep source clean and output static assets to site/<course>/.
-->

## Runtime, stack, and build command

<!--
  Default for fast, zero-friction agent & browser previews:
  Self-contained semantic HTML5 + modern CSS (custom properties, Grid/Flexbox) + vanilla ES modules JS
  with relative URLs — zero build step required unless a framework adds clear value.
  If a bundler/framework is chosen, specify the exact build command that outputs static files to site/<course>/.
-->

{{fill}}

## File structure and module boundaries

<!--
  List exact files under site/<course>/ (and src/ if separate) with each file's responsibility:
  - site/<course>/index.html — semantic app shell & primary learning experience
  - site/<course>/styles.css — design tokens, layout, components, responsive rules
  - site/<course>/app.js — state management, navigation, exercise & hint engine
  - site/<course>/widgets/... — interactive concept visualizer / simulator modules
-->

{{fill}}

## Public output, relative paths, and storage contract

<!--
  - Output directory: site/<course>/ with strictly relative paths (./styles.css, ./app.js)
  - Device-local browser storage key prefix: e.g., `edukitai:<course>:v1`
  - Exact JSON schema stored in localStorage (completed lessons, exercise states, notes)
  - Privacy guarantee: zero files or secrets from .edukitai/private/ ever copied into site/<course>/
-->

{{fill}}

## Local QA and live website delivery

<!--
  - Automated audit: `edukitai audit` (and `edukitai audit --strict`)
  - Agent-only local QA: `edukitai preview` (never shared as the learner's review link)
  - Live reachable URL: publish `site/<course>/` via the agent/platform's best available live
    preview or cloud/static host (ChatGPT/Codex/IDE hosted preview, Cloud Run, Vercel, Netlify,
    Cloudflare Pages, or HTTPS tunnel — no hardcoded GitHub Pages) and record via
    `edukitai publish --url <LIVE_URL> --revision <DIGEST> --provider <PROVIDER>`.
-->

{{fill}}
