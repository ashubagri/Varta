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

## 17 December 2026 — JMA six-year aggregate unclaimed-dividend schedule transcribed

- Re-fetched main after PR #50 merge; base commit is `54db0a1196f895e57e448d6ebebfb0a661647e6a`. The JMA FY2025-26 annual-report review is already present on main (351 issuer-year rows; nine public issuer disclosures). This batch adds six year-specific aggregate dividend rows without altering the reviewed issuer-year count.
- Reviewed NSE-hosted Jullundur Motor Agency (Delhi) Limited 77th Annual Report FY2025-26, filed 31-Jul-2026, exact CIN `L35999HR1998PLC033943`, Board Report printed p.19 (NSE PDF extracted page P21). The schedule gives the dividend period, per-share dividend, payment date, future IEPF transfer due date and aggregate unpaid amount as at 31-Mar-2026:
  - FY2019-20 final: ₹1/share; paid 12-Oct-2020; ₹12.73 lakh unclaimed; transfer due 30-Oct-2027.
  - FY2020-21 final: ₹2/share; paid 14-Sep-2021; ₹18.56 lakh unclaimed; transfer due 29-Sep-2028.
  - FY2021-22 final: ₹2/share; paid 08-Sep-2022; ₹14.19 lakh unclaimed; transfer due 30-Sep-2029.
  - FY2022-23 final: ₹2/share; paid 14-Sep-2023; ₹14.14 lakh unclaimed; transfer due 03-Oct-2030.
  - FY2023-24 final: ₹2/share; paid 11-Sep-2024; ₹17.69 lakh unclaimed; transfer due 03-Oct-2031.
  - FY2024-25 final: ₹2/share; paid 12-Sep-2025; ₹18.3120 lakh unclaimed; transfer due 02-Oct-2032.
- Added six aggregate-only records DIV-0019–DIV-0024 to `issuer-dividend-disclosures.csv`; record count increased 22→28. Each record identifies the report FY2025-26, the underlying dividend FY, amount unit (INR lakh), as-of date, due date and the same primary NSE report URL. Future transfer due dates are not recorded as completed IEPF transfers.
- Cross-checked the report's separate historical transfer statement: FY2017-18 final dividend and FY2018-19 interim dividend, together with associated shares meeting the seven-year rule, were transferred to IEPF during FY2025-26. This remains an issuer-reported aggregate statement; no amount or quantity is stated in the passage. The existing VFS-0124 annual-report disclosure records this separately from the six future-due balances.
- The same report's Corporate Governance printed p.51 (PDF extracted page P53) states the unclaimed suspense account at 31-Mar-2026 held 1,510 shares for 2 holders; the annual-report aggregate record already captures this, with no shareholder identities or folio-level content.
- MCA public IEPF nodal-officer search is available as an interactive company-name lookup and disclaims legal use; this run's indexed official result independently re-surfaced the 22-Oct-2021 IEPF nodal register row for CIN L35999HR1998PLC033943. It is historical nodal-route evidence only, not proof of a current IEPF-2 filing. Current public IEPF-2 search by CIN was not completed; status remains not checked. Sources: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html and https://www.iepf.gov.in/IEPF/pdf/NodalOfficersList_22102021.pdf#page=64.
- Source: NSE-hosted 77th Annual Report FY2025-26, filed 31-Jul-2026, https://nsearchives.nseindia.com/annual_reports/AR_30093_JMA_2025_2026_A_3324796_31072026143958.pdf (Board Report printed p.19; Corporate Governance printed p.51). Retrieved/reviewed 17-Dec-2026. Page text reviewed via searchable PDF; SHA-256 not computed because direct binary download failed in this environment.
- Pre-commit validation: all 28 data rows in issuer-dividend-disclosures.csv match the 14-column header; record IDs unique; the six new due dates and amounts match the source schedule; no investor-wise data included. Full repository CI is still required on the resulting PR branch.
- PR #50 was merged after all six check-runs for head 922bf2e171c7176bbc132f8d8bf82329dc3aaf04 completed successfully (site/mobile checks, CodeQL Python/JavaScript/actions analyses and GitLab mirror). Merge commit: 54db0a1196f895e57e448d6ebebfb0a661647e6a. The new batch is on a separate branch and has not been deployed.
- Privacy: only aggregate rupee balances, dates, and aggregate suspense counts were recorded. No names, folios, PAN/Aadhaar, bank details, addresses, DP/client IDs, signatures, OTPs, or investor-wise IEPF-4 data were accessed or published.


## 17 December 2026 — dividend disclosure ID collision and PDF page-link quality repair

- Post-append parser QA found four pre-existing duplicate record IDs in issuer-dividend-disclosures.csv: DIV-0004, DIV-0005, DIV-0006 and DIV-0007 each appeared twice for different issuers. These were genuine identifier collisions, not duplicate disclosure content. Preserved both records and reassigned only the later conflicting records to DIV-0025 through DIV-0028; no source facts were changed.
- Re-ran the entire CSV parser: 28 data rows, 14 columns each, 28 unique IDs. This closes the identifier uniqueness defect in this register.
- Corrected the six new JMA annual-report links to PDF viewer page 22. The annual report's extracted page marker P21 corresponds to the physical PDF page 22; printed report page is 19. The previous #page=19 fragment would have opened the wrong page.
- These are data-integrity corrections within the same batch; PR #51 must be revalidated on the new head before merge.
