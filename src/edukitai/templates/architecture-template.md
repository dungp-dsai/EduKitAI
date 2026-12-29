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

## Preview, verification, and optional hosting

<!--
  - Automated check: `edukitai audit` (and `edukitai audit --strict`)
  - Local / agent preview: `edukitai preview` or native agent/IDE/ChatGPT preview resource
  - Optional sharing/deployment: `edukitai export` or `edukitai publish` only when learner explicitly asks
-->

{{fill}}
