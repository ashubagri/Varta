# VARTA execution log — 17 December 2026: normalized lifecycle feed UI

## Live repository inspection
- Inspected the current exchange lifecycle JSON schema, company-history-tracker.html, existing evidence regression tests and progress log on the default branch.
- Confirmed the schema existed but the tracker rendered only legacy free-text lifecycle classifications; no schema-gated normalized event collection was wired into the page.
- Checked workflow runs for prior commit e739660f00f2bcc66258fba5e6636273000468d8: site checks failed (run 49932692212); GitLab mirror succeeded (run 49932692219). This failure predates the current UI integration and is not described as fixed by this change.

## Concrete implementation
- Added data/forgotten-shareholders/exchange-lifecycle-events.json with zero normalized records, explicit empty_pending_primary_evidence status, and limitations. Zero is intentional: no legacy event or notice queue was promoted without meeting the normalized evidence gate.
- Updated company-history-tracker.html with a separate normalized lifecycle table. It fetches the JSON feed and renders event ID, issuer, event type, exchange, date, continuity, conversion-evidence status and source; it uses textContent for source fields and a safe external link.
- Added test_normalized_lifecycle_feed_is_separate_and_rendered to tools/test_forgotten_shareholders_evidence.py, checking the empty-state manifest and UI integration.
- Counts: normalized lifecycle records 0; legacy company-history events remain 31; CSE delisting notice index remains 217 rows; existing delisting evidence register remains separate and unchanged.

## Commits
- Dataset: 1eeaa95702bc68cca8447eced754e64b8cb04443.
- Tracker UI: 8c4624aa7a00e842c07df35cb13cdd02f305c410.
- Regression test: 468c5dcf7c4d05cce8ee7760c3213e265d8dbcf3.

## Validation and release limits
- JSON manifest was authored as valid JSON and reviewed before publication.
- Static assertions for UI/test integration were checked during editing. The full Python suite was not run locally in this connector session.
- GitHub Actions and Pages deployment for the final commit must be checked before release claims. The sequential file commits may have cancelled intermediate workflows; only final-commit workflow results count.
- Live HTTP verification remains pending. Do not describe the UI as deployed until Pages succeeds and the tracker URL is retrieved successfully.
- No primary lifecycle event data were fabricated. No shareholder names, folios, PAN/Aadhaar, bank details, addresses, DP/client IDs, signatures, OTPs or certificate images were accessed or published.

## Next priority
1. Check final-commit CI and Pages.
2. Populate normalized events only from source-backed exchange orders/notices with issuer/security continuity and explicit interpretation limits.
3. Repair the prior site-check failure independently if it persists.
