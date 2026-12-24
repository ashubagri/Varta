# Laptop handoff — Finder test-baseline repair

Date: 2026-12-24  
Repository: https://github.com/ashubagri/Varta  
Base: `main` at `69cff183e8f3f744c57cd1fd329d9d521db09d03`  
Branch: `fix/finder-evidence-tests-and-scope-claims-2026-12-24`  
Draft PR: https://github.com/ashubagri/Varta/pull/141  
Branch head before this handoff commit: `7e2cb9f1bac2e730b11960c45b785d34aa9582dc`

## Exact failing workflow examined
- PR #139 site-check run: `51550711735`.
- Job `159321857361`: Python compilation and importer --help succeeded.
- Unit tests: 179 run, 9 failures; browser/site checks skipped.
- Failures were caused by stale expected row counts (12 vs 14 events; 120 vs 139 security-history rows; aggregate 2,838 vs 2,706), obsolete coverage wording, an overbroad cohort-ID requirement for two external market-wide corporate-action rows, an overbroad “notice-name only” expectation for VFS-0009 despite its separate SEBI ISIN evidence, and missing allowance for a historical liquidation statement limitation.
- No failure was hidden by disabling the test or deleting evidence.

## Changes in PR #141
- `tools/test_forgotten_shareholders_evidence.py`: refresh counts; align scope wording with existing landing-page disclaimer; allow unassigned external market-wide security records only when issuer identity and non-entitlement limit are present; distinguish VFS-0009's additional ISIN source; accept the existing historical-liquidation limitation language.
- `tools/test_individual_wealth_finder.py`: refresh the two register counts and total based on current committed data.
- No public data, investor information, UI behavior, dependencies or credentials changed.

## Validation state
- Compare against main: branch is 2 commits ahead / 0 behind before this handoff addition; only the two test files changed.
- The CI run for PR #141 was not yet visible at the time of this handoff. Do not claim test pass until the exact latest PR head has a completed green run.
- If additional failures appear, fix the underlying mismatch or evidence record; do not relax a meaningful safety/evidence assertion just to obtain green CI.

## Release controls
- Draft PR only; do not merge or deploy without explicit user approval.
- Finder acceptance still requires exact-main deployment/browser tests, all 39 source register row-count/freshness/provenance checks, primary lineage reconciliation, privacy/false-positive/accessibility review and user acceptance.
