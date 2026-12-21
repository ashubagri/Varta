# Individual Wealth Finder — run handoff (21 December 2026, 08:05 IST)

## Priority
The Individual Wealth Finder is the sole active VARTA development priority until all ten acceptance criteria are evidenced and accepted. No unrelated feature, case study, research stream, or cosmetic work should proceed.

## Main checkpoint before this handoff
- Observed main SHA: `2479b19348c3593057717e966db8657cc37284e6`
- Latest preceding repository activity included an automated MCA OGD candidate/status refresh. That was unrelated to Finder acceptance.

## Actions in this run
Paused three unrelated scheduled GitHub Actions workflows while preserving manual dispatch for an explicitly authorised future run:
- `.github/workflows/mca-cse-ogd-issuer-research.yml`: removed hourly schedule.
- `.github/workflows/ogd-company-master-sync.yml`: removed hourly schedule and automatic push trigger.
- `.github/workflows/ogd-national-company-master-import.yml`: removed six-hour schedule.
No research data, importer code, or candidate datasets were modified. The Finder live-acceptance and site-check workflows remain enabled. The Grok research workflow was already manual-dispatch only and was left unchanged.

## Current product observations
- Forgotten Shareholders links to the Individual Wealth Finder.
- Finder identity clue fields are browser-tab-only; its page copy says clues are not sent to VARTA, placed in URLs, or added to analytics.
- Finder searches issuer-level public registers using company clues; it does not search restricted personal investor-wise records.
- The UI currently displays a coverage table, but explicitly states that a national issuer denominator is unavailable. Exact row-count/freshness validation remains an acceptance item.
- The current page's IEPF guidance and public source links require continued accuracy review. MCA's official services page lists IEPF-2, IEPF-4, IEPF-5, Search Unclaimed/Unpaid Amount and Shares, and Nodal Officer lookup.

## Current official source notes (retrieved 21 December 2026)
- MCA IEPF services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
- MCA IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
- MCA IEPF-4 instruction kit: https://www.iepf.gov.in/content/dam/iepf/pdf/iepf-forms/Instruction-Kit-Form-No-IEPF-4-20240718.pdf
- MCA nodal officer directory: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html
- MCA dataset framework (20 November 2026) classifies investor-wise IEPF-4 data as restricted: https://www.mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf
- PIB investor guidance: https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=156739&id=156739&lang=1&reg=6

The MCA FAQ says IEPF-2 is the statement of unclaimed/unpaid amounts; IEPF-4 is the statement of shares transferred and information about shares and unclaimed/unpaid dividends not transferred; IEPF-5 is the claim application. Restricted investor-level records must not be scraped, mirrored, or placed in public indexes.

## Verification status
- Prior main SHA `2b0a30f572b7ffcf8d81174f96881aa6767cd0c2`: prior handoff reports fixture validation and 14 synthetic scenario checks; that does not prove all 14 scenarios run end-to-end in the actual UI.
- Prior main SHA `82c062541890112d34045f97fcde37a818baf045`: prior handoff reports site checks, Finder live browser acceptance and mirror success.
- Current main before this handoff: workflow runs for the newest bot-updated SHA were not returned by the commit-specific push-run lookup; latest Actions listing showed a successful dynamic CodeQL run for that SHA. Do not infer that Pages or Finder acceptance passed for the newest SHA without exact-SHA workflow evidence.
- No live acceptance result is asserted for the workflow-pause commits in this run; check GitHub Actions after this handoff.

## Remaining acceptance blockers
1. Exercise all 14 synthetic scenarios through real Finder UI behavior, not only fixture-catalogue validation.
2. Report exact rows, source dates, retrieval dates, and coverage denominators for every public issuer register; never imply nationwide completeness without a defensible denominator.
3. Verify historical issuer/successor/security/corporate-action links using primary evidence and preserve conflicts.
4. Independently review false-positive handling, privacy leakage, accessibility, mobile/desktop, broken links, error and no-result states.
5. Obtain successful exact-SHA GitHub Actions and Pages deployment/live browser results for the final main commit.
6. Publish a completion report distinguishing implemented, partial, restricted, unresolved, and not checked.

## Files changed in this run
- `.github/workflows/mca-cse-ogd-issuer-research.yml`
- `.github/workflows/ogd-company-master-sync.yml`
- `.github/workflows/ogd-national-company-master-import.yml`
- This handoff file.

## Next action
Inspect the new commit's Actions runs and deployed site. Then extend the Finder-specific UI tests for scenario-by-scenario assertions and source coverage/freshness reporting. Keep unrelated workflows manual-only until Finder acceptance.
