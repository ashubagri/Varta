# VARTA Individual Wealth Finder — ACC CIN test-schema repair

Date: 2026-12-22 20:02 IST
Repository: ashubagri/Varta
Parent main SHA: `0457b2b41f656877f8c9477bf64ca1d7832afda6`

## Exact-SHA failure diagnosis
- Latest pre-fix main: `4c9014bd6a5123c24d425ecd9c056432e11529dd`.
- VARTA site checks run 51071486468, job 157692926261, failed in the Python suite after 169 tests: one error.
- Exact exception: `KeyError: 'predecessor_CIN'` in `test_primary_issuer_successor_and_isin_crosswalks_keep_conflicts_explicit`.
- The current `company-name-successor-events.csv` schema has `old_CIN` and `new_CIN`, not `predecessor_CIN`. The ACC row correctly stores the former Maharashtra CIN in `old_CIN` and the current Gujarat CIN in `CIN`/`new_CIN`.

## Implementation
- Re-fetched latest main and affected test file immediately before editing.
- Changed only the stale test lookup from `predecessor_CIN` to the actual schema field `old_CIN`.
- Commit: `0457b2b41f656877f8c9477bf64ca1d7832afda6`.
- The evidence CSV was not changed; no identity claim was broadened.

## Other workflow results at pre-fix SHA
- Finder live acceptance: success.
- Pages deployment: success.
- GitLab mirror: success.
- Site checks: failure from the stale test field above.
- A Codespaces prebuild workflow also failed during manifest generation; this is distinct from the public Finder acceptance workflow and needs separate assessment, not a guessed code change.

## Verification still required
- No post-fix test run has completed yet.
- Require exact-SHA site checks, Finder live acceptance and Pages deployment on the new main SHA.
- Check whether Codespaces prebuild remains a required project workflow; do not suppress or misrepresent it.

## Remaining release blockers
- 28 of 39 register audits remain.
- Primary-source lineage gaps remain, including Suven/Cohance certified ROC transfer history and ACC certified ROC transfer date.
- Full synthetic guided-UI matrix, privacy/security/accessibility acceptance and false-positive review need final evidence.
- Independent human review and signed report are outstanding.
- Final acceptance report and explicit user acceptance remain open.

Product boundary remains public issuer-level evidence discovery plus official verification guidance, not exhaustive personal-investor discovery. No real investor clues or sensitive personal data were used. No unrelated VARTA feature, case study, research stream, SEO, or cosmetic work was advanced.
