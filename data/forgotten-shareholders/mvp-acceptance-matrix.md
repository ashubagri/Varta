# VARTA Forgotten Shareholders — MVP acceptance matrix

**Checkpoint:** 15 December 2026, after successful site-check 49457789527, Pages deployment 49457787492 and GitLab mirror 49457789168 for commit `96de3166c156fafb109425a9150e936c0b463583`  
**Scope:** five priority investor journeys. This is a test plan and evidence ledger; passing smoke tests do not by themselves establish full production acceptance.

## Release rule

Do not call the product a completed MVP until every journey below has passed full end-to-end functional testing, the certificate scanner's privacy boundary has been verified with browser network inspection, manual accessibility/workflow checks are complete, and the deployed site has been rechecked after the latest commit.

## Five priority journeys

| Journey | Current repository component | Minimum acceptance test | Current status |
|---|---|---|---|
| Search public IEPF issuer evidence | `iepf-filing-index.html` | Load both public CSV sources; search by issuer and VARTA ID; filter form/status; open source links; show empty/error states; clearly distinguish unverified, restricted and confirmed evidence | Built; automated smoke test passed for 150-row count, 6 issuer disclosure examples, VFS-0032 search (2 rows) and source links; full filter/error-state acceptance not yet evidenced |
| Reconstruct company history | `company-history-tracker.html` | Load issuer, listing, security and event registers; search exact issuer/VARTA ID; display source and evidence status; keep conflicting CIN/name/security links separate; export results | Built; automated smoke test passed for 75 issuer entries (70 original SEBI cohort plus 5 supplemental issuer entries), event rendering and verified-status filter; search/export/conflict cases still need full acceptance |
| Calculate corporate actions | `corporate-action-calculator.html` | Reject missing source/reviewer evidence; enforce chronology and supported event types; calculate only accepted events; export event ledger; label result as indicative quantity, not proof of ownership/current balance | Built; automated smoke test passed for chronology rejection, missing page/clause evidence and a 100 × 2:1 = 200 calculation; export and broader event-type cases still need acceptance |
| Scan a share certificate | `certificate-decoder.html` | Process a synthetic image locally; verify no upload/network transfer of image or OCR text; show redaction warning; treat OCR and issuer matches as suggestions; clear temporary data on reset/close | Synthetic-image OCR passed in Chromium; OCR recovered the unique `928314` sentinel. Request monitor observed only GET/HEAD requests, no request bodies and no sentinel in URLs. Explicit per-run Tesseract worker termination on reset/pagehide is implemented; runtime cancellation-under-load and independent manual network review remain open |
| Create a claim roadmap | `recovery-pathway.html` and `claim-assistance.html` | Test physical/demat, alive/deceased holder, IEPF, suspense, duplicate-certificate and transmission branches; show official-source checks; never promise recovery or ask for unnecessary identifiers | Automated smoke test passed for IEPF + deceased/no-Will + lost-certificate branch; remaining branches and correspondence builder need full acceptance |

## Cross-cutting release gates

- [x] Automated Chromium smoke tests cover the five journeys at desktop width (IEPF, company tracker, corporate-action calculator, certificate text-hint logic and one claim-roadmap branch).
- [x] Automated Chromium checks passed for 29 pages at 360px, 390px and 768px widths (87 responsive page/viewport checks); nine functional recovery journeys also passed, including all seven correspondence routes, recipient directory save/search/filter/export and entitlement arithmetic. This is not full manual mobile workflow acceptance.
- [ ] Full manual end-to-end workflow testing for all five journeys in a current desktop browser.
- [ ] Full interactive workflow testing for all five journeys at a narrow mobile viewport.
- [ ] Search datasets load successfully and provide a clear failure message if a CSV cannot be fetched.
- [ ] CSV registers have consistent field counts, unique IDs where required, and no broken exact-key joins.
- [ ] No private shareholder identity, folio, certificate number, PAN/Aadhaar, bank details, address or unredacted certificate is committed to public research data.
- [x] Automated synthetic-image OCR/network smoke test passed: actual OCR recovered the unique text sentinel; browser request monitoring saw only GET/HEAD requests, no request bodies and no sentinel in URLs. This verifies the tested path, not every browser internal or third-party CDN supply-chain behaviour.
- [ ] Independent manual network review remains open. Explicit worker termination is implemented; runtime reset/pagehide cancellation-under-load still requires a browser test.
- [ ] Keyboard focus, labels, button names, table headings and visible error messages are usable.
- [ ] Every material claim or corporate-action event links to source evidence and carries a verification state.
- [ ] Coverage limits and restricted-data boundaries are visible to users.
- [x] GitHub Actions site-check workflow 49453872766 completed successfully for commit `90bb5a99a190e5ecf2a110d97e9a85453c07f026`; 16 Python unit tests passed, 169 HTML files and local links validated, SEO audit reported zero warnings, 87 responsive checks and nine functional recovery journeys passed, including synthetic-image OCR privacy assertions.
- [ ] GitHub Pages deployment for the latest issuer-data and public-page commits is pending; the earlier preview remains live until the newest deployment succeeds.
- [x] GitLab mirror workflow 49453872668 completed successfully for commit `90bb5a99a190e5ecf2a110d97e9a85453c07f026`; the later Epic Enzymes / G P Industries mirror is pending.
- [ ] Re-run these release checks after any subsequent code change. The current site-check run for `ad6afb11e0ca8e6e61765805e313f46ebaa9ca7d` is in progress; Pages deployment is queued.

## Remaining release blockers

1. Run a browser test that starts OCR, resets or navigates away while recognition is active, and confirms worker termination without stale output; independently review network traffic.
2. Complete the full manual branch matrix for claim roadmap and claim correspondence builder.
3. Complete search/filter/export/error-state checks for the IEPF and company-history tools, plus broader corporate-action event/export cases.
4. Complete keyboard, accessibility and visible error-state review.

## Current evidence snapshot

The live default-branch checkpoint at commit `96de3166c156fafb109425a9150e936c0b463583` records 121 issuer-verification rows, 60 historical-listing evidence rows, 78 security-history rows, 91 identity observations, 31 company-history events and a 217-name CSE notice cohort. These are row counts, not counts of fully verified companies. The 70-company starter cohort and the CSE 217-name cohort are separate research populations.

The public IEPF workqueue contains 140 issuer/form rows (70 issuers × IEPF-2 and IEPF-4). The annual-report workqueue contains 350 issuer-period rows; the latest recorded audit counted 10 reviewed and 340 not reviewed. Restricted investor-wise IEPF records are not accessed or copied.

## Next execution order

1. Independently re-open the deployed platform and five feature journeys in a live browser; the web page fetch attempt was inaccessible in this run even though the Pages deploy job succeeded.
2. Complete manual network/privacy review and confirm OCR reset/pagehide cleanup; the synthetic OCR sentinel/network test passed, but reset during an active OCR worker has not been tested.
3. Complete keyboard/accessibility and manual mobile workflow acceptance.
4. Finish IEPF/company-history search, export and error-state checks plus broader corporate-action event cases.
5. Continue the CSE serial 52 cohort research while maintaining the issuer/security identity boundary.

## Status vocabulary

- **Built:** code/page exists in the repository.
- **Tested:** a repeatable test has been run and evidence recorded.
- **Verified:** a claim is supported by an appropriate current primary source.
- **Blocked:** required evidence or capability is unavailable.
- **Not yet evidenced:** no reliable test or source record has been captured; this is not a pass.


## 15 December 2026 — Automation run 10: product-first MVP QA and OCR privacy gate

- Inspected the current default-branch README, product landing page, five feature pages, progress log, MVP acceptance matrix, six core research CSVs, sitemap, browser test script and recent GitHub commits/workflows before editing.
- Refreshed live CSV row counts directly from GitHub: issuer verification 116; historical listing evidence 54; security history 70; identity observations 86; company history events 29; CSE notice cohort 217. Separate starter workqueues remain 70 issuer names, 140 IEPF-2/IEPF-4 issuer/form rows and 350 annual-report issuer-period rows; the latest documented annual-report audit is 10 reviewed / 340 pending. Register rows are not completed issuer histories.
- Confirmed the previous site-check run 49453135020 succeeded for commit 07c1a983b0b208035985a07a28b9caec2fa704c8. Its job logs show Python compilation, 16 unit tests passing, site HTML/local-link validation across 169 HTML files, and 91 Chromium page/viewport checks across 29 pages at 360px, 390px and 768px. The site checker reported eight sitemap coverage warnings at that commit.
- A follow-up commit 9c6058930f1a445fa56c3b83896d1ba8218d871a added the eight missing shareholder-tool URLs to sitemap.xml. A synthetic-image OCR privacy test was then added in commit e6399b07f6cbfa4a6c4a3bc8ca0de7ffe85440d5 and strengthened with a unique synthetic text sentinel in commit ad6afb11e0ca8e6e61765805e313f46ebaa9ca7d. The test creates an in-memory synthetic image, runs actual OCR in Chromium, checks extracted sentinel text, and asserts no non-GET/HEAD requests, no request bodies, and no sentinel in request URLs. This is a test design now committed; it is not yet counted as passed.
- At time of inspection, site-check run 49453399401 for ad6afb11... was in progress, Pages deployment run 49453398544 was queued, and GitLab mirror run 49453399613 had completed successfully. The prior site-check run 49453381439 was cancelled after a newer commit superseded it. No deployment is claimed for the latest commit.
- Updated this acceptance matrix with the 91-check result, expanded journey coverage, sitemap warning and pending synthetic OCR privacy test. No new issuer records were added in this product-first run; no research row counts were inflated.
- Remaining blockers: wait for the current synthetic OCR/privacy browser test and site-check; verify the Pages deployment after the latest commit; confirm the sitemap warnings are cleared; perform an independent browser-network review (the automated assertion covers browser-observed requests but does not inspect all browser internals); complete manual keyboard/accessibility and branch acceptance. The OCR engine script is loaded from a public CDN, while the selected certificate image is passed to in-browser Tesseract; CDN delivery is a third-party code dependency and must remain disclosed/subject to supply-chain review.
- MVP status: deployed MVP preview only, not accepted. All five feature pages exist; automated workflow coverage has expanded substantially, but the latest OCR privacy test and deployment are not yet passed.
- Next work: inspect current run results; if OCR test passes, record it and rerun site checks after any corrections. Then verify live Pages deployment, complete manual route/accessibility checks, and continue the CSE issuer queue separately.

## 15 December 2026 — Automation run 11: product-first release-gate refresh

- Inspected the live default-branch README, forgotten-shareholders landing/platform pages, Old Shares Problem Solver, corporate-action calculator, certificate scanner, claim-assistance page, MVP acceptance matrix, progress log, data README, all six research/workqueue CSVs, workflow definitions, recent commits and current GitHub Actions runs before editing.
- Current default-branch head at inspection: `96de3166c156fafb109425a9150e936c0b463583`. The repository is public, writable by the connected GitHub app, and uses `main`.
- Refreshed exact CSV data rows from the live default branch: issuer verification 121; historical listing evidence 60; security history 78; identity observations 91; company history events 31; IEPF issuer/form index 140; annual-report issuer-period coverage 350; original SEBI 1999 starter cohort 70; CSE 2023 notice cohort 217. These are row counts, not completed issuer histories. Annual-report statuses remain 10 reviewed, 5 marked restricted/login-or-paid-access, and 335 not yet checked. Restricted means unavailable through the permitted public route; it is not a “not filed” conclusion.
- Inspected the scanner implementation. It accepts supported raster formats up to 15 MB, processes the selected File in the browser via Tesseract.js, warns users to redact sensitive fields, does not persist OCR text/image, and clears form state on reset/pagehide. The run-ID guard prevents stale OCR completion from repopulating the form after reset. The underlying convenience `Tesseract.recognize` operation is not explicitly cancelled on reset; active-worker termination/reset-under-load remains a manual test gap. The OCR library and language data are loaded from jsDelivr CDN, which remains a third-party code dependency and supply-chain/privacy disclosure.
- Current acceptance matrix already records the synthetic OCR test as passed: Chromium extracted the unique synthetic sentinel; browser request monitor observed only GET/HEAD requests, no request bodies and no sentinel in request URLs. This test is scoped to the exercised path, not every browser internal or CDN supply-chain behaviour.
- Latest GitHub Actions site-check run 49457789527 completed successfully for the current head. Job 152247054818 passed: 169 HTML files and local links validated; SEO audit reported zero warnings; 87 responsive page/viewport checks passed across 29 pages at 360, 390 and 768 px; nine functional recovery journeys passed. The workflow's Python compile/unit-test step also completed successfully; the acceptance matrix's prior recorded baseline is 16 Python tests.
- GitHub Pages deployment run 49457787492 completed successfully for the same commit; the build, report-build-status and deploy jobs all returned success. GitLab mirror run 49457789168 also completed successfully; the “Configure GitLab authentication” and “Mirror all branches and tags” steps succeeded. These results apply to the inspected SHA only.
- Attempted an independent web open of the deployed platform URL, but the web page fetch returned an internal accessibility error. Therefore deployment workflow success is verified, while independent live-page rendering could not be confirmed in this run.
- No issuer research rows were added in this product-first run. The research status snapshot is 121 issuer rows / 60 listing records / 78 security records / 91 identity observations / 31 company-history events; no aggregate “fully verified issuer” count is asserted because status strings are heterogeneous and several records intentionally preserve conflicting or provisional observations.
- Updated this acceptance matrix and progress log to replace stale run IDs/counts and record the successful OCR smoke test, site checks, Pages deploy and GitLab mirror. No restricted investor-wise data or personal certificate data was accessed or added.
- MVP decision: repository/deployed preview is available, but MVP is **not accepted**. Remaining gates include independent live-browser verification, manual reset/pagehide cleanup under active OCR, manual keyboard/accessibility review, full mobile workflow tests, and remaining IEPF/company-history search/filter/export/error-state plus broader corporate-action event acceptance.
- Next priority: run the active-OCR reset/cleanup test and independent live-browser/network review; then complete manual accessibility/branch acceptance. Continue CSE issuer research in a separate small batch (next register serial 52) only after primary-source matching is available.

- Final re-fetch QA detected three pre-existing malformed CSV rows (one historical-listing row missing its trailing `last_reviewed` field and two company-history rows missing their trailing `review_notes` field). Added only the missing trailing empty fields; no source claims or event values were changed. Re-fetched all eight checked CSVs: row widths now match headers in every record; unique VFS/HLE/SEC keys remain clean and there are zero orphan issuer references in listing/security registers.


## 15 December 2026 — Automation run 12: active OCR worker lifecycle repair

- Inspected current README, progress log, acceptance matrix, certificate scanner, scanner tests, eight research/workqueue CSVs and recent commits/workflows before editing.
- Refreshed live row counts: issuer verification 121; historical listing 60; security history 78; identity observations 91; company-history events 31; IEPF issuer/form 140; annual-report periods 350; SEBI 1999 starter cohort 70; CSE notice cohort 217. These are register rows, not fully verified issuer histories. Annual-report status distribution was not recomputed in this unit.
- Repaired scanner lifecycle: replaced convenience Tesseract.recognize with a per-run Tesseract worker, terminated it in run cleanup, and explicitly terminated active OCR on reset and pagehide. A worker created after reset is immediately terminated before activation. CDN delivery remains disclosed.
- Extended Python regression assertions for createWorker/recognize/terminate and reset/pagehide hooks. This is static coverage, not a real browser cancellation-under-load test.
- Commits: scanner `636d41ac461520109facf2b6dc6fd353208ec380`; regression test `a825d2a64c1c67fd0be5747a0cfef8a5a4731330`.
- Re-fetched eight CSVs: rows/columns 121/16, 60/27, 78/14, 91/9, 31/20, 140/16, 350/12 and 70/9. CSE cohort remains 217. No CSV data changed in this unit.
- Workflow status for implementation commit: site checks run 49467006406 pending; GitLab mirror run 49467006377 queued. Earlier success for da0edb8a does not establish success for this code.
- MVP remains a preview, not accepted. Runtime active-reset test, manual network review, keyboard/accessibility, full mobile journeys, remaining IEPF/company-history filter/export/error tests and broader corporate-action event cases remain open.
- No new issuer research in this product-focused unit. Next research queue remains CSE notice serial 52, Gloria Chemicals Industries Ltd, subject to primary-source matching.
- No restricted investor-wise data, personal shareholder data, certificate images or secrets accessed or committed. No external AI service invoked.


## 15 December 2026 — Active OCR reset browser regression added

- Added an end-to-end Playwright regression to `tools/check_mobile_pages.py`, which is already executed by the existing GitHub Actions site-check workflow.
- The test uses a generated synthetic PNG and the real Tesseract.js worker. It instruments (does not replace) `createWorker`, `recognize` and `terminate`; waits until `recognize()` has started; clicks Clear this session; then requires termination to settle.
- It checks the file input, OCR text, issuer/year/face value/share quantity/security and valuation fields remain empty; OCR is disabled; the status remains reset; and no post-reset non-empty write reaches the OCR textarea.
- Static regression assertions were added to the Python unit suite. The existing workflow installs Playwright and Chromium, so no paid browser service or additional hosted secret is required.
- **Runtime status: pending CI execution.** Code and assertions are committed, but the test is not marked passed until a complete site-check run executes this exact revision and reports success. If the real OCR engine finishes before the reset interaction, or the worker cannot be terminated cleanly, the browser test will fail rather than record a false pass.


## 15 December 2026 — Problem Solver / Company History integration

- [x] The Old Shares Problem Solver loads the canonical/historical alias register and uses exact alias or issuer-name matches to resolve a VARTA issuer ID.
- [x] A matched result provides a direct Company History Tracker link with the VARTA ID, so the same issuer's alias, event and security-history records can be reviewed together.
- [x] Static regression coverage added for alias loading, tracker deep-linking, event/security evidence sources and the no-automatic-identity-merge safeguard.
- [ ] Browser acceptance still required for exact alias, VARTA ID, ambiguous/partial name, no-match, failed-CSV-load and deep-link rendering cases.
- [ ] Confirm the company-history tracker renders the intended issuer after following the deep link on desktop and mobile.
- [ ] The source-backed issuer history remains cohort-limited; no national coverage or holder-level entitlement is implied.
- **Implementation commits:** `ebf77aad51cf51f56ff9bb2e0030ce52fbc923e6` (solver), `01342ccff7ede8e7527e691e2b71ae9a171f9933` (regression test), `eece7d9529f1f1418de8c12080e1668aafcae87b` (progress log).
- **Documentation log commit:** `eece7d9529f1f1418de8c12080e1668aafcae87b`. Re-run site checks and deployment for the current default-branch head before claiming the integrated change is live.


## 15 December 2026 — National company search expansion

- [x] Added reusable browser-side client for official MCA RoC-wise Company Master Data resource on data.gov.in.
- [x] Company History Tracker now supports exact legal company name or CIN/LLPIN lookup beyond the 70-name SEBI starter cohort.
- [x] Old Shares Problem Solver now offers the same optional national exact-name lookup and links national results back to the history tracker.
- [x] API key is visitor-entered, not embedded in source, and not stored in local/session browser storage or sent to VARTA. It is transmitted only to the official data.gov.in API request.
- [x] Exact-match limitations and safe no-match/API-failure language are explicit; no false claim of fuzzy or complete historical search.
- [x] Dataset vintage is disclosed: OGD catalogue metadata updated 13-Oct-2026; resource page states underlying company records are up to 03-Nov-2023.
- [ ] Browser/API acceptance with a real user key: exact CIN, exact legal name, no match, invalid key/quota, network/CORS failure, and no key persistence.
- [ ] Verify links and end-to-end journey on deployed Pages, desktop and mobile.
- [ ] Add a secure server-side scheduled national snapshot importer for fuzzy local search only after a private GitHub Actions secret is configured. Do not expose the key in static HTML/JS or commit history.
- [ ] Expand historical company-name, exchange/scrip, ISIN, corporate-action and successor evidence independently of the national company master; a national company identity row is not old-share entitlement evidence.
- **Implementation commits:** `f9529cb456575f1bea4733fad96910b0b0147a22` (API client), `a8dd2e481e49c7e14683ff44a720e3add99b6ca7` (tracker), `6cd7ea5371838c914a0adc3588f20c065a261df2` (solver), `71a22990d543cb87504c3fdc35563805d786f5bf` (static tests), `fc18fa9f1449e2a444e60431c1c9977154c366b6` (data-vintage disclosure), `bc6a26ed1cf9e07d4919480251959094628c6566` (progress log).


### Tracker rendering regression fix — 15 December 2026
- [x] Security-history table now renders after the asynchronous CSV load completes.
- [x] VARTA-ID deep links now dispatch the search update after pre-filling the company search.
- [x] Static regression coverage added for both behaviours.
- [ ] Confirm both behaviours in the real browser suite and on deployed Pages.
- Commits: `1d809eea03ba51379aff94ebf356fe895564e76e`, `a2acb54ef52fea17cc6d8747546a9e4ac38333eb`, documentation `a33e7d6ebafd1d347f63912c1eaa6dc6932165e0`.


## 15 December 2026 — Parallel MVP / CSE cohort search workstream

### Track A — Five-journey acceptance snapshot (repository review; not release acceptance)
| Journey | Current repository capability | This run's evidence / result | Release gate still open |
|---|---|---|---|
| Public issuer-level IEPF evidence | 140 issuer/form workqueue rows (70 × IEPF-2/IEPF-4), issuer-level public-disclosure register and access-classification note | Re-fetched CSVs; schema/header and restricted-data safeguards present. MCA framework categorises underlying IEPF-2/4 datasets as restricted CAT-3; no investor-wise scraping. | Public search/filter/export/error/empty-state browser acceptance and issuer-level primary-source review. Restricted does not mean not filed. |
| Company history | 70-name SEBI cohort, aliases, event and security evidence; national OGD exact-name/CIN lookup; now a separate local search of the official CSE 217 notice | Added a client-side CSE search over the 217-row official notice CSV, with name/scrip/serial search, source links, load-error state and strict 217-row integrity check. | Full desktop/mobile browser journey; historical issuer/security lineages remain incomplete. |
| Corporate-action calculator | User-configurable sourced event ledger and scheme-ratio arithmetic | Existing calculator reviewed: only manually attested "reviewer verified" events are applied; pending/conflicting excluded; HTTPS source and clause required. It explicitly does not authenticate documents or establish entitlement. | Browser tests for invalid dates/ratios, source rejection, multiple successors, rights, fractional/cash terms, mobile and accessibility. Manual attestation is not independent review. |
| Local certificate scanner | In-browser OCR, local rule-based hints, manual review, no remote AI; worker cleanup/reset protections and synthetic-fixture browser test added in prior work | Source review confirms cohort-limited search and human-review gate; no remote model claim. | Execute actual browser OCR + reset test on current head; verify network requests and object/file cleanup; test mobile and keyboard flow. |
| Personalized claim roadmap | Free-first route guidance with issuer/RTA, DP, IEPF, transmission and other routes; issuer evidence linkage | Source review confirms it keeps no-match and missing issuer/RTA/IEPF evidence distinct and states that issuer evidence is not personal entitlement. | End-to-end browser route cases, sensitive-input review, mobile/accessibility and official link validation. |

**MVP decision:** repository-ready preview only. Not accepted as a released MVP: all five journeys have not passed on the same final deployed revision, mobile/browser gates are not all complete, and Pages deployment has not been verified for this run.

### CSE 217 search addition
- [x] Added `js/cse-217-search.js` to search the existing CSE 23-Mar-2023 Rule 21(2)(b) notice index by company-name substring, CSE scrip code or notice serial.
- [x] Added a dedicated section to Company History Tracker and a direct CSV download.
- [x] Each result links to the CSE primary notice; source label and limits are explicit. No automatic CIN/ISIN/issuer merge.
- [x] Static checks require 217 rows, unique serials and unique scrip codes, notice date 2023-03-23, reference CSE/LD/15801/2023, official CSE URLs, safe DOM text rendering and explicit data-load failure.
- [x] Independent row check in this run: 217 parsed rows, 217 unique serials, 217 unique scrip codes, one notice date and one notice reference.
- [ ] Execute site/browser test and mobile test on final deployment.
- [ ] Research CSE issuers separately for CIN, admission date, class, legal status, successor, BSE/NSE/ISIN, RTA and investor route.

### Issuer research counters
- CSE 23-Mar-2023 notice cohort: 217 notice entries indexed; this is not 217 completed issuer histories.
- SEBI 1999 starter cohort: 70 notice names.
- IEPF workqueue: 140 issuer/form rows; underlying CAT-3 filing datasets remain inaccessible for general public issuer-by-issuer scraping. Issuer-specific public annual-report/notice evidence only counts when actually captured.
- Annual-report review: use the separate issuer-year register; a row marked restricted/access required is not reviewed and is not "not filed".
- This run did not promote any CSE issuer to verified legal/security lineage. No new issuer-specific verification count is claimed.

### Files / commits in this run
- `js/cse-217-search.js` — `f7e1ef6ee8b808e9602717d65ccbed8b54db0e17`
- `company-history-tracker.html` — `76fe4bf275064a24d1794d6a66ed4636aba720df`
- `tools/test_forgotten_shareholders_evidence.py` — `455e37b212351b21aff7f018a025cdf4bffd4db1`

### Validation / workflow status at checkpoint
- Re-fetched changed JS, HTML and Python test files from GitHub after writes.
- CSE CSV structural check: 217 records, no duplicate serials or scrip codes, source URLs point to cse-india.com.
- Full Python/browser test suite has not been executed locally in this run; static tests are committed for CI.
- Previous site-check workflow 49469624766 was cancelled; its only job "Validate HTML, links and mobile rendering" was cancelled. It is not a pass.
- Previous Pages run 49469623118 built successfully, but deploy and report-build-status jobs were cancelled. It is not a deployment confirmation.
- Previous GitLab mirror run 49469624816 remained pending with no jobs returned. No mirror sync is claimed.
- Latest code commits trigger new workflows; inspect those runs on the latest head before release.

### Next execution priorities
1. Allow one final-head Actions cycle to complete; avoid rapid documentation-only commits that cancel in-progress site checks/deployments.
2. Run the browser suite against CSE name/code/serial/no-match/load-error, all five journeys, mobile widths and keyboard/accessibility paths.
3. Fix any calculator evidence-gate or scanner network/privacy failures before MVP acceptance.
4. Start CSE issuer batch 1 with primary MCA/CSE/BSE/NSE/issuer/court sources; record one evidence dimension per source and leave unresolved fields blank.


### Follow-up validation and data repair — 15 December 2026
- [x] Exposed the CSE 217 search in Company History Tracker and corrected the coverage statement to distinguish SEBI 70, CSE 217, linked historical evidence and optional OGD snapshot.
- [x] CSV structural validation (quote-aware parser) on seven key registers: CSE 217 (217 × 12), IEPF workqueue (140 × 16), public issuer IEPF evidence (12 × 11), history events (31 × 20), security history (78 × 14), issuer verification (121 × 16), issuer-year coverage (350 × 12). All row widths now match their headers.
- [x] Found and repaired two malformed CSV fields in `issuer-iepfevidence-register.csv` where an unquoted comma split the final verification-note column. Added a regression test for consistent row widths and unique record IDs.
- [x] The IEPF filing index repeats each VARTA ID for IEPF-2 and IEPF-4 by design; VARTA ID is not a unique row key in that register. Annual-report issuer IDs repeat by financial year by design.
- [ ] Full Python unit suite and real-browser site suite must pass on the same final commit before release acceptance.
- **Additional commits:** `1ecd86ca431de5fa1824bff1ca391a9212e76c42` (IEPF CSV repair), `1c3ec73b352ad216451e93743ee64adc97241517` (CSV regression test), `018122329b2643fceec691694dadf8cd1dc9e99a` (coverage clarification).


### CSE 217 issuer-level research queue added — 15 December 2026
- [x] Generated `cse-217-issuer-research-queue.csv` with 217 unique internal research IDs, preserving each CSE notice serial, scrip code, exact published company name, notice reference/date, source URL and source page.
- [x] Added separate blank fields for candidate legal entity/CIN, historical listing date, class, successor, BSE/NSE code, ISIN, RTA, legal status, conflict and next research step.
- [x] All 217 rows remain explicitly `Pending — no issuer-lineage review yet`; no CIN, ISIN, successor or RTA values were invented.
- [x] Linked the queue for download from Company History Tracker.
- [x] Re-fetched queue, tracker, search module and tests. Queue validation: 217 rows × 27 columns; zero row-width errors; 217 unique research IDs.
- [ ] Start batch research using primary sources only; do not promote rows until each dimension has evidence.
- Commits: queue `d320ce10767d21f79fe6e9866de787c26f36b524`; tracker link `2c5383fa0ac3f7511253dec471eb8e7206a4f992`; regression tests `c221ded656cb470dc7f104290ceb73f87625f614`.


### Responsive browser acceptance extended for CSE search — 15 December 2026
- [x] Added Playwright smoke steps for CSE name search (XEDD TELECOM), scrip-code search (34001), no-match and clear/reset.
- [x] The CSE browser journey runs as part of the functional suite after the responsive page sweep; it is not yet a pass until the workflow executes.
- [x] Added a unit assertion that the mobile suite contains these CSE test cases.
- Commits: browser suite `34d8efe0e9d0fda6e7b3e249923019b99ac76ce8`; unit assertion `063cbcee271bd0a68fa7f548cccbcc4dd0d2886c`.
- [ ] CI/browser suite still pending for final head.


## 15 December 2026 — Automation run 4: current-head CI and release-gate audit

### Repository inspection
- Re-fetched the root README, Forgotten Shareholders data README, progress log, Company History Tracker, Forgotten Shareholders platform, corporate-action calculator, Old Shares Problem Solver, CSE research queue and this acceptance matrix from the live `main` branch.
- Current `main` head at this audit: `da8f71918f933f892e4463a54de2cf96c4adb9f5`.
- The README describes VARTA as under active development and correctly warns that frontend publishable keys do not replace Supabase RLS. No claim of a completed production release is made.

### Current-head workflow evidence
- Site checks run [49486371090](https://github.com/ashubagri/Varta/actions/runs/49486371090) completed successfully on the exact head above. Job 152341967083 passed Python maintenance-tool compilation, HTML/local-link validation, installation of browser-test dependencies and real-browser mobile/tablet tests.
- GitHub Pages deployment run [49486368513](https://github.com/ashubagri/Varta/actions/runs/49486368513) completed successfully; build, artifact upload and deploy jobs passed.
- GitLab mirror run [49486371056](https://github.com/ashubagri/Varta/actions/runs/49486371056) completed successfully on the same head.
- These are CI/deployment/mirror confirmations. They do not substitute for manual acceptance of all business branches, independent accessibility review, or a separate live-browser/network inspection.

### Product acceptance decision
- The five journeys remain implemented in their existing feature pages; no duplicate feature implementation was created in this audit.
- The Company History Tracker includes the separate 217-row CSE notice index and 217-row lineage workqueue. Notice inclusion is not a verified issuer/security lineage.
- The corporate-action calculator's result is an indicative scheme-term arithmetic worksheet; it does not establish current holdings, personal entitlement, dividend payment or legal claim.
- The certificate scanner's previously recorded synthetic OCR sentinel/network test is scoped to the tested path. Manual supply-chain/network review and active-worker reset/pagehide testing remain release gates.
- IEPF and company-history full filter/export/error-state matrix, complete claim-roadmap branch acceptance, keyboard/accessibility review and independent deployed-site inspection remain open.
- **Decision: deployed MVP preview, not an accepted MVP release.** Coverage must continue to be labelled limited and expanding; the 70-company SEBI starter cohort is not national coverage.

### Research boundary carried forward
- CSE notice cohort: 217 entries; CSE217-001 has partial official CSE database evidence, while CSE217-002 through CSE217-217 remain pending in the lineage queue. Complete verified CSE issuer lineages added in this audit: 0.
- SEBI starter cohort: 70 notice names; not a complete national issuer population.
- Annual-report workqueue: 350 issuer-period rows, with the last audited baseline 10 reviewed, 5 access-restricted and 335 not yet checked. This audit did not inspect new annual reports.
- IEPF workqueue: 140 issuer/form rows. This audit did not obtain new issuer-specific original filing evidence. Restricted investor-wise MCA/IEPFA datasets were not accessed.
- These research counts are carried forward from the latest documented ledger snapshot, not re-certified as new research completions in this workflow-only run.

### Next acceptance actions
1. Execute the manual five-journey browser matrix against the deployed head, including mobile interaction and empty/error/loading branches.
2. Perform independent network/privacy review of the scanner, including reset and pagehide while OCR is active; document the CDN code dependency.
3. Finish keyboard, labels, focus, table semantics and visible error-message review.
4. Re-count the live issuer-year and IEPF CSV statuses before publishing updated research totals.
5. Continue CSE issuer work in exact-name primary-source batches; do not merge candidate identities by name similarity.


## 15 December 2026 — CI evidence refresh

- Successful browser/site-check run: `49547457080`, commit `972f04b134559cb41510808a82ab8eee302bb1d9`.
- Browser job: `Validate HTML, links and mobile rendering` — success.
- Exact log result: 87 responsive page/viewport checks passed across 29 pages and 3 widths; nine functional smoke journeys completed.
- HTML/local-link step: 169 HTML files parsed; all local href/src targets and sitemap URLs existed.
- OCR reset: actual worker terminated, session fields stayed cleared, and no stale OCR result was written.
- The successful test revision includes the 360px tracker header wrapping correction. The later latest-head change `01e20196` records only the OGD sync outcome manifest; it did not have a site-check run in the fetched Actions list at the time of audit.
- Latest-head Pages deployment `49547670158` on `01e20196` succeeded. GitLab mirror `49547457045` succeeded for parent `972f04b`; latest-head mirror was not yet confirmed at the time of the audit.
- The full release rule remains unmet: manual end-to-end acceptance of all five journeys, full mobile workflows, manual accessibility review, exhaustive source-backed identity reconciliation and complete Stage 1 issuer-period/IEPF evidence work remain open. Do not promote this matrix to “MVP accepted” based on smoke tests alone.
