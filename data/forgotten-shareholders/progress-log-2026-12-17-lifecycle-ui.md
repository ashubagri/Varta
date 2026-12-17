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


## 17 December 2026 — follow-up audit of normalized lifecycle feed and CI state

- Re-inspected live default-branch files at commit `a58e86121c32d173771eda8450ba86d70c043ae9`. The normalized feed is no longer empty: `data/forgotten-shareholders/exchange-lifecycle-events.json` contains 22 records (`XLE-0001`–`XLE-0022)) across 6 issuers; coverage metadata reports 6 of 217 CSE notice rows normalized and 1 dated DSE suspension record. Dataset status is `partial_primary_evidence`. This supersedes the earlier zero-record statement above; the earlier commit-by-commit log is retained as historical context, not current coverage.
- Confirmed `company-history-tracker.html` contains both the legacy lifecycle view and a separate normalized event feed table. The feed renderer uses textContent for source-controlled values and a separate external source link. The JSON feed is populated; the stale statement that it has zero records was an earlier intermediate state.
- Retrieved GitHub Actions logs for site-check run `49989956692` (checked out commit `3fc39f5a0b6291d3af0fa2c74df6f34785423cee`). It failed during Python tests: 75 tests ran, with one failure because the generic normalized-feed test did not allow the intentionally preserved `conflicting` evidence status. The correction is present in subsequent commit `c149312591bc267ca4ad450ac7e0217b3f9ec18a` (test allowlist now includes conflicting); latest main is `a58e86121c32d173771eda8450ba86d70c043ae9`. No workflow run was returned for the latest main head in this audit, so the correction is not yet claimed as CI-validated.
- The MCA OGD sync run `49989075636` failed at the authenticated company-master query stage after the unauthenticated connectivity diagnostic and preflight succeeded. The run committed a partial candidate checkpoint and status manifest (head commit `a58e86121c32d173771eda8450ba86d70c043ae9`); its failure is an upstream query/import blocker, not evidence that the API key is invalid. No national import is claimed.
- Checked the public Pages tracker and JSON feed URLs through the available web retrieval path; both returned an inaccessible/internal-error response. Therefore deployment and live URL reachability remain unverified in this run. Do not infer deployment success from repository contents.
- No new event records were promoted in this audit. Existing normalized records remain source-gated; no CSE notice queue row was treated as a completed event. No shareholder-level personal data were accessed or published.

## Outstanding release gates after this audit
1. Obtain a successful site-check run on a commit at or after `c149312591bc267ca4ad450ac7e0217b3f9ec18a`; verify Python tests, HTML/link validation and browser checks.
2. Obtain a successful GitHub Pages build/deployment and verify both live tracker and JSON feed URLs independently.
3. Resolve the MCA OGD API query-stage failure and resume the national issuer candidate import; partial candidates remain candidates only.


## 17 December 2026 — final-commit CI and Pages release verification

- Inspected the live default branch. HEAD before this log update was `ffab9effc470cea3d803b3e5d7ffbedd249f7148`; the previous progress entry's uncertainty about post-fix validation is now superseded by the following final-commit checks.
- GitHub Actions site-check run [49994021397](https://github.com/ashubagri/Varta/actions/runs/49994021397) completed successfully on `ffab9effc470cea3d803b3e5d7ffbedd249f7148`. Its sole validation job, “Validate HTML, links and mobile rendering”, and all listed steps completed successfully, including Python maintenance-tool compilation, HTML/local-link checks, browser dependency setup and mobile/tablet shareholder-page checks.
- GitHub Pages run [49994019525](https://github.com/ashubagri/Varta/actions/runs/49994019525) completed successfully on the same commit. The build, artifact upload, report-build-status and deploy jobs all concluded success.
- Independently fetched both deployed URLs with a live page fetch (17 December 2026; no fetch errors):
  - Tracker: https://ashubagri.github.io/Varta/company-history-tracker.html — returned the expected “Company History Tracker | VARTA Forgotten Shareholders” page and lifecycle section.
  - Feed: https://ashubagri.github.io/Varta/data/forgotten-shareholders/exchange-lifecycle-events.json — returned valid JSON content with `dataset_status=partial_primary_evidence`, 22 normalized event records across 6 issuers, 6/217 CSE notice rows normalized and 1 dated DSE suspension record.
- This verifies deployment and URL reachability for commit `ffab9effc470cea3d803b3e5d7ffbedd249f7148`; it does not automatically validate a later commit.
- The scheduled MCA OGD sync run [50000113031](https://github.com/ashubagri/Varta/actions/runs/50000113031) was still in progress at inspection time. No national import success is claimed.
- No additional exchange events were promoted: the verified subset remains 22 records / 6 issuers. This run's tangible repository change is this release-gate audit trail; the live deployment itself is now verified.
- Privacy boundary maintained: no investor-level personal data, claim documents or certificate images accessed or published.

## Current release gate and next research priority

1. CI and Pages are verified successful for `ffab9effc470cea3d803b3e5d7ffbedd249f7148`; any subsequent commit requires its own checks before deployment claims.
2. Resume source-backed expansion of exchange lifecycle records beyond the six normalized issuers; prioritize operative exchange orders and explicit security identifiers, not additional notice-queue promotion.
3. Investigate the OGD sync query-stage failure and only promote MCA candidates after official response records are validated and deduplicated.
4. National identity, 350 issuer-year checks, issuer-specific IEPF evidence, successor-security continuity and wealth-chain coverage remain incomplete.
