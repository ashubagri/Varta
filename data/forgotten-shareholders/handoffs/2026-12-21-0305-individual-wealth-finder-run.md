# Individual Wealth Finder — run handoff (21 December 2026, 03:05 IST)

**Canonical repository:** https://github.com/ashubagri/Varta  
**Branch:** `main`  
**Parent main SHA inspected immediately before this write:** `e424d7820194d071ad94c8b51a1f6cb053632052`  
**Priority:** Individual Wealth Finder only. No unrelated VARTA feature, case dossier, research batch, SEO/analytics or cosmetic work was intentionally advanced.

## 1. Repository and workflow inspection

- Repository is public; default branch is `main`; connected GitHub permission reports push/admin access.
- Latest main commit at run start: `e424d7820194d071ad94c8b51a1f6cb053632052` — “Set Individual Wealth Finder as sole VARTA priority and refresh handoff”.
- Open PRs inspected: #120, #118, #98, #90, #89, #83, #81, #80, #79, #78, #77, #76, #40 and #41. None was modified or merged.
- No source code or dataset was changed in this run. This handoff records verification and official-source findings only.

## 2. Current-main test and deployment evidence

All listed successful workflows below are attached to exact main SHA `e424d7820194d071ad94c8b51a1f6cb053632052`:

| Workflow | Result | Evidence |
|---|---|---|
| Individual Wealth Finder live acceptance | PASS | https://github.com/ashubagri/Varta/actions/runs/50669997145 |
| VARTA site checks | PASS | https://github.com/ashubagri/Varta/actions/runs/50669997169 |
| GitHub Pages build/deployment | PASS | https://github.com/ashubagri/Varta/actions/runs/50669995264 |
| Push on main | PASS | https://github.com/ashubagri/Varta/actions/runs/50669996103 |
| GitLab mirror | PASS | https://github.com/ashubagri/Varta/actions/runs/50669997176 |

The live acceptance job checked out the exact pushed commit, waited for that commit's Pages deployment, then completed the published Finder journey test. The site-check job completed HTML/local-link, sitemap, responsive and Finder privacy/failure-state checks. Pages build, deploy and report-build-status jobs passed.

A separate scheduled workflow, **VARTA National MCA Company Master Import**, failed on the same SHA: run https://github.com/ashubagri/Varta/actions/runs/50680952978. Its failing job is `import-national-company-master`, step `Run national import`. This is an unrelated national-import workflow, not a Finder test. It was not rerun, edited or advanced under the user's priority restriction. Its scheduled workflow remains a repository-level operational concern and is not evidence of Finder failure.

## 3. Current implementation and tested scope

- Entry: `forgotten-shareholders.html` links to `individual-wealth-finder.html`; the Finder also has primary navigation.
- The page accepts optional local notes for holder-name variants, father/husband relationship, former address, company clue, non-identifying certificate clue, holding type and holder status.
- Personal clues remain in the browser tab and are not sent to VARTA. The company clue is used to search the fixed public issuer CSV register list.
- The Finder page declares 39 fixed public issuer/source CSV registers. Its UI states that this is not a complete nationwide investor register and that the all-India coverage denominator is unavailable.
- The latest test code checks the 39 configured files, optional/local clue handling, forbidden sensitive fields, no local/session storage, no personal clue URL/network leakage, official route links, HTTPS source-link safety, evidence-status vocabulary and issuer-name-only matching.
- Browser tests exercise widths 360, 390, 768, 1280 and 1366px; Hindi/Marwari guidance; keyboard skip link; labels; live regions; selected contrast checks; distinct recovery categories; synthetic clue entry; and privacy checks.
- These are meaningful automated tests, but they do not by themselves prove every individual scenario in the product brief. In particular, the current tests inspected here do not provide a complete explicit fixture-and-assertion matrix for every requested combination of exact/variant names, father-versus-husband distinction, old address, joint holders, common-name collisions, historic merger, physical folio, IEPF transfer, issuer-held dividend, demat hand-off, missing/restricted evidence, false-positive candidate and deceased/legal-heir route. The browser suite tests guidance labels and local privacy, not actual personal investor matching. Do not claim that VARTA searched those personal clues.

## 4. Official-source research refresh — 21 December 2026

### MCA/IEPFA services and form boundary

- MCA IEPF-related services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html — lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5 and “Search Unclaimed/Unpaid Amount and Shares” as distinct services.
- MCA IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html — distinguishes the forms; IEPF-2 is the statement of unclaimed/unpaid amounts and IEPF-4 is the statement of shares transferred plus information about amounts/shares not transferred.
- MCA IEPF instruction-kit directory: https://www.mca.gov.in/content/mca/global/en/help-faq/e-filing-help-kits/company-efilings/iepf-services.html — the listed IEPF instruction kits showed upload date 07-Oct-2025 at retrieval.
- MCA IEPF-5 instruction kit: https://www.mca.gov.in/content/dam/mca-aem-forms/instructionkits/Instruction_Kit_Form_No_IEPF_5.pdf — describes IEPF-5 as the claim webform, requires MCA portal login, and recognises applications by legal representatives of deceased persons. Do not put PAN, Aadhaar, OTP, bank, demat or claimant documents into VARTA.
- Official IEPFA search/login: https://iepfa.gov.in/login. Personal investor-level lookup and claims must remain on official services and any required authentication; VARTA must not emulate or scrape the portal.
- PIB government guidance (published 26-Dec-2025): https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=156739&id=156739&lang=1&reg=6 — explains IEPFA search and transfer context. Recheck fees, deadlines and current UI before publishing any live claim about them.
- Legacy MCA help PDF: https://www.mca.gov.in/MCA21/dca/WebHelp/Help_MCA21_English.pdf#page=45 — describes older name/father-husband and folio search combinations. Treat as legacy guidance, not proof of the current portal's exact fields.

### Newly verified MCA data-access classification

The MCA Corporate Data Management portal's dataset framework PDF, retrieved 21-Dec-2026, explicitly classifies the IEPF-4 Share Transaction Details dataset as **Restricted Access (CAT-3)** and describes it as investor-wise records containing names, addresses, PAN/Aadhaar/passport details, folio/DP identifiers and accrued benefits. It also classifies IEPF-5 claims/e-verification data as CAT-3. Source: https://www.mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf (table lines 1–6 in the web extraction).

This is direct official support for excluding investor-wise IEPF-4/IEPF-5 data from public VARTA indexes and not treating those underlying datasets as open-access company disclosures. Public issuer statements and official personal investor search remain separate channels.

## 5. Acceptance status

**Technical deployment and current-main automated checks: PASS.**  
**Full product acceptance: NOT YET ACCEPTED.**

Reasons:
1. 39/39 means all 39 configured public registers are expected/checked by the healthy-source test; it is not an all-India issuer or investor denominator.
2. Personal name/family/address clues are organised locally but are not matched against private investor records.
3. The exact full synthetic fixture matrix requested in the product brief has not been demonstrated by the test files inspected in this run.
4. Historical issuer/successor/security links still require primary evidence and conflict handling case by case.
5. No user acceptance has been recorded.

The release report at `data/forgotten-shareholders/INDIVIDUAL-WEALTH-FINDER-ACCEPTANCE-2026-12-20.md` is based on older source SHA `e8af20fa5268e6554bda3fb9863cbf1c45a76077`; its successful gates must not be silently relabelled as the current-main final acceptance report. The current-main workflows above provide newer deployment/test evidence, but the full product acceptance remains open.

## 6. Next action

Continue only on Finder-owned work:
1. Build and run explicit synthetic fixtures/assertions for every required scenario, without real investor identifiers.
2. Verify per-register row counts, freshness and evidence provenance as displayed in the Finder; preserve the no-nationwide-denominator disclosure.
3. Confirm historical issuer/successor links only from primary evidence and expose conflicts.
4. Run the full test suite, CI, Pages deployment and live mobile/desktop checks against the resulting exact main SHA.
5. Publish a current-SHA completion report only when all acceptance criteria are evidenced. Until then, keep unrelated VARTA work paused.

No email, registrar contact, form submission or representation was made.
