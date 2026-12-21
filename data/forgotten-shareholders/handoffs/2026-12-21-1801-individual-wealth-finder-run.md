# VARTA Individual Wealth Finder — 18:01 exact-main automation handoff

**Evidence date:** 21 December 2026, 18:01 IST  
**Repository:** https://github.com/ashubagri/Varta  
**Branch:** main  
**Main SHA fetched immediately before this write:** `e424d7820194d071ad94c8b51a1f6cb053632052`  
**Scope:** Individual Wealth Finder only.

## Start-of-run repository audit

- Confirmed public repository, default branch `main`, and connected GitHub write permission.
- Re-fetched main before the handoff write; latest commit remained `e424d7820194d071ad94c8b51a1f6cb053632052`.
- Inspected recent commits, the latest master-progress update, and open PRs.
- PR #120 (corporate-action entitlement engine) and PR #118 (case-record validation) remain open and were not modified or merged. Other unrelated research/dependency PRs were also left untouched.
- No Finder code or source dataset was changed in this run; this commit records verified state and the next bounded Finder-only action.

## Exact-SHA workflow results — e424d7820194d071ad94c8b51a1f6cb053632052

All three push-triggered runs returned completed/success:

- Individual Wealth Finder live acceptance, run 50669997145: **SUCCESS**.
  https://github.com/ashubagri/Varta/actions/runs/50669997145
- VARTA site checks, run 50669997169: **SUCCESS**.
  https://github.com/ashubagri/Varta/actions/runs/50669997169
- GitLab mirror, run 50669997176: **SUCCESS**.
  https://github.com/ashubagri/Varta/actions/runs/50669997176

These results are for the exact main SHA above. They establish the configured automated live-acceptance/site-check paths, but do not close the full product acceptance matrix.

## Current implementation and blockers

The detailed acceptance handoff in `data/forgotten-shareholders/handoffs/2026-12-21-individual-wealth-finder-acceptance.md` remains the controlling product-state record.

- Finder entry point and browser-only local clue notes are implemented.
- Public issuer/source discovery is limited to 39 fixed registers. The reported 2,821 mixed rows are not verified issuers or investors and do not provide a nationwide denominator.
- Personal name/family/address clues are not matched against private investor-wise records. Official IEPFA/MCA, issuer/RTA and depository verification remains necessary.
- The full required synthetic scenario matrix has not yet been demonstrated fixture-by-fixture, particularly joint holders, common-name collisions, merger history, physical folio, IEPF transfer, issuer-held dividend, restricted/no-result cases, false-positive handling and deceased-holder/legal-heir routing.
- Historical issuer/successor/security relationships still need primary-evidence validation and visible conflict treatment.
- No user final acceptance is recorded. Do not declare the Finder complete.

## Fresh official-source checks — 21 December 2026

- MCA IEPF services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html — lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5 and the investor-facing search service.
- MCA IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html — IEPF-2 and IEPF-4 include mandatory investor-wise spreadsheet attachments in company filing workflows; these restricted attachments must not be scraped or republished.
- MCA nodal-officer search: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html — based on latest IEPF-2 filings and expressly says details should be verified with the company; not for legal use.
- MCA's 17-Jul-2024 General Circular 07/2024 merged IEPF-3 into IEPF-4 and IEPF-7 into IEPF-1 in MCA V3: https://www.mca.gov.in/bin/dms/getdocument?mds=HUMO%252BJ649ilkfBF%252Bb%252FTxoQ%253D%253D&type=open
- Legacy MCA investor search help describes name plus father/husband and folio combinations, but is not proof of the current UI: https://www.mca.gov.in/MCA21/dca/WebHelp/Help_MCA21_English.pdf#page=45
- Official IEPFA personal search entry: https://iepfa.gov.in/login

## Files changed in this run

- Added only this handoff: `data/forgotten-shareholders/handoffs/2026-12-21-1801-individual-wealth-finder-run.md`.
- No unrelated VARTA feature, case study, research batch, automation, PR, or cosmetic work was advanced.
- No emails sent, registrars contacted, forms submitted or representations made.
- No personal identifiers or real investor records were added.

## Next action

Inventory the Finder's existing synthetic fixtures and test assertions against every scenario in the product brief. Implement or complete only Finder-owned fixtures/tests and coverage accounting. Re-fetch main before every edit, reconcile concurrent changes, preserve unrelated PRs, then run full unit/site/privacy/accessibility tests and exact-SHA Pages/live mobile/desktop acceptance. Keep the release gate open until all ten criteria have evidence.
