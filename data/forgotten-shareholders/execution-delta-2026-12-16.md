# VARTA Forgotten Shareholders — execution delta
**Date:** 16 December 2026 (IST)  
**Repository:** `ashubagri/Varta`

## Work executed in this session

### 1. MCA OGD pipeline retest
- Verified the Ubuntu-runner recovery commit: `8c8e8bedb6c825746a41651eb80240a4263630bd`.
- GitLab mirror for the runner-recovery commit completed successfully: run [49742159286](https://github.com/ashubagri/Varta/actions/runs/49742159286).
- VARTA site checks completed successfully: run [49742159066](https://github.com/ashubagri/Varta/actions/runs/49742159066).
- The actual MCA sync retest **failed**: [run 49742039127](https://github.com/ashubagri/Varta/actions/runs/49742039127).
- Job logs confirm the API secret is configured, DNS resolves, but TCP/TLS to `api.data.gov.in:443` is refused or times out even from Ubuntu. `www.data.gov.in:443` succeeds. The authenticated OGD query was never completed; the importer was skipped.
- The status-manifest commit at the end of that run was also rejected because the remote `main` branch advanced during the job (`fetch first`). This is a separate commit-race issue; the workflow already has a concurrency group, but a push/rebase retry is still needed for status writes after unrelated concurrent commits.
- Conclusion: changing Windows to Ubuntu did not restore API access. This is not evidence of an invalid API key. No fresh company-master data, dataset vintage, raw file hash, or new candidate rows were obtained. Existing 70 rows remain the old starter cohort, not a national MCA import.

### 2. Official-source discovery
- MCA's official OGD resource page advertises the RoC-wise Company Master resource with monthly granularity and fields including CIN and CompanyName. The page says the underlying data is only up to **03-Nov-2023**; its catalogue update date of **13-Oct-2026** must not be mistaken for the underlying data vintage: https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data
- MCA's official STK-7 archive search listing advertises a 07-Dec-2026 ROC-C-PACE batch described as 1,210 companies across 31 states. The landing page is not retrievable by the current page reader, so no file bytes, SHA-256, row count or CIN validation were obtained: https://www.mca.gov.in/content/mca/global/en/data-and-reports/rd-roc-info/companies-struck-roc.html
- The MCA homepage reports 4,938 company strike-offs in November 2026 and 2,223,344 active companies as of 30-Nov-2026. These are aggregate KPIs only, not issuer-level records: https://www.mca.gov.in/

## Current cohort and work queues
- 70-name starter cohort: 1 exact-name candidate, 34 alias candidates, 35 unresolved no-match candidates. None of these counts is a count of fully verified historical issuer identities.
- Annual-report queue: 350 issuer-periods; 10 reviewed, 5 access-restricted, 335 not yet checked (per current work log snapshot).
- IEPF index: 140 issuer/form checks; no new original issuer-specific IEPF-2/IEPF-4 filing evidence was added in this session.
- No investor-wise IEPF-4 data was accessed or published.

## Immediate next steps
1. Replace the OGD API dependency with a permitted acquisition route: retrieve the official catalogue ZIP/resource through its public download path or use a human-completed CAPTCHA export where required; preserve raw bytes, URL, retrieval time, SHA-256 and data vintage before parsing.
2. Fix the workflow status-manifest push race with a bounded fetch/rebase/retry or a dedicated status branch/commit strategy; do not conceal a failed sync.
3. Continue independent issuer-level BSE/NSE primary-order and identity research while MCA API access is blocked.
4. Keep the 70-company cohort, 350 annual-report checks and 140 IEPF checks explicitly unresolved until primary evidence is captured.

## Evidence and safety boundaries
- A company strike-off is not an exchange delisting.
- A procedural suspension circular is not an issuer-specific suspension order.
- A missing search result is not proof of non-existence or no filing.
- No investor names, folios, PAN/Aadhaar, bank details, addresses, DP IDs or certificate images are included.


## Workflow reliability repair
- Updated `.github/workflows/ogd-company-master-sync.yml` so both the candidate-file commit and the status-manifest commit run `git pull --rebase origin main` before pushing. This addresses the observed non-fast-forward rejection when another commit lands during the scheduled job.
- Commit: `7b4a83576ac43bfd822df14a7fd9e7c88679bd0c`.
- This does not solve the independent OGD API network block. The push-triggered retest must confirm that the status manifest is committed even when the OGD preflight fails.


## Exchange evidence batch — 16 December 2026

### Four issuer-specific NSE compulsory delistings upgraded
The following rows were added to `delisting-evidence-register.csv` and their corresponding rows in `nse-delisting-committee-order-index.csv` were upgraded from index-only leads to primary issuer-specific exchange evidence:

| Issuer | NSE symbol | ISIN | Operative delisting date | Primary exchange evidence |
|---|---|---|---|---|
| Poddar Housing and Development Limited | PODDARHOUS | INE888B01018 | 16-Oct-2026 | NSE committee order, NSE CML76832 circular and NSE CML77524 dissemination-board circular |
| Varanium Cloud Limited | CLOUD | Not confirmed from the retrieved official page | 22-Apr-2026 | NSE CML73740 delisting circular and CML74330 dissemination-board circular |
| Penta Gold Limited | PENTAGOLD | INE175Y01012 | 25-Jul-2025 | NSE committee order, CML69182 delisting circular and 02-Sep-2025 final public notice |
| S.S. Infrastructure Development Consultants Limited | SSINFRA | INE182Z01015 | 25-Jul-2025 | NSE committee order, CML69182 delisting circular and 02-Sep-2025 final public notice |

The two 2025 final public notices publish fair values of ₹18.19/share (Penta Gold) and ₹33.50/share (S.S. Infrastructure). Those are published exit valuations only; they do not prove that any particular shareholder was paid. No promoter names, addresses or other personal data were copied. The Varanium order-index date is recorded as 23-Mar-2026 while the PDF filename indicates 16-Apr-2026; that document-date discrepancy remains flagged rather than silently harmonised.

### New official source coverage
- NSE Delisting Committee index currently yields 30 issuer-order index entries in the repository; index presence is only an order retrieval lead unless the operative order and final notice are checked.
- MSEI official page exposes a dated 30-Sep-2026 delisted-companies XLSX. The official download URL was captured, but the workbook binary could not be downloaded in this run; raw-file hash and row counts are therefore not claimed.
- SEBI Annual Report 2025-26 Table 4.8 was added as an aggregate benchmark: FY2025-26 delisted scrips — BSE 60, NSE 13, MSEI 8. These are aggregate counts, not issuer-level records.

### Queue accounting after this batch
- Delisting evidence register: 17 event records total, including four new primary NSE issuer events; several older records remain provisional, partial or index-only.
- NSE Delisting Committee order index: 30 issuer rows; four now have issuer-specific operative evidence linked.
- Annual-report issuer-period queue: 350 rows — 10 reviewed, 5 restricted, 335 not yet checked.
- IEPF issuer/form queue: 140 rows — all 140 remain “Not verified; no issuer-specific original filing captured” in the current index snapshot.
- MCA OGD company-master import: still failed. The API key presence check passes, but GitHub Ubuntu runner reports connection refused / no route to host to `api.data.gov.in:443`; import skipped and no new raw rows obtained. See [run 49742739801](https://github.com/ashubagri/Varta/actions/runs/49742739801). The status-manifest commit step succeeded after `git pull --rebase`, confirming the non-fast-forward push-race repair worked in this retest.

### New commits in this research batch
- `836fa77cde7e63bd260d31e01fb2374d04afa41d` — four NSE delisting events added.
- `1dbeb1515f684c775aeba319543d6424ff412d15` — corrected S.S. Infrastructure order PDF reference.
- `1f5160797cf966e789c3da4c0033d21973417528` — NSE, MSEI and SEBI aggregate sources added.
- `e4e985638bebeb1fdb1664a7aadeb94d0560aed3` — four NSE order-index rows upgraded.

## Completion assessment
This is measurable progress, not project completion. The national MCA dataset is not imported; the 70-company identity cohort remains partially unresolved; the BSE/NSE/CSE historical universe is not fully reconciled; 335 annual-report periods remain unchecked; and all 140 IEPF issuer/form checks remain unverified. The four newly documented NSE delistings must not be used to infer individual investor entitlement, IEPF transfer or payment.


## Additional primary NSE evidence — two more issuers

Two additional rows were added to the issuer event register and their order-index rows were upgraded:

| Issuer | NSE symbol | Operative delisting date | Evidence |
|---|---|---|---|
| Jindal Cotex Limited | JINDCOT | 11-Nov-2024 | NSE Delisting Committee order (09-Oct-2024), NSE CML64876 delisting circular, NSE CML67280 dissemination-board circular, and MSEI circular MSE/LIST/16263/2024 confirming its platform suspension from the same effective date |
| Soni Soya Products Limited | SONISOYA | 05-Jul-2024 | NSE Delisting Committee order, NSE 34th Final Public Notice (05-Aug-2024) and NSE CML63287 dissemination-board circular reference; published fair value ₹24.91/share |

The Soni Soya final public notice includes personal promoter details; VARTA captured only the company, operative date and fair value, and excluded all names/addresses. The direct NSE archive copy of CML63287 could not be independently opened in this retrieval; the delisting date and fair value are supported by the NSE order and final public notice. Treat the Dissemination Board movement as a separately sourced status event, not a payment or entitlement finding.

### Updated counts
- Delisting evidence register: 19 issuer/event rows total; six issuer-specific primary NSE delisting events newly added in this session (Poddar Housing, Varanium Cloud, Penta Gold, S.S. Infrastructure, Jindal Cotex, Soni Soya).
- NSE committee-order index: 30 issuer rows; six have been upgraded with operative issuer-level evidence.
- Public page now displays the six-event sample and links to the downloadable issuer event register, NSE order index and official-source register.
- Automated evidence tests now cover unique event IDs, HTTPS source links, evidence limitations and the six issuer dates/symbols.


### Provenance correction
The Soni Soya event is supported for the 05-Jul-2024 delisting date and ₹24.91/share fair value by the primary NSE Delisting Committee order and NSE 34th Final Public Notice. The CML63287 Dissemination Board reference (reported move date 12-Aug-2024) was found through a secondary reproduction; the direct NSE archive PDF was not independently retrieved. The issuer register and NSE order-index row now explicitly distinguish this secondary lead from the primary delisting evidence. The public page links only the primary order/final notice for Soni Soya.


## Major BSE evidence batch ingested — 16 December 2026

### 134 new BSE issuer events added
Imported primary-notice rows from existing BSE source batches into the unified `delisting-evidence-register.csv`:
- 55 BSE events from notice 20170821-27, effective 23-Aug-2017. The notice states these issuers had previously been compulsorily delisted by NSE and were then delisted from BSE.
- 72 additional BSE events from notice 20231121-33, effective 23-Nov-2023. The source batch contains 73 issuers; Naisargik Agritech (scrip 531365) was already represented in the main register and was not duplicated.
- Five BSE 2018 status reversals: prior delisting rescinded and status changed to suspended effective 12-Oct-2018.
- Two BSE 2026 compulsory delistings effective 09-Sep-2026: Niwas Spinning Mills (521009) and White Organic Retail (542667).

### Validated register counts
- Unified delisting evidence register: **153 event records**, all with 11 columns, 153 unique event IDs, and HTTPS source URLs.
- Exchange split: BSE 140, NSE 10, Calcutta Stock Exchange 2, Delhi Stock Exchange 1.
- The 2017 BSE batch contains 55 notice-level issuer events; the 2023 BSE batch contains 73 including the one pre-existing Naisargik record; five 2018 BSE rescissions are retained as status corrections, not final delistings.
- Naisargik's 2023 BSE event appears once in the unified register. A row-presence test guards against duplication.
- Added the BSE 2017, BSE 2023, BSE 2018 status-correction and BSE 2026 notice sources to the official source register.
- Updated the public Forgotten Shareholders page to link the 153-record unified register and the 55/73 issuer batch files.
- Added automated tests for 153-row count, unique IDs, 55/73 BSE batch totals, five status reversals and the no-duplicate Naisargik event.

### Remaining limitations
These are notice-level exchange events, not complete legal/security histories. CIN and ISIN continuity, current MCA status, later restoration, exit-offer value/payment, liquidation and IEPF transfer must be checked separately. A 2018 rescission means the earlier delisting cannot be treated as final without checking later events. The 2017 batch source notes starred companies under liquidation, but the VARTA source CSV does not individually encode those flags; no issuer-specific liquidation status is inferred.

### New commits
- `6b3b455910bfb75d739af657e1443c8b54e0f322` — 134 BSE event records imported.
- `ef4ca4dd01f39615941589eb0027fadd21054dbb` — four BSE official source records added.
- `cafdbac721fef3556278602256de39d235f761ea` — research README updated.
- `3af6e3154e1739cbae4d33bd07e12eb036fd6914` — public page links to complete event register and BSE batches.
- `2af8a92be1244a7e7294eb7fa777a84bb9fb59f2` — BSE batch and status-reversal tests added.


### Searchable public exchange-event tool
- Added `exchange-event-search.html`, a browser-side search over the 153-row delisting/status-correction register.
- Search supports issuer name, scrip code/evidence text, event date and exchange filter (BSE, NSE, Calcutta Stock Exchange, Delhi Stock Exchange).
- The page loads the public CSV directly, checks the expected 153-row dataset, renders using DOM text nodes (no `innerHTML`), and fails closed with a data-load message rather than inventing no-match results.
- Linked the search tool from the main Forgotten Shareholders page.
- Added automated tests for dataset count, exchange filters, safe text rendering, and the main-page link.
- Commits: `f2e7ac5ec9fbf30b7c8a833d2a8d71c972a835f6` (new search page), `8b9059cba05c36bace2fe029062b536c75697fbe` (main-page link), `8c56bd6a6fb5baca3e53a92120204dbd49082c2d` (tests).


### SEBI 1999 cohort issuer upgrade — Naisargik Agritech (India) Limited
- Matched VFS-0041 to BSE notice 20231121-33, row 44: Naisargik Agritech India Ltd., BSE scrip 531365, compulsory delisting effective 23-Nov-2023.
- Upgraded `company-history-events.csv` event EVT-0008 from provisional secondary lead to Verified primary BSE notice evidence.
- Updated `issuer-security-history.csv` SEC-0013 to store the verified BSE scrip code 531365 only. Removed the secondary ISIN value from the identifier field; the conflict between SEBI directory INE425001018 and secondary market data INE360M01015 remains explicitly unresolved.
- Updated VFS-0041 in `issuer-verification-register.csv`: one verified history event; BSE delisting effective 23-Nov-2023; later BSE status and current legal status not established.
- Updated the public Naisargik issuer page with the primary BSE notice and retained the ISIN caveat.
- Added an automated regression test that prevents the unresolved ISIN from being promoted while the BSE event is verified.
- Commits: `0c618c24b5789f5842718accdec6d3cc157ce0cb` (event), `b1326b1f8562ad4dc95e2d4388dbe82f2e6411f6` (security), `ae5d229d00aaba6a5d4c725ec9a8eb5fd73f1e42` (issuer verification), `8eb174e30d241e5a72f1dd6a4240bdafb84f90ad` (public profile), `835f65d96104891da45b5d21b06268916f5ce890` (regression test).


## VARTA monetisation launch preparation — 16 December 2026

### Public commercial pages and lead path updated
- Updated `partner.html` with three scoped earning paths: the proposed ₹7,500 Knowledge Brief pilot; quote-after-feasibility historical Issuer History Dossier; and quote-after-scope Corporate-action Reconstruction. Added VARTA Awakening video-script, series and clearly disclosed sponsorship enquiry options.
- Published `sample-issuer-history-report.html` based on the ACME Spinners sample. It shows primary-source evidence and clearly leaves BSE/NSE security continuity, ISIN, delisting, RTA, IEPF and individual entitlement unresolved where not established.
- Added a professional research enquiry path from the homepage and Forgotten Shareholders page. Basic public investor education and official IEPFA/MCA routes remain free.
- Published `commercial-disclosure.html` covering paid research, sponsorship, future advertising/affiliate links, editorial independence and privacy.
- Added links to commercial services and disclosure from homepage, About, Privacy and Forgotten Shareholders pages; added the sample and disclosure URLs to `sitemap.xml`.
- Updated `GROWTH_PLAN.md`, the commercial pilot description and outreach drafts. No prospect outreach has been sent.

### Analytics and privacy change
- Reworked `analytics.js`: optional Google Analytics 4 and the first-party page counter are now denied by default on pages loading this script; they start only after an explicit visitor acceptance. Visitors can reject optional analytics or reopen the choice from the Privacy page. Advertising storage and personalisation signals remain denied.
- Updated `privacy.html` to describe the GA4 measurement, first-party page/referrer counter, consent choice and current absence of AdSense/affiliate code in the repository.
- This is a basic site-level consent control, not a certification of legal compliance in every jurisdiction. Pages that do not load `analytics.js` are not covered by this specific control; other third-party widgets such as Google Translate have separate provider requests.

### Commercial status — honest baseline
- The ₹7,500 Knowledge Brief is a proposed introductory pilot price already shown on the site; it is not evidence of a paying customer or validated recurring demand.
- Historical issuer dossiers and corporate-action research are quote-after-scope only. No standard fee is advertised before source feasibility and effort are checked.
- Current public enquiry route is the LinkedIn profile linked from the Work with VARTA page.
- No email address, merchant/payment-provider account, payment link, UPI/bank details, online checkout, AdSense publisher code or affiliate integration is configured in the repository. No such credentials or payment details have been invented or published.
- Discovery interviews: 0 confirmed; paying customers: 0; revenue recorded: ₹0; prospect outreach: not sent.
- The site cannot automatically collect payment until the owner configures a legitimate payment provider/account and supplies the provider's approved payment link or integration. This is not something a static GitHub Pages code change can create.
- AdSense status is unknown and cannot be read from the repository. Google requires original/high-quality content, clear navigation, site access and policy compliance; approval is Google's decision.
- YouTube Partner Program status is unknown because YouTube Studio > Earn is not accessible from this repository. The internal monetisation checklist records the official current eligibility routes and thresholds.

### Files added or updated
- Added `sample-issuer-history-report.html`.
- Added `commercial-disclosure.html`.
- Added `data/monetization-launch-checklist.md`.
- Added `tools/test_monetisation_launch.py`.
- Updated `partner.html`, `index.html`, `forgotten-shareholders.html`, `about.html`, `privacy.html`, `analytics.js`, `sitemap.xml`, `GROWTH_PLAN.md`, commercial pilot description and outreach drafts.
- Latest code commit at time of this entry: `bc5c16434e396d1b55a355231fb1a30068722480` (monetisation regression tests).

### Validation state
GitHub Actions site-check run `49746243306` and Pages deployment run `49746241074` were queued when this note was written. The latest changes must not be called deployed or test-passed until those runs complete successfully.


## Automation sprint delta — 16 December 2026, 13:46 IST

### Highest-priority MCA source/import work
- Rechecked the official OGD catalogue and resource page. The Company Master catalogue shows an update timestamp of 13-Oct-2026, while the resource page states the underlying records are only up to 03-Nov-2023. The two dates are not interchangeable. Sources: https://data.gov.in/catalog/company-master-data and https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data.
- The official OGD resource endpoint is `https://api.data.gov.in/resource/4dbe5667-7b6b-41d7-82af-211562424d9a`. The resource page could not be opened by the current web reader; the earlier GitHub Actions diagnostic already records the separate TCP/TLS failure from the runner. No authenticated API call, raw download, hash or new import rows were obtained in this run.
- Reviewed the official MCA CDM data framework dated November 2026. It identifies Name Reservation & Name Change as CAT-1 Open Access (row 20), Strike-off / Restoration as CAT-1 Open Access (row 50), Merger / Amalgamation / Arrangement as CAT-2 Registered Access (row 52), and IEPF-2 / investor-wise IEPF-4 as CAT-3 Restricted Access. These classifications guide lawful source selection; they do not by themselves prove that a particular public bulk export endpoint is available. Source: https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf.
- Updated `national-issuer-import-runbook.md` with those dataset routes, the access boundaries and the critical 2023-vintage vs 2026-catalogue-date distinction.
- Added two offline regression tests to `tools/test_import_ogd_company_master.py`: preserve the API's own dataset vintage separately from retrieval time; do not fill a missing API vintage from the catalogue timestamp.
- Commits: `1f68e498917e0fc58dff49cb2aa2e1de33bed114` (provenance tests); `98be78c58a8786564c1ff6ec505c420c9b542397` (runbook update).

### Counts and status
- National MCA company-master import: still 0 newly imported rows in this run; no national row-count claim.
- 70-company starter cohort: unchanged; prior reviewed state remains 1 exact-name candidate, 34 alias candidates and 35 unresolved no-exact-name results. These are not verified legal identities.
- Annual-report issuer-year queue: 350 rows; prior state 10 reviewed, 5 access-restricted, 335 not yet checked.
- IEPF issuer/form queue: 140 rows; no new issuer-specific original IEPF-2/IEPF-4 evidence captured.
- Delisting evidence register and exchange evidence: no new issuer events in this run.

### Blockers and next actions
1. **MCA OGD API network:** recent GitHub-hosted runner cannot establish TCP/TLS to `api.data.gov.in:443`; this does not prove the API key is invalid. Re-test from a permitted network or use a human-completed official CDM/OGD export; never bypass CAPTCHA.
2. **Official name-change dataset:** determine whether the CDM CAT-1 dataset has a published downloadable resource and licence; if a file is available, preserve raw bytes, metadata and SHA-256 before parsing.
3. **Company cohort:** use the name-change source to work through the unresolved/alias cases without merging on name similarity alone.
4. **Annual reports and IEPF:** continue independent issuer/year checks using public issuer/exchange disclosures; restricted investor-wise data remain out of scope.

### Validation
- Changed Markdown/test content was checked for required source identifiers, access classifications and separate vintage/retrieval assertions before commit.
- GitHub Actions test execution for the new regression tests has not yet been observed in this run; do not call the tests passed until CI reports success.


### Additional MCA dataset mapping relevant to shareholder wealth reconstruction
A closer review of the official framework table (page 3) identified:
- Row 20 Name Reservation & Name Change — CAT-1 Open.
- Row 23 Share Capital Alteration — CAT-1 Open; its published description includes share-count/class/face-value changes and increase, reduction, consolidation, subdivision, reclassification and issue/allotment information. This is a useful official issuer-level research source for rights/bonus/split leads, but it does not establish a particular shareholder's entitlement or allotment.
- Row 22 Company Conversion / Status Change — CAT-1 Open.
- Row 50 Strike-off / Restoration — CAT-1 Open.
- Rows 28 Capital Reduction, 29 Buy-back and 52 Merger/Amalgamation/Arrangement — CAT-2 Registered Access.
- Rows 24 Securities Allotment, 25 Shareholding & Members, 27 Share Transfer/Transmission and IEPF-2 / investor-wise IEPF-4 — CAT-3 Restricted Access. These are not to be copied into VARTA's public dataset.

The runbook now explicitly maps these source classes to the shareholder-history workflow and prevents restricted allottee/holder-level information from entering the public archive. Official framework: https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf.

Additional runbook commit: `6f1b0fbeb150d8bfd5105fc99902ae30bfa55269`.
