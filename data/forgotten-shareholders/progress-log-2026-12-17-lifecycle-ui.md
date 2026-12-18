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

## 17 December 2026 — JMA buyback extinguishment closed from primary exchange/RTA evidence

- Fresh live source search on 17-Dec-2026 located the issuer's NSE filing dated 11-Dec-2026, titled “Completion of Extinguishment of 12,59,754 ... Equity Shares ... pursuant to Buyback” (https://nsearchives.nseindia.com/corporate/JMA_11122026172040_JMA_Buyback_ExtinguishmentOfShares_11122026.pdf). This closes the prior CA-0006 uncertainty: the aggregate buyback extinguishment is confirmed, rather than merely scheduled.
- A second primary NSE-hosted issuer filing dated 16-Dec-2026 encloses the RTA MAS Services Limited confirmation for extinguishment of the 2,100 physical shares accepted in the offer (https://nsearchives.nseindia.com/corporate/JMA_16122026165800_JMABB_RTACertificateForPhysicalSharesExtinguishment.pdf). Issuer's own buyback page lists the 11-Dec and 16-Dec documents (https://www.jmaindia.com/buy-back.php). Retrieval date: 17-Dec-2026.
- Updated `data/forgotten-shareholders/corporate-action-history.csv`, adding CA-0006 as an aggregate buyback with completed extinguishment. The event records 12,59,754 shares, ₹112 per share, aggregate ₹14,10,92,448, record date 18-Nov-2026, settlement date 08-Dec-2026 and extinguishment confirmation date 11-Dec-2026. RTA physical-component confirmation dated 16-Dec-2026 is retained as a second source.
- No tendering shareholder names, allocation data, certificate numbers, distinctive numbers, folios, DP/client IDs or payment particulars were copied. Holder-specific entitlement and proceeds are not calculated.
- Validation: source statements cross-checked between the NSE-hosted issuer announcement, the NSE-hosted RTA certificate submission and the issuer's buyback document index. CSV header/field count and duplicate CA-0006 absence checked before append. Commit: c41a18d43ce7923a5b8d39cdd4c60fff3a9e3ae2.
- Outstanding: add/validate the JMA issuer and security identity nodes from issuer-originated CIN and NSE identity evidence; review the 77th Annual Report FY2025-26; verify public issuer-level IEPF-2 only through lawful public search; do not infer no filing from failed search. The earlier 350 annual-report and 140 IEPF form-status coverage remains incomplete.
- Release: this progress-log entry is a separate commit and requires its own site-check/Pages validation. No new deployment is claimed.

 
## 17 December 2026 — JMA FY2025-26 annual-report and IEPF aggregate evidence; browser count regression fixed

- Re-fetched public main at eec1fada94256c9988fa6c7a6655545ad7c2b090 and inspected the progress log, annual issuer-year matrix (350 rows), issuer verification/security registers, public disclosure register (8 rows), OGD manifest and latest site-check job logs.
- Diagnosed site-check run 50097707936: Python compilation and HTML/local-link checks passed; Playwright failed because the IEPF filing-index smoke test required exactly 4 rows in #disclosureRows while iepf-public-disclosures.csv contained 8. The company-history smoke test also hard-coded 4 public disclosures and 144 combined rows. This was a stale count assertion, not a page data-fetch failure.
- Replaced hard-coded IEPF totals in tools/check_mobile_pages.py with counts read from source CSVs using csv.DictReader. Index and tracker smoke tests now assert actual source-row counts and the sum of public disclosures plus form-status rows. VFS-0032 filtered checks remain separately fixed at five rows (three disclosures plus two form-status rows).
- Reviewed the actual 77th Annual Report FY2025-26 filed with NSE on 31-Jul-2026: https://nsearchives.nseindia.com/annual_reports/AR_30093_JMA_2025_2026_A_3324796_31072026143958.pdf. Board Report printed pp.18-19 states FY2017-18 final dividend and FY2018-19 interim dividend and associated shares were transferred to IEPF during FY2025-26; it lists aggregate unclaimed-dividend balances for FY2019-20 through FY2024-25 and future transfer due dates. Corporate Governance printed p.51 reports 2 holders / 1,510 shares in unclaimed suspense at 31-Mar-2026. Only aggregate figures were recorded; no names, folios or investor-wise rows were copied. The report identifies MAS Services Limited as RTA on printed p.1; ordinary-course current appointment still requires refresh.
- Added one JMA issuer-year row to issuer-year-coverage.csv (350 to 351 rows), classified FY2025-26 annual report as reviewed from primary NSE-hosted report; public issuer-level IEPF-2 search remains not yet checked; IEPF-4 investor-wise data not accessed; aggregate suspense disclosure verified; RTA identified but not refreshed.
- Added one issuer-level public disclosure row to iepf-public-disclosures.csv (8 to 9 rows), distinguishing annual-report statements from MCA IEPF-2/IEPF-4 filing history. Added VFS-0124 and SEC-0100–SEC-0102 to issuer/security registers, preserving exact CIN, NSE symbol and ISIN while explicitly leaving original listing date, MCA name history, current depository status and successor mapping unresolved. Buyback extinguishment is supported by the 11-Dec-2026 NSE issuer filing and 16-Dec-2026 RTA filing; no individual allocation data copied.
- Official OGD resource rechecked: catalogue metadata updated 13-Oct-2026 but underlying MCA company master states data only up to 03-Nov-2023 (https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data). Current sync manifest reports 70 starter candidates, 1 exact-name row, 34 alias rows, 35 no-match rows and 0 API-error rows; candidate import is not national legal-identity verification.
- Retrieval date: 17-Dec-2026. Annual report SHA-256 not computed in this environment. Pre-commit checks: CSV field widths and duplicate IDs checked; public disclosures 8 to 9; annual coverage 350 to 351; checker has no hard-coded disclosure totals; privacy scan on appended public row passed. Full Playwright CI must confirm the repair; no deployment is claimed.
- No investor names, folios, PAN/Aadhaar, addresses, bank details, DP/client IDs, signatures, OTPs or investor-wise IEPF-4 data were collected or published.


## 17 December 2026 — JMA dividend execution, historical IEPF route and CSV quality repairs

- Added CA-0007 to corporate-action-history.csv for the FY2025-26 final dividend: ₹3 per fully paid ₹2 equity share (including ₹1 special dividend), record date 18-Aug-2026, AGM approval 25-Aug-2026 and aggregate ₹685.23 lakh paid during September 2026. NSE Q2 FY2026-27 filing dated 12-Nov-2026, PDF p.7, cash-flow line and Note 3 (https://nsearchives.nseindia.com/corporate/JMA_12112026181637_JMA_OutcomeOfBM_12112026.pdf#page=7) supports aggregate payment and payment month. NSE record-date intimation dated 31-Jul-2026, p.1 (https://nsearchives.nseindia.com/corporate/JMA_31072026141840_JMAIntimationOfRecordDate.pdf#page=1) confirms 18-Aug-2026. Exact payment date and any individual unpaid balance remain unresolved; no holder-level payment inference is made.
- Added DIV-0018 to issuer-dividend-disclosures.csv with issuer-reported payment month and aggregate amount; it is not an investor-level receipt record.
- Added IEPF-0013 to issuer-iepfevidence-register.csv from the official IEPF Authority List of Nodal Officers dated 22-Oct-2021, page 64 (https://www.iepf.gov.in/IEPF/pdf/NodalOfficersList_22102021.pdf#page=64). It identifies CIN L35999HR1998PLC033943 and a company label containing a parenthetical Delhi-to-Haryana transfer note. That parenthetical is preserved only as a source label, not interpreted as a legal name change. No officer personal/contact fields were copied. This is historical issuer-level route evidence, not an IEPF-2/IEPF-4 filing record and not a current nodal appointment.
- CSV quality scan found two pre-existing malformed rows: CA-0005 had 19 values under an 18-column header (separate next-check text merged into review note); DIV-0002 had 15 values under a 14-column header (unquoted comma split the final review note, now rejoined). All rows in the three edited CSV registers now match their headers.
- Corrected earlier disclosure-count transcription: main contained 8 public disclosure data rows before JMA was added; branch now contains 9. Browser smoke test calculates counts from CSVs rather than hard-coding totals.
- PR #50 site-check 50102352660, PR validation 50102342333 and GitLab mirror 50102335864 passed on prior commit aae5a2d8270968c2c831951a70e18792ca625b1d. This follow-on commit requires fresh checks; no Pages deployment is claimed.
- Annual-report SHA-256 not computed; direct binary download was unavailable. Page-level content was reviewed from the NSE-hosted searchable PDF.


## 17 December 2026 — official MCA IEPF public-search and privacy boundary register

- Added `data/forgotten-shareholders/iepf-public-access-controls.json` (1 source-control register entry; 3 official MCA source records). This records the MCA IEPF service catalogue, public nodal-officer search and official FAQ as retrieved 17-Dec-2026.
- MCA's nodal-officer search page states that results are based on the latest IEPF-2 submitted by companies, but also warns the data cannot be used for legal purposes and should be verified with the concerned company. Therefore the existence of the search facility is classified verified; JMA-specific IEPF-2 result and national search coverage remain `not_checked`.
- MCA's IEPF FAQ states IEPF-2 requires a mandatory investor-wise Excel attachment. VARTA will not download, ingest or publish investor-wise IEPF-2 or IEPF-4 rows. The new register explicitly limits ingestion to issuer metadata and independently published aggregate disclosures.
- Official sources: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html ; https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html ; https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html (retrieved 17-Dec-2026).
- Validation: JSON generated as structured UTF-8; source URLs are official MCA HTTPS URLs; no personal data or investor-wise attachment content included. Full repository CI and Pages validation are required on the resulting PR; no deployment is claimed.
- This batch does not mark any JMA IEPF-2 form as filed and does not infer no filing from an unchecked interactive query.


## 18 December 2026 — MCA national issuer-source map and OGD workflow failure reconciliation

- Re-fetched public `main` before work. Base HEAD: `168782d4c97e27a5716d01e046567e2ebca82072`, which includes PR #52 after its site-check run `50116655454` completed successfully. PR #52 was merged as `168782d4c97e27a5716d01e046567e2ebca82072`.
- Diagnosed historical OGD workflow run `49471188745` from 15-Dec-2026. Its importer-validation step failed after Python compilation and `--help` succeeded because the Ubuntu runner executed the Windows-only command `powershell -NoProfile` and returned `powershell: command not found` (exit 127). The current main workflow no longer invokes that command; it uses a portable file-existence check for the PowerShell launcher. Therefore the old failure is not the current importer runtime failure and must not be reported as an ongoing network/API blocker.
- Verified later scheduled OGD run `50084914535` completed successfully: API-key presence, official host reachability, authenticated preflight, importer, manifest recording and race-safe checkpoint commit all passed. The checkpoint contains all 70 starter-cohort rows, 0 API-error rows, 1 exact-name candidate, 34 alias candidates and 35 no-match rows. The latest run processed one issuer row because the other completed cohort rows were already checkpointed. These are candidate results, not verified legal identities; no row is promoted to verified from this import.
- Added `data/forgotten-shareholders/mca-national-issuer-source-register.json` (one structured source register; 3 official source records; 10 MCA CDM dataset-route metadata entries). The register records OGD catalogue update 13-Oct-2026 separately from underlying data cutoff 03-Nov-2023; current MCA aggregate indicators as at 30-Nov-2026; and the official MCA monthly archive listings for Oct–Jun 2026 plus the September 2026 company strike-off archive. Archive file contents remain `not_retrieved`; no download URL was guessed and no archive row count is claimed.
- The MCA homepage reports 22,23,344 active companies and 5,49,464 active LLPs as at 30-Nov-2026, 21,160 company incorporations and 8,430 LLP incorporations during Nov-2026, and 4,938 companies struck off during Nov-2026. These are aggregate administrative indicators, not VARTA imported issuer rows and not a historical listed-company denominator.
- Recorded relevant MCA CDM framework routes from the official 20-Nov-2026 framework: Company Master (row 18, CAT-1); Name Reservation/Name Change (row 20, CAT-1); Conversion/Status Change (row 22, CAT-1); Share Capital Alteration (row 23, CAT-1); Strike-off/Restoration (row 50, CAT-1); Merger/Arrangement (row 52, CAT-2); Capital Reduction and Buy-back (rows 28–29, CAT-2); IEPF-2 (row 1, CAT-3); IEPF-4 (row 3, CAT-3). Catalogue volumes are explicitly metadata, never imported-row counts. IEPF-4 and other investor-wise restricted data remain excluded.
- Direct retrieval of the MCA monthly archive page returned an internal error in this review, although its archive entries were visible in search results. The archive records are therefore classified listing-verified/file-content-not-retrieved. No CAPTCHA, login or access control was bypassed.
- Added two regression tests in `tools/test_forgotten_shareholders_evidence.py`: source-vintage/archive/count semantics and dataset access/privacy classification. Branch: `research/mca-national-source-register-20261218`. Commits: `606857f3e7cd9bfb34d290a813d4ee86c5a1d0b2` (source register) and `08a0271f626e743d6c5742209840f8905b47f087` (tests).
- Source URLs (retrieved 18-Dec-2026): https://www.mca.gov.in/ ; https://www.mca.gov.in/content/mca/global/en/data-and-reports/company-llp-info/incorporated-closed-month.html ; https://data.gov.in/catalog/company-master-data ; https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data ; https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf (framework rows 1, 3, 18, 20, 22, 23, 28, 29, 50, 52).
- Local validation before PR: JSON structure parsed; test additions check source cutoffs, archive status, aggregate-vs-row semantics and CAT access classes. Full CI is required to execute the new tests; no deployment is claimed. Main Pages/site checks are separate from this research branch.
- Privacy: no registered-office address, director identity, investor/allottee record, IEPF-2 attachment, IEPF-4 row, PAN/Aadhaar, folio, DP/client ID, bank details, signature or OTP was collected or published.
- Coverage effect: source discovery/access map improved; zero new issuer rows, zero new verified CIN/name identities and zero completed annual-report or IEPF issuer checks in this batch. National issuer universe remains incomplete.


## 18 December 2026 — JMA six-year aggregate unclaimed-dividend schedule reconciled onto current mainline

- Reconciled the previously open PR #51 against current main after the MCA source-register merge. The PR branch was based on an older main commit and was not mergeable, so its complete 28-row dividend register was transplanted onto a fresh branch from current main rather than merging the stale branch.
- Added six JMA aggregate unclaimed-dividend records DIV-0019–DIV-0024 from the NSE-filed 77th Annual Report FY2025-26, Board Report printed p.19 (PDF viewer page 22): FY2019-20 ₹12.73 lakh; FY2020-21 ₹18.56 lakh; FY2021-22 ₹14.19 lakh; FY2022-23 ₹14.14 lakh; FY2023-24 ₹17.69 lakh; FY2024-25 ₹18.3120 lakh. Each amount is the issuer-reported aggregate as at 31-Mar-2026, with the annual report's future IEPF transfer due date; none is represented as already transferred or attributed to an individual holder.
- Preserved the six year-specific per-share dividend and payment dates in the source-backed records. Existing FY2025-26 ₹3/share dividend aggregate-payment record DIV-0018 remains separate; it is not conflated with the historical unpaid balances.
- Applied the PR #51 duplicate-ID repair in the same register: pre-existing collisions are renumbered DIV-0025–DIV-0028 while preserving both issuer records. The branch register has 28 data rows and 28 unique IDs; CSV header and row widths are retained.
- Primary source: https://nsearchives.nseindia.com/annual_reports/AR_30093_JMA_2025_2026_A_3324796_31072026143958.pdf#page=22 (retrieved/reviewed 17-Dec-2026). No annual-report SHA-256 was computed; direct binary download was unavailable and page-level content was reviewed from the NSE-hosted searchable PDF.
- Validation required: run full GitHub Actions evidence tests and site/mobile checks on this new branch before merge. No Pages deployment is claimed. Current MCA IEPF-2 lookup for JMA remains unchecked; annual-report aggregate disclosure is not filing-history proof.
- Privacy: no investor names, folios, certificate/distinctive numbers, PAN/Aadhaar, addresses, bank details, DP/client IDs, signatures, OTPs or investor-wise IEPF-4 data were collected or published.

## 18 December 2026 — JMA FY2017-18/FY2018-19 IEPF transfer evidence batch

- Reviewed the issuer's NSE-filed 77th Annual Report FY2025-26, section 5.1, printed Board Report p.19 / PDF viewer page 22. It expressly states that the FY2017-18 final dividend and corresponding shares, and the FY2018-19 interim dividend and corresponding shares, were transferred to IEPF during FY2025-26 after remaining unclaimed for seven years.
- Added two aggregate-only records DIV-0029 and DIV-0030 to `data/forgotten-shareholders/issuer-dividend-disclosures.csv`. Both deliberately leave amounts unquantified because this passage does not state aggregate rupee/share counts. The records establish issuer-reported transfer status only; they do not establish any particular holder's transfer, claim, eligibility or refund.
- Annual-report source: Jullundur Motor Agency (Delhi) Limited, 77th Annual Report FY2025-26, filed 31-Jul-2026, section 5.1, printed p.19 / PDF viewer page 22: https://nsearchives.nseindia.com/annual_reports/AR_30093_JMA_2025_2026_A_3324796_31072026143958.pdf#page=22. Retrieved/reviewed 18-Dec-2026. PDF SHA-256 not computed in this run.
- Additional public issuer discovery: JMA's unpaid-dividend page lists historical unpaid-dividend data files and FY2017-18/FY2018-19 share-transfer files (https://www.jmaindia.com/unpaid-dividend.php; search-index snapshot accessed 18-Dec-2026). Those linked shareholder lists can contain personal/investor-level details; they were deliberately not opened, downloaded, copied or indexed. This is a privacy-preserving source lead only, not a VARTA data import.
- MCA public IEPF-2 nodal-officer search page is available at https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html and says results are based on the latest company-submitted IEPF-2. A JMA-specific interactive search result was not retrieved in this batch; therefore current IEPF-2 status and nodal contact are **not checked**, not “not filed”. No CAPTCHA or access control was bypassed.
- Updated `tools/test_forgotten_shareholders_evidence.py` with a regression test for the two aggregate-only transfer records, exact periods, source page, unique IDs and privacy wording. CSV validation target: 30 data rows, 30 unique IDs, 14 columns per row.
- Privacy: no investor names, folios, certificate/distinctive numbers, PAN/Aadhaar, addresses, bank details, DP/client IDs, signatures, OTPs or investor-wise IEPF-4 data were collected or published. The issuer's individual-shareholder PDF attachments were intentionally excluded.
- This batch adds one issuer-year annual-report review increment and two issuer-level IEPF transfer-status evidence rows. It does not complete the 350 annual-report or 140 IEPF-form review targets and does not expand the legal issuer universe.
- Validation: content/schema checks performed before commit; targeted Python regression and full site checks are delegated to the PR CI gate. No Pages deployment is claimed.

## 18 December 2026 — JMA RTA route and issuer-level IEPF transfer evidence (rebased)

- Re-fetched main after PR #57 merged; current base was eef018b689e0c0bcbb678d9e2889daab5d89088d. Rebased this five-file batch onto that mainline to avoid the earlier stale PR #56 base.
- Added one RTA evidence row (RTA-0006) for Jullundur Motor Agency (Delhi) Limited, CIN L35999HR1998PLC033943, ISIN INE412C01023. The FY2025-26 NSE-filed annual report identifies MAS Services Limited as RTA (Corporate Governance printed p.51 / PDF viewer p.49).
- Added one issuer/RTA contact route row (VFS-0124) from the issuer's NSE-hosted notice dated 30-Nov-2026. The special window is limited to eligible physical transfer requests executed before 01-Apr-2019 and runs 05-Feb-2026 through 04-Feb-2027. It is not a generic IEPF claim route and does not establish any holder's eligibility.
- Added one issuer-level IEPF evidence row (IEPF-0014). The FY2025-26 annual report states that FY2017-18 final and FY2018-19 interim dividends and corresponding shares were transferred to IEPF during FY2025-26. Amounts are not stated in the cited passage; no individual allocation or claim inference is made.
- Sources retrieved 18-Dec-2026: NSE annual report pages 49 and 22: https://nsearchives.nseindia.com/annual_reports/AR_30093_JMA_2025_2026_A_3324796_31072026143958.pdf#page=49 and https://nsearchives.nseindia.com/annual_reports/AR_30093_JMA_2025_2026_A_3324796_31072026143958.pdf#page=22; NSE-hosted issuer special-window notice dated 30-Nov-2026, page 2: https://nsearchives.nseindia.com/corporate/TCIEXP_01122026135511_StockExcahngeIEPFNewspaperInterimDividend19and20.pdf#page=2.
- Data delta: +1 RTA evidence row, +1 issuer/RTA contact route row, +1 issuer-level aggregate IEPF disclosure row. The separate dividend disclosures DIV-0029 and DIV-0030 are not duplicated or altered by this batch.
- Privacy: no investor names, folios, certificate/distinctive numbers, PAN/Aadhaar, addresses, bank details, DP/client IDs, signatures, OTPs or investor-wise IEPF-4 data were collected or published. Only corporate issuer/RTA contact details in the public notice were recorded.
- Limitations: MCA's public nodal search facility was rechecked but no JMA-specific result was retrieved; current IEPF-2 filing/nodal appointment remains not checked, not “not filed”. PDF binary SHA-256 was not computed; page-level searchable content was reviewed. National 350 annual-report / 140 IEPF-form coverage remains incomplete.
- Rebased branch commits: 67f49a0325993fbc898ae46513760ddd4e484c92 (IEPF evidence CSV), d3c88e1ea9ba7c67ef4a30e7414f8a19bf4acc27 (RTA contact directory), 9f9d1101d85da98e5137055342870bf49f5dd039 (RTA evidence), and 2cb1123e7887c29da8218a73c5b21acba763a0d5 (test suite). Progress-log file is updated in the rebased branch; full PR CI and Pages checks are required before merge.


## 18 December 2026 — recipient-directory browser assertion made evidence-count aware

- PR #58 browser run 50193165022 completed with Python compilation and HTML/local-link checks passing, but mobile/tablet validation failed at `tools/check_mobile_pages.py` line 319. The assertion hard-coded exactly one Verified recipient.
- Inspection of the PR branch's actual `issuer-rta-contact-directory.csv` found two records whose verification status begins with Verified: VFS-0012 (Charms Industries) and VFS-0124 (Jullundur Motor Agency). The JMA row is validly added by this PR, so the previous expected count was stale, not a data defect.
- Corrected the browser test to calculate `verified_count` from the CSV's `verification_status` values and assert the rendered filtered count as `{verified_count} of {recipient_count}`. The total workqueue row count remains independently checked against the CSV. This supports future evidence growth without hard-coded cohort status totals.
- Corrective commit: 9bb26e7826e2e946b320616e6bf329b965e2e866. Python compile/unit tests and complete browser/site checks must be rerun on the final PR head. No PR merge or Pages deployment is claimed.
- No source data was altered by this correction; no additional issuer evidence or personal data was added.


## 18 December 2026 — NSE exchange-wide suspension/revocation SOP framework captured

- Re-fetched current `main` after PR #58 merged. PR #58 adds the JMA RTA route and issuer-level aggregate IEPF disclosure; merge commit: `5482bd7b2fef409f86b25be9a12a99aa5d88fd60`. Its final pull-request workflow run `50202780966` completed successfully, including Python compilation, HTML/local-link validation, browser dependency installation and mobile/tablet tests.
- Added `data/forgotten-shareholders/exchange-policy-frameworks.json`, one exchange-wide policy framework record `XPF-0001`, based on NSE Circular `NSE/CML/2026/26`, dated 14-Dec-2026. Primary PDF: https://nsearchives.nseindia.in/web/circular/2026-12/Suspension_of_trading_in_Listed_Companies_20261214185013.pdf (retrieved/reviewed 18-Dec-2026); official circular index: https://www.nseindia.in/companies-listing/circular-for-listed-companies-equity-market. Clauses 1.1–1.5, 2–9 and 10.1–15 reviewed. PDF SHA-256 not computed.
- Normalized the framework's notice/response timeline (21 days), possible suspension timing (trading day immediately following 30 days from notice), possible weekly Trade-for-Trade after 15 suspension days for six months, revocation prerequisites, seven-day revocation public notice and seven-day Trade-for-Trade period after revocation. Also recorded cross-exchange coordination, promoter-security freeze during suspension and the compulsory-delisting caution.
- Crucial lifecycle safeguards are explicit: a notice is not a suspension; suspension is not delisting; a caution about possible compulsory delisting is not an effective delisting; revocation is distinct from subsequent trading restoration. This policy register has no issuer/security IDs and creates zero issuer-level lifecycle events. Every named-issuer event still requires its own exchange notice/order and effective date.
- Added `tools/test_exchange_policy_frameworks.py` with three targeted tests for primary provenance, policy-vs-issuer event separation, lifecycle distinctions, procedural timing and privacy boundary terms. Both files are on branch `research/nse-suspension-sop-20261218`; commits: `9c163280e03737afd1836cf8ed4a27508351ae0b` (policy register), `90aafcfbb62953ceb44896c351f6f1582ee3689a` (tests).
- Local JSON/test content review performed; full GitHub CI is pending in the PR gate. No issuer counts, suspension records, delistings, revocations or successor-security links were added from this exchange-wide circular. No Pages deployment is claimed.
- Privacy: no investor-level data was accessed or published.


## 18 December 2026 — NSE lifecycle policy framework merged and validated

- PR #59 merged to `main` as `05d622d10e8cbb2f2bb01975d07f40a32994d30b`: https://github.com/ashubagri/Varta/pull/59
- The new privacy-boundary regression test initially failed because the substring `pan` matched ordinary words such as `company`. Replaced substring matching with whole-word regular-expression matching; this was a test assertion defect, not a finding of personal data.
- Final validation on head `e6b735ce32cbcc806a99881b467b5c032f70e4e0` passed: Python compilation/unit tests, HTML/local-link checks, mobile/tablet browser tests, CodeQL (Python, JavaScript/TypeScript and Actions) and GitLab mirror push.
- Merge adds one exchange-wide NSE policy framework record only. It does not create issuer-specific suspension, revocation or delisting events.
- Scope remains incomplete: national issuer/CIN universe, annual-report and IEPF source coverage, issuer-specific lifecycle and successor-security evidence, and end-to-end deployment/Google Search Console verification still require work. No claim of national completeness or Google indexing is made.

## 18 December 2026 — JMA buyback lifecycle event normalized

- Added EVT-0032 for Jullundur Motor Agency (Delhi) Limited to the normalized company-history event feed, using the issuer-signed post-buyback announcement hosted by NSE (filed 09-Dec-2026). The event records the 18-Nov-2026 record date and aggregate buyback terms; it does not assert individual acceptance/payment or share extinguishment.
- Existing main records already contain JMA issuer identity VFS-0124, CIN, NSE symbol and ISIN evidence, plus CA-0006 for aggregate purchase/settlement. EVT-0032 supplements that corporate-action record with a date-indexed lifecycle entry; no duplicate security identifier was added.
- Source: https://nsearchives.nseindia.com/corporate/JMA_09122026144637_JMA_PostBuybackPublicAnnouncement.pdf#page=1. Separate proof of extinguishment remains outstanding; do not mark complete based only on the issuer's stated deadline.
- This change is issuer-level public evidence only. No investor names, folios, PAN, DP/client IDs, tender-level allocations or bank details were collected or published.

## 18 December 2026 — Eastern General Industries and ALPS Motor Finance lifecycle records rebased

- Rebased the four source-backed lifecycle events onto the latest main branch after the OGD/IEPF access audit commit.
- Eastern General Industries Ltd.: CSE listing observation dated 26-Feb-1997 and issuer-announced CSE delisting effective 08-Jul-2025. Conflicting CIN/ISIN observations remain unresolved.
- ALPS Motor Finance Ltd.: SEBI WTM order supports BSE admission 06-Jun-2014; BSE-hosted S&P BSE Indices release supports trading suspension effective 26-Aug-2015. Suspension is not delisting and no DSE-to-BSE security continuity is inferred.
- Coverage becomes 26 normalized lifecycle events across 8 issuers, including two supplemental cases outside the 70-name SEBI starter cohort. This remains partial evidence, not national coverage.
- Added regression coverage for unique event IDs, dates, source provenance and unresolved identity/security boundaries. No investor personal data is included.

## 18 December 2026 — CSE 217-name MCA OGD candidate resolver added

- Added a separate hourly and manually dispatchable workflow to resolve the 217-name CSE 23-Mar-2023 delisting-notice cohort against the official MCA RoC-wise Company Master Data OGD resource.
- Input remains the CSE notice research queue; output is a separate resumable issuer-level candidate file. The SEBI 70-name candidate register is not overwritten.
- Candidate fields are limited to issuer/CSE notice identifiers and public corporate master fields. No investor, director or registered-office personal data is exported.
- Exact-name, alias and no-match outcomes are explicitly candidate/research states. They do not establish CIN continuity, historical exchange admission/delisting, ISIN continuity, IEPF filing or holder entitlement.
- The first scheduled run after merge is pending; no CSE-to-MCA candidate match count is claimed until the workflow actually completes. The OGD underlying dataset vintage remains 03-Nov-2023 despite the 13-Oct-2026 catalogue update.
