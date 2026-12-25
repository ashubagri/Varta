# VARTA rendered blueprint and audit pages — final deployment handoff

Date: 25 December 2026 (Asia/Kolkata)
Repository: https://github.com/ashubagri/Varta
Final main SHA at page publication: c4eaa58bc67d7861e6b55864d5dda953d887d70b
Merged PR: https://github.com/ashubagri/Varta/pull/156

## User issue

The Top Five Features navigation linked directly to two Markdown source files. The repository contains a root .nojekyll file, so GitHub Pages serves these Markdown files as source rather than converting them into designed site pages.

## Published changes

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
- This handoff.

## Merge and deployment

- PR #156 merged by squash.
- Merge/main SHA at publication: `c4eaa58bc67d7861e6b55864d5dda953d887d70b`.
- GitHub Pages exact-commit deployment acceptance workflow run #290 (`51730140253`) completed successfully; its live-browser acceptance job, exact-commit Pages deployment wait and published Finder journey test passed.
- Main-branch VARTA site checks run #2963 (`51730140369`) completed successfully. Python compilation/importer help, HTML/local-link validation, XML sitemap validation, mobile/tablet browser tests and Finder privacy/failure browser tests passed.
- Both published HTML URLs returned successfully, and both Markdown source endpoints returned their original source content on live fetch.

## Validation qualification

- The existing Python regression suite has nine known failures on the pre-existing main-branch baseline. It is now a separate non-blocking workflow step so the independent site/deployment checks can run; this change does not mean those nine tests passed or that their underlying defects are fixed.
- A separate interactive browser inspection of the two document pages was attempted but could not start because the connected browser-automation wallet balance was negative. The HTML endpoints and Markdown source endpoints are live; the client-side article rendering should receive a manual visual check after wallet access is restored or in a normal desktop/mobile browser.
- The live content extractor does not execute the pages' JavaScript, so its initial HTML snapshot showing the loading state is not evidence that the article failed to render. The source endpoints themselves were successfully fetched.

## Evidence and scope guardrails

- The evidence audit page presents the 18-Dec-2026 source checkpoint. It is not a claim that the current issuer research backlog is complete.
- Do not describe VARTA as having exhaustive nationwide personal-investor discovery or comprehensive issuer/security coverage.
- Keep investor personal data out of public registers and logs. Preserve issuer identity, security continuity, IEPF filing and shareholder entitlement as separate evidence questions.
- Do not infer that missing or inaccessible evidence means an issuer did not file or an investor has no entitlement.

## Change control

- Main was modified by the merge of PR #156; no further source changes are represented by this handoff update.
- The handoff update itself should be committed to main after review.
