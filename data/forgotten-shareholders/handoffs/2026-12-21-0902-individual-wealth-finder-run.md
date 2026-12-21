# Individual Wealth Finder — 21 December 2026, 09:02 IST run handoff

## Priority and repository state
- Individual Wealth Finder remains the only VARTA development priority until all ten user acceptance criteria are evidenced and accepted.
- Latest main SHA at handoff creation: `9e4df22a2cc544ea2a00537f6d5c0948616ccb62`.
- Repository: https://github.com/ashubagri/Varta
- Default branch: `main`.
- No force-push was used.

## Latest main inspection
- Inspected recent commits, open PRs and workflow runs.
- The three unrelated scheduled workflows had already been changed to manual-only in commit `5c06c121537b61f6744e4c4607e2e3331aafe0b2`:
  - `.github/workflows/mca-cse-ogd-issuer-research.yml`
  - `.github/workflows/ogd-company-master-sync.yml`
  - `.github/workflows/ogd-national-company-master-import.yml`
- The previous pause commit's site-check workflow failed because `tools/test_research_cse_ogd_candidates.py` still asserted that the CSE OGD workflow must have an hourly cron schedule.
- The Finder live-acceptance workflow on that same SHA passed; GitLab mirror passed.
- The failed site-check job ran 167 tests and reported exactly one failure: `test_hourly_workflow_is_scheduled_and_manual`. HTML, sitemap and browser steps were skipped after the unit-test failure.

## Changes made in this run
1. Updated `tools/test_research_cse_ogd_candidates.py` so the test now asserts that the unrelated CSE OGD workflow is manual-dispatch only, with no schedule or push trigger, while retaining checks for secret handling and checkpoint behavior.
2. Corrected the module docstring after the first replacement produced an extra quote.
3. Re-fetched the file from main and confirmed the corrected first line and new blob SHA `c36a996143ae8fe9eaf907a92d783315d71bcf18`.

Latest commits from this run:
- `55c51bf1a8a41c59cdb5d8f022c1778fcb860c32` — align paused workflow test with Finder priority.
- `4876e519060183e23cd1be2cc65009bbd8880db1` — attempted docstring correction; superseded by the next correction.
- `9e4df22a2cc544ea2a00537f6d5c0948616ccb62` — correct test module docstring.

## Workflow verification
For SHA `5c06c121537b61f6744e4c4607e2e3331aafe0b2`:
- Finder live acceptance run 50715418743: success.
- GitLab mirror run 50715418723: success.
- Site checks run 50715418776: failure, due solely to the stale test expecting the removed hourly schedule. The 167-test suite had 1 failure.
- The test was updated on main in this run. No new push workflow runs were returned for the subsequent test-only commits `55c51bf`, `4876e519`, or `9e4df22`. Therefore the corrected test and full site suite are not yet claimed as passing on the latest SHA.

## Official source refresh (21 December 2026)
- MCA IEPF services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html — lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5, investor search, and nodal-officer lookup.
- MCA IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html — identifies IEPF-2 as unclaimed/unpaid amount statement, IEPF-4 as shares transferred and related dividend information, IEPF-5 as investor claim form; explains investor-wise Excel attachments submitted by companies.
- IEPF-4 instruction kit: https://www.iepf.gov.in/content/dam/iepf/pdf/iepf-forms/Instruction-Kit-Form-No-IEPF-4-20240718.pdf — company login, DSC and investor-detail spreadsheet submission steps; not a public VARTA ingestion route.
- MCA nodal-officer directory: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html — explicitly says results are based on latest IEPF-2 and should be verified with the company; not for legal purposes.
- PIB IEPFA investor guidance: https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=156739&id=156739&lang=1&reg=6 — describes investor search and claim access; source states no fee for IEPFA claim filing.
- MCA FAQ and form instructions confirm that investor-wise records are company submissions. VARTA must not scrape restricted investor-wise attachments, mirror private records, or imply that public issuer filings are equivalent to a private investor search.

## Remaining acceptance blockers
1. Re-run the full Python suite and site checks against the latest main SHA after the manual-only test correction; the corrected result is not yet available.
2. Exercise every one of the 14 synthetic scenarios through actual Finder UI behavior, not merely validate the fixture catalogue.
3. Publish exact row counts, retrieval dates, source vintages and denominators for each integrated public issuer register. The current 39-register count is not a nationwide issuer denominator.
4. Verify historical issuer names, successor securities, ISINs and corporate actions only from primary evidence; preserve conflicts.
5. Independently validate privacy leakage, false-positive controls, accessibility, mobile/desktop, broken links, errors and no-result states.
6. Publish the final implemented/partial/restricted/unresolved/not-checked report and obtain user acceptance.

## Open PRs and unrelated work
- Open PRs remain untouched and unmerged, including Finder-unrelated corporate-action, case-validation, dividend and CSE issuer research PRs, plus Dependabot PRs #40 and #41.
- The three unrelated schedules remain paused/manual-only. Do not resume them before Finder acceptance.
- No email, registrar contact, claim submission or representation was made.

## Next action
Verify the current main SHA, obtain a successful full site-check run that includes the corrected manual-only test, then continue Finder-specific UI scenario coverage and source-coverage accounting. Re-fetch main before every further edit and reconcile concurrent changes.