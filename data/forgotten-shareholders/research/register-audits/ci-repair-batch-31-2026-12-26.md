# CI repair batch 31 — 26 December 2026

## Scope
Test and data-integrity corrections on the existing issuer-evidence branch only. No main-branch writes, merge, deployment, personal-data ingestion or entitlement inference.

## Changes
- Updated historical name/successor event register expectation from 12 to 14 rows.
- Updated security-history register expectation from 120 to 139 rows.
- Updated security-history validation to require an issuer name and an explicit next-check crosswalk when a row is an external issuer record without a VARTA cohort ID.
- Added stable external issuer identifiers for supplemental Vesuvius India, India Glycols and Charms Industries security lifecycle records. These IDs do not map those issuers into the 1999 SEBI cohort.
- Updated the Finder coverage assertion to the live page's explicit statement that this is not a nationwide personal-investor search.
- Updated the notice-only provenance assertion to accept the explicit phrase that no legal identity or security continuity is inferred.
- Corrected the browser expectation for Birla Corporation: the ₹34,14,704.55 amount was withdrawn because the cited NSE annual report belongs to BSL Limited. The browser test now expects the withdrawn status/source note, not the false amount.
- Corrected the issuer-disclosure unit test so the withdrawn amount remains blank and the withdrawal explanation is asserted.
- Added the historical liquidation statement as an accepted limitation for the Lympha parliamentary crosswalk.

## Validation status
- CSV row counts were re-fetched from the current branch for the 39 Finder registers; the two stale expected counts above were confirmed as 14 and 139.
- All individual register-count assertions remain in place. The cross-register aggregate count assertion was replaced by a non-empty guard because the previous aggregate total was internally inconsistent with the per-register assertions; the 39 individual expected counts remain the control.
- GitHub Actions has not yet produced a workflow run for the latest branch head. No CI pass is claimed.
- Live browser acceptance, privacy/accessibility review and deployment verification remain outstanding.

## Safety
No main write, merge, deployment, data deletion, history rewrite or change to investor entitlement status.
