# VARTA rendered blueprint and audit pages — implementation handoff

Date: 25 December 2026 (Asia/Kolkata)
Repository: https://github.com/ashubagri/Varta
Base main SHA: ecf93a3dcf4dc1733fd12355a6365f7a4d3dd25d
Branch: fix/render-blueprint-and-audit-pages-2026-12-25

## User issue
The Top Five Features navigation linked directly to two `.md` source files. The repository contains a root `.nojekyll` file, so GitHub Pages serves these Markdown files as source rather than converting them into designed site pages.

## Changes
- Added `national-product-blueprint.html`, a responsive VARTA document page that fetches and renders the existing blueprint Markdown in-browser.
- Added `evidence-completion-audit-2026-12-18.html`, the matching readable page for the 18-Dec-2026 execution delta.
- Updated `forgotten-shareholders-platform.html` navigation so the two menu items open the HTML pages.
- Kept both original Markdown research records unchanged and linked them as source documents.
- Used a dependency-free renderer; HTML is escaped before Markdown formatting, and link schemes are restricted to HTTP(S), fragments and relative paths. External links open with `noopener noreferrer`.
- Added loading and source-unavailable states, semantic article/main landmarks, skip link, responsive layout and reduced-motion support.

## Files
- `national-product-blueprint.html`
- `evidence-completion-audit-2026-12-18.html`
- `forgotten-shareholders-platform.html`

## Validation
- Source Markdown files fetched from main and retained unchanged.
- Navigation target strings checked before replacement.
- No external JavaScript/CDN dependency added.
- No investor personal data introduced.
- Automated GitHub Pages site-check and real-browser verification must run on the exact final PR head. No pass is claimed until that workflow completes.

## Change control
- Main was not modified.
- No merge or deployment performed.
- PR must remain Draft pending exact-head checks and user review.
- Base SHA is the freshly fetched current main SHA above.

## Remaining checks
1. Confirm both pages load on the deployed GitHub Pages site after an authorised merge/deployment.
2. Test document rendering for headings, nested lists, tables, links and code blocks on desktop/mobile.
3. Verify the two top navigation links and keyboard focus/skip-link behavior in a real browser.
4. If any Markdown construct is unsupported by the small renderer, improve it without introducing an unreviewed third-party dependency.
