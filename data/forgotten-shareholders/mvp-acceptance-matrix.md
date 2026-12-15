# VARTA Forgotten Shareholders — MVP acceptance matrix

**Checkpoint:** 15 December 2026, after release run 49452564189  
**Scope:** five priority investor journeys. This is a test plan and evidence ledger; passing smoke tests do not by themselves establish full production acceptance.

## Release rule

Do not call the product a completed MVP until every journey below has passed full end-to-end functional testing, the certificate scanner's privacy boundary has been verified with browser network inspection, manual accessibility/workflow checks are complete, and the deployed site has been rechecked after the latest commit.

## Five priority journeys

| Journey | Current repository component | Minimum acceptance test | Current status |
|---|---|---|---|
| Search public IEPF issuer evidence | `iepf-filing-index.html` | Load both public CSV sources; search by issuer and VARTA ID; filter form/status; open source links; show empty/error states; clearly distinguish unverified, restricted and confirmed evidence | Built; automated smoke test passed for 140-row count, 3 disclosures, VFS-0032 search (2 rows) and source links; full filter/error-state acceptance not yet evidenced |
| Reconstruct company history | `company-history-tracker.html` | Load issuer, listing, security and event registers; search exact issuer/VARTA ID; display source and evidence status; keep conflicting CIN/name/security links separate; export results | Built; automated smoke test passed for 70-company cohort, event rendering and verified-status filter; search/export/conflict cases still need full acceptance |
| Calculate corporate actions | `corporate-action-calculator.html` | Reject missing source/reviewer evidence; enforce chronology and supported event types; calculate only accepted events; export event ledger; label result as indicative quantity, not proof of ownership/current balance | Built; automated smoke test passed for chronology rejection, missing page/clause evidence and a 100 × 2:1 = 200 calculation; export and broader event-type cases still need acceptance |
| Scan a share certificate | `certificate-decoder.html` | Process a synthetic image locally; verify no upload/network transfer of image or OCR text; show redaction warning; treat OCR and issuer matches as suggestions; clear temporary data on reset/close | Automated smoke test passed for heuristic hints using synthetic text; actual synthetic-image OCR and browser network/privacy inspection not yet evidenced |
| Create a claim roadmap | `recovery-pathway.html` and `claim-assistance.html` | Test physical/demat, alive/deceased holder, IEPF, suspense, duplicate-certificate and transmission branches; show official-source checks; never promise recovery or ask for unnecessary identifiers | Automated smoke test passed for IEPF + deceased/no-Will + lost-certificate branch; remaining branches and correspondence builder need full acceptance |

## Cross-cutting release gates

- [x] Automated Chromium smoke tests cover the five journeys at desktop width (IEPF, company tracker, corporate-action calculator, certificate text-hint logic and one claim-roadmap branch).
- [x] Automated responsive checks passed for 25 public pages at 360px, 390px and 768px widths (75 page/viewport checks); this is layout validation, not full mobile workflow acceptance.
- [ ] Full manual end-to-end workflow testing for all five journeys in a current desktop browser.
- [ ] Full interactive workflow testing for all five journeys at a narrow mobile viewport.
- [ ] Search datasets load successfully and provide a clear failure message if a CSV cannot be fetched.
- [ ] CSV registers have consistent field counts, unique IDs where required, and no broken exact-key joins.
- [ ] No private shareholder identity, folio, certificate number, PAN/Aadhaar, bank details, address or unredacted certificate is committed to public research data.
- [ ] Certificate image/OCR data stays in the browser; network inspection confirms no upload.
- [ ] Keyboard focus, labels, button names, table headings and visible error messages are usable.
- [ ] Every material claim or corporate-action event links to source evidence and carries a verification state.
- [ ] Coverage limits and restricted-data boundaries are visible to users.
- [x] GitHub Actions site-check workflow 49452564189 completed successfully; HTML/local-link validation and Chromium smoke/responsive checks passed.
- [x] GitHub Pages deployment workflow 49452562283 completed successfully; the deployed platform page was fetched and the corrected release checkpoint was confirmed live.
- [x] GitLab mirror workflow for commit fe5f03db52b7444c3006e4c4fd8061dd298198bd completed successfully.
- [ ] Re-run these release checks after any subsequent code change.

## Remaining release blockers

1. Test actual synthetic-image OCR and inspect browser network traffic to verify no certificate image or OCR text is transmitted; confirm reset/close cleanup.
2. Complete the full manual branch matrix for claim roadmap and claim correspondence builder.
3. Complete search/filter/export/error-state checks for the IEPF and company-history tools, plus broader corporate-action event/export cases.
4. Complete keyboard, accessibility and visible error-state review.

## Current evidence snapshot

The latest research run recorded these register sizes: 116 issuer-verification rows, 54 historical-listing evidence rows, 70 security-history rows, 86 identity observations, 29 company-history events and a 217-name CSE notice cohort. These are row counts, not counts of fully verified companies. The 70-company starter cohort and the CSE 217-name cohort are separate research populations.

The public IEPF workqueue contains 140 issuer/form rows (70 issuers × IEPF-2 and IEPF-4). The annual-report workqueue contains 350 issuer-period rows; the latest recorded audit counted 10 reviewed and 340 not reviewed. Restricted investor-wise IEPF records are not accessed or copied.

## Next execution order

1. Run browser tests for the five journeys and fix broken links, fetch paths, filters, exports and branch logic.
2. Verify certificate OCR privacy in browser network tools using synthetic data only.
3. Run mobile and accessibility checks; fix blockers.
4. Verify GitHub Actions and the deployed GitHub Pages pages.
5. Only then mark the MVP accepted; continue issuer research as a parallel workstream.

## Status vocabulary

- **Built:** code/page exists in the repository.
- **Tested:** a repeatable test has been run and evidence recorded.
- **Verified:** a claim is supported by an appropriate current primary source.
- **Blocked:** required evidence or capability is unavailable.
- **Not yet evidenced:** no reliable test or source record has been captured; this is not a pass.
