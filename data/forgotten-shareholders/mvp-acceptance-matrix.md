# VARTA Forgotten Shareholders — MVP acceptance matrix

**Checkpoint:** 15 December 2026, after synthetic OCR/browser run 49453872766; later issuer-data commits are queued for fresh validation  
**Scope:** five priority investor journeys. This is a test plan and evidence ledger; passing smoke tests do not by themselves establish full production acceptance.

## Release rule

Do not call the product a completed MVP until every journey below has passed full end-to-end functional testing, the certificate scanner's privacy boundary has been verified with browser network inspection, manual accessibility/workflow checks are complete, and the deployed site has been rechecked after the latest commit.

## Five priority journeys

| Journey | Current repository component | Minimum acceptance test | Current status |
|---|---|---|---|
| Search public IEPF issuer evidence | `iepf-filing-index.html` | Load both public CSV sources; search by issuer and VARTA ID; filter form/status; open source links; show empty/error states; clearly distinguish unverified, restricted and confirmed evidence | Built; automated smoke test passed for 140-row count, 3 disclosures, VFS-0032 search (2 rows) and source links; full filter/error-state acceptance not yet evidenced |
| Reconstruct company history | `company-history-tracker.html` | Load issuer, listing, security and event registers; search exact issuer/VARTA ID; display source and evidence status; keep conflicting CIN/name/security links separate; export results | Built; automated smoke test passed for 70-company cohort, event rendering and verified-status filter; search/export/conflict cases still need full acceptance |
| Calculate corporate actions | `corporate-action-calculator.html` | Reject missing source/reviewer evidence; enforce chronology and supported event types; calculate only accepted events; export event ledger; label result as indicative quantity, not proof of ownership/current balance | Built; automated smoke test passed for chronology rejection, missing page/clause evidence and a 100 × 2:1 = 200 calculation; export and broader event-type cases still need acceptance |
| Scan a share certificate | `certificate-decoder.html` | Process a synthetic image locally; verify no upload/network transfer of image or OCR text; show redaction warning; treat OCR and issuer matches as suggestions; clear temporary data on reset/close | Synthetic-image OCR passed in Chromium; OCR recovered the unique `928314` sentinel. Request monitor observed only GET/HEAD requests, no request bodies and no sentinel in URLs. Manual network review and reset/close cleanup still open |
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
- [ ] Independent manual network review and reset/close cleanup verification remain open.
- [ ] Keyboard focus, labels, button names, table headings and visible error messages are usable.
- [ ] Every material claim or corporate-action event links to source evidence and carries a verification state.
- [ ] Coverage limits and restricted-data boundaries are visible to users.
- [x] GitHub Actions site-check workflow 49453872766 completed successfully for commit `90bb5a99a190e5ecf2a110d97e9a85453c07f026`; 16 Python unit tests passed, 169 HTML files and local links validated, SEO audit reported zero warnings, 87 responsive checks and nine functional recovery journeys passed, including synthetic-image OCR privacy assertions.
- [ ] GitHub Pages deployment for the latest issuer-data and public-page commits is pending; the earlier preview remains live until the newest deployment succeeds.
- [x] GitLab mirror workflow 49453872668 completed successfully for commit `90bb5a99a190e5ecf2a110d97e9a85453c07f026`; the later Epic Enzymes / G P Industries mirror is pending.
- [ ] Re-run these release checks after any subsequent code change. The current site-check run for `ad6afb11e0ca8e6e61765805e313f46ebaa9ca7d` is in progress; Pages deployment is queued.

## Remaining release blockers

1. Test actual synthetic-image OCR and inspect browser network traffic to verify no certificate image or OCR text is transmitted; confirm reset/close cleanup.
2. Complete the full manual branch matrix for claim roadmap and claim correspondence builder.
3. Complete search/filter/export/error-state checks for the IEPF and company-history tools, plus broader corporate-action event/export cases.
4. Complete keyboard, accessibility and visible error-state review.

## Current evidence snapshot

The latest research checkpoint records 119 issuer-verification rows, 57 historical-listing evidence rows, 74 security-history rows, 89 identity observations, 29 company-history events and a 217-name CSE notice cohort. These are row counts, not counts of fully verified companies. The 70-company starter cohort and the CSE 217-name cohort are separate research populations.

The public IEPF workqueue contains 140 issuer/form rows (70 issuers × IEPF-2 and IEPF-4). The annual-report workqueue contains 350 issuer-period rows; the latest recorded audit counted 10 reviewed and 340 not reviewed. Restricted investor-wise IEPF records are not accessed or copied.

## Next execution order

1. Verify the latest queued GitHub Pages deployment and re-fetch the live platform page.
2. Complete independent manual network/privacy and reset/close cleanup review for the certificate scanner.
3. Complete keyboard, accessibility and manual mobile workflow acceptance.
4. Finish IEPF/company-history search, export and error-state checks plus broader corporate-action event cases.
5. Continue the CSE serial 49 cohort research while maintaining the issuer/security identity boundary.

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