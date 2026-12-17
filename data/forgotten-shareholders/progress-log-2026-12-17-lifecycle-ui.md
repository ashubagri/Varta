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


## 17 December 2026 — MCA writer-race prevention and retry outcome

- Re-inspected default branch at `ec11f0cf11742bd9ff518b6b85751605579b4880`, the MCA candidate checkpoint and the two OGD sync workflows.
- The scheduled OGD sync workflow uses concurrency group `varta-ogd-company-master-sync`; the manually dispatched issuer-research workflow used a different group while both workflows write `ogd-company-master-candidates.csv`. This allowed concurrent writers to overlap and made candidate checkpoint commits vulnerable to non-fast-forward/rebase conflicts.
- Changed `.github/workflows/mca-ogd-issuer-research.yml` to use the same concurrency group as the scheduled writer. Both OGD writers now serialize and do not cancel in-progress work (`cancel-in-progress: false`).
- Latest scheduled checkpoint run `50000113031` did not complete the national import: manifest reports `import_failed`, 16 of 70 starter rows processed, 3 API-error rows, 7 alias candidates, 6 no-match rows and 0 exact-name candidates. Candidate rows remain unverified; no legal identity was promoted.
- The checkpoint commit `ec11f0cf11742bd9ff518b6b85751605579b4880` records the partial candidate file and `ogd-sync-status.json`. The preceding source query did complete its bounded attempts, but the overall workflow correctly remains failed because the import was partial.
- Official OGD catalogue search on 17 December 2026 confirms the catalogue metadata was updated 13 October 2026. The resource page states its underlying company data are only up to 3 November 2023. This vintage limitation is retained; it is not described as a live December 2026 company register. Sources: https://data.gov.in/catalog/company-master-data and https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data.
- Validation for this change: reviewed the two workflow definitions and confirmed both writer jobs now share the same concurrency group and both preserve in-progress runs. GitHub Actions site checks and Pages checks for the resulting commit are required before release. No investor-level personal data were accessed or published.


## 17 December 2026 — SEBI delisting/relisting regulatory controls added

- Re-inspected main HEAD `a419a142ef5db4750b60f057c9bfd4920147a403`, the live normalized lifecycle JSON (22 events across 6 issuers), its JSON Schema, tracker UI, regression tests and the previous progress log. Latest main-commit CI, GitLab mirror and Pages deployment all completed successfully (site checks run 50043627878; mirror 50043628025; Pages 50043626770). The previous release's two live URLs had been recorded as reachable in the prior progress entry; this run did not re-fetch them because the new work is isolated on a branch and not deployed.
- Current SEBI source search on 17-Dec-2026 identified the official consolidated SEBI (Delisting of Equity Shares) Regulations, 2021 last amended 03-Sep-2025 and the separate 2025 amendment. Official Gazette PDF: https://www.sebi.gov.in/sebi_data/attachdocs/sep-2025/1757504840794.pdf. Relevant provisions reviewed in search extracts: Schedule III paragraph 5 (proposal list separate from completed delistings, p.44); Regulations 33–34 (compulsory-delisting valuation/exit and consequences, p.26); Regulation 40 (waiting periods and fresh-listing treatment for previously delisted shares, p.34). Official SEBI landing pages: https://www.sebi.gov.in/legal/regulations/sep-2025/securities-and-exchange-board-of-india-delisting-of-equity-shares-regulations-2021-last-amended-on-september-3-2025-_96540.html and https://www.sebi.gov.in/legal/regulations/sep-2025/securities-and-exchange-board-of-india-delisting-of-equity-shares-amendment-regulations-2025_96441.html.
- Added `data/forgotten-shareholders/sebi-delisting-lifecycle-controls.json` with four selected rule controls, official sources/page references, VARTA classification controls and temporal caution. This is regulatory guidance metadata, not issuer event data and not a claim that 2025 rules apply retrospectively to older cases.
- Updated `company-history-tracker.html` with a dedicated regulatory-controls panel linked to the JSON reference. Added regression test `test_sebi_delisting_lifecycle_controls_are_published_and_linked` in `tools/test_forgotten_shareholders_evidence.py`, checking the rule IDs, anti-inference controls and UI link.
- Branch: `research/sebi-delisting-lifecycle-rules`. Commits: 66683b17a4771df7b67a5f3bf29f3a9411cf0a7d (regulatory JSON); edafc26df76439143c2bbd3ce1ee6b4ffdf1d539 (tracker panel); 8e4e6a9acf21c1541a2c66a6c68eca3eeaf6efc3 (regression test). These are branch commits, not yet merged to main.
- Validation: reviewed JSON content and cross-checked its four selected controls against the official SEBI Gazette search extracts; regression test has been added but must pass CI before merge. Pages deployment is not claimed for this branch. Main remains unchanged at the inspected HEAD.
- OGD limitation reconfirmed from official catalogue search: metadata updated 13-Oct-2026, while resource note says underlying data only up to 03-Nov-2023 and flags sandbox limitations. Sources: https://data.gov.in/catalog/company-master-data and https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data. National MCA import remains partial; no candidate promoted to verified.
- No investor personal data accessed, copied or published. No issuer lifecycle event, ISIN continuity, successor mapping or shareholder entitlement was fabricated.


## 17 December 2026 — JMA primary buyback execution and security identity batch; CI regression repair

- Re-fetched main at base commit 2405e96e5dc66693d2271b1f81e2adab3484e202 and inspected PR #48. Its site-check run 50065508254 failed before HTML/browser tests: Python unittest reported 24 failures and 2 errors. The main causes were stale test expectations for the renamed MCA checkpoint step, stale workflow commit assertions, a too-narrow IEPF CAT-3 classification assertion, and incorrectly double-escaped ISO-date regexes.
- Created isolated branch fix/ci-evidence-regression-2026-12-17. Updated tools/test_forgotten_shareholders_evidence.py to accept the CAT-3 classification detail while retaining the public-search-service distinction, corrected date regexes, and assert the actual race-safe checkpoint step. Updated tools/test_import_ogd_company_master.py to test the current git fetch/reset/push reconciliation rather than the obsolete pull --rebase workflow. Commits: ee158401ab436ac867fef0773132df849bdfdb02 and 3262fcf19b2775df523269b5d1b3c1bb35f2c45e.
- Reviewed JMA primary source: issuer-signed Post Buyback Public Announcement dated 08-Dec-2026, filed with NSE 09-Dec-2026, https://nsearchives.nseindia.com/corporate/JMA_09122026144637_JMA_PostBuybackPublicAnnouncement.pdf#page=3 (sections 2.1–2.7 and 3.1, pp.3–4). It states 12,59,754 shares actually bought back at ₹112, aggregate ₹14,10,92,448; settlement completed 08-Dec-2026; accepted demat shares transferred to company's demat account and unaccepted shares unblocked. Crucially, extinguishment was still in process and stated to be completed on or before 15-Dec-2026. No separate post-deadline confirmation was captured; therefore extinguishment is not marked complete.
- Corroborating primary NSE circular NSE/CML/77561 dated 23-Nov-2026, https://nsearchives.nseindia.com/content/circulars/CML77561.pdf#page=2, Annexure 1 p.2, identifies symbol JMA, exact issuer name, ISIN INE412C01023, face value ₹2 and MAS Services Limited as buyback registrar. NSE Clearing circular NCL/CMPT/77572 dated 23-Nov-2026, https://nsearchives.nseindia.com/content/circulars/CMPT77572.pdf#page=1, records settlement date 08-Dec-2026. NSE integrated filing dated 12-Nov-2026 identifies Main Board, JMA and INE412C01023: https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_212937_12112026182953_iXBRL_WEB.html.
- Added VFS-0124 to issuer-verification register; added SEC-0100–SEC-0102 for CIN, NSE symbol and ISIN; added CA-0006 for aggregate buyback execution/settlement with extinguishment explicitly pending separate proof. No individual shareholder names, bid-level details, folios, PAN, DP/client IDs or bank details were copied.
- JMA coverage: one issuer identity row, three security identifier records, one corporate-action record. No BSE admission, original NSE admission date, MCA name history, NSDL/CDSL lifecycle, individual allocation/payment or post-deadline extinguishment confirmation is asserted.
- Retrieval date: 17-Dec-2026. PDF SHA-256 not computed in this run. Source page/section references preserved in rows.
- Validation: GitHub run 50065508254 failed with 24 test failures and 2 errors; root causes recorded above. The test corrections and JMA batch are on this isolated branch; a new targeted/full CI run is required before merge. No Pages deployment is claimed. Main remains unchanged.


## 17 December 2026 — second CI failure analysis and correction

- PR #49 CI run 50076872242 still failed in the Python maintenance-tool suite. The exact remaining failures were: two OGD workflow tests asserting literal git-add paths even though the workflow now stages the candidate/status via shell variables; and the lifecycle event-date assertion still contained a double-escaped regex. These are test-contract defects, not importer runtime failures.
- Corrected the remaining event-date regex and changed the OGD tests to assert the actual candidate/status variable declarations, preserving checks that the workflow stages both files via git add "$candidate" "$status". Updated tools/test_forgotten_shareholders_evidence.py and tools/test_import_ogd_company_master.py. Commits: 470882736906c78cc99bb4905a5bdaa6b72f1cd5; 6b50d4f2c2c9fab28f59c12d2c1e31d5d7db7a1b.
- The corrected PR branch is expected to rerun site checks automatically. No merge or Pages release is claimed until the complete workflow passes.
