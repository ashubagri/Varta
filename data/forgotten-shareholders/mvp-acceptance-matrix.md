# VARTA Forgotten Shareholders — MVP acceptance matrix

**Checkpoint:** 15 December 2026  
**Scope:** repository review of the five priority investor journeys. This is a test plan and status ledger, not a claim that browser acceptance tests have passed.

## Release rule

Do not call the product a completed MVP until every journey below has passed end-to-end functional testing, the certificate scanner's privacy boundary has been verified in a real browser, mobile layouts have been checked, and the deployed GitHub Pages site has been verified.

## Five priority journeys

| Journey | Current repository component | Minimum acceptance test | Current status |
|---|---|---|---|
| Search public IEPF issuer evidence | `iepf-filing-index.html` | Load both public CSV sources; search by issuer and VARTA ID; filter form/status; open source links; show empty/error states; clearly distinguish unverified, restricted and confirmed evidence | Built; browser acceptance not yet evidenced |
| Reconstruct company history | `company-history-tracker.html` | Load issuer, listing, security and event registers; search exact issuer/VARTA ID; display source and evidence status; keep conflicting CIN/name/security links separate; export results | Built; browser acceptance not yet evidenced |
| Calculate corporate actions | `corporate-action-calculator.html` | Reject missing source/reviewer evidence; enforce chronology and supported event types; calculate only accepted events; export event ledger; label result as indicative quantity, not proof of ownership/current balance | Built; browser acceptance not yet evidenced |
| Scan a share certificate | `certificate-decoder.html` | Process a synthetic image locally; verify no upload/network transfer of image or OCR text; show redaction warning; treat OCR and issuer matches as suggestions; clear temporary data on reset/close | OCR interface present; local-only privacy test not yet evidenced |
| Create a claim roadmap | `recovery-pathway.html` and `claim-assistance.html` | Test physical/demat, alive/deceased holder, IEPF, suspense, duplicate-certificate and transmission branches; show official-source checks; never promise recovery or ask for unnecessary identifiers | Built; browser acceptance not yet evidenced |

## Cross-cutting release gates

- [ ] All five journeys tested in a current desktop browser.
- [ ] All five journeys tested at a narrow mobile viewport.
- [ ] Search datasets load successfully and provide a clear failure message if a CSV cannot be fetched.
- [ ] CSV registers have consistent field counts, unique IDs where required, and no broken exact-key joins.
- [ ] No private shareholder identity, folio, certificate number, PAN/Aadhaar, bank details, address or unredacted certificate is committed to public research data.
- [ ] Certificate image/OCR data stays in the browser; network inspection confirms no upload.
- [ ] Keyboard focus, labels, button names, table headings and visible error messages are usable.
- [ ] Every material claim or corporate-action event links to source evidence and carries a verification state.
- [ ] Coverage limits and restricted-data boundaries are visible to users.
- [ ] GitHub Actions status is checked and any failure is resolved or disclosed.
- [ ] GitHub Pages deployment is opened and verified after the latest commit.
- [ ] GitLab mirror status is checked only if the connected integration provides confirmation.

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
