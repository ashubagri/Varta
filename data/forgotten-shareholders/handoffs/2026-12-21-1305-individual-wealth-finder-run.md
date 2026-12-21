# Individual Wealth Finder — 13:05 IST run handoff

**Run date:** 2026-12-21 (Asia/Kolkata)  
**Parent main SHA fetched immediately before this edit:** `5583f0920ccb3a1c22a1d82c1ecf477d4427de18`  
**Priority:** Individual Wealth Finder only  
**Acceptance:** NOT ACCEPTED — release gate remains open.

## Repository audit

- Repository: https://github.com/ashubagri/Varta
- `main` was fetched at the start and again immediately before this additive handoff. No newer main commit appeared.
- Latest main commit before this handoff: `5583f0920ccb3a1c22a1d82c1ecf477d4427de18`.
- Branch protection is disabled (`protected=false`; required status checks are not enforced). This is a governance blocker, not evidence of test failure.
- 14 open PRs were inspected. They remain untouched and unmerged: #120, #118, #98, #90, #89, #83, #81, #80, #79, #78, #77, #76, #41 and #40.
- The open PRs are unrelated research, corporate-action, case-validation and dependency work. Do not merge or advance them before Finder acceptance.

## Exact-main workflow results

GitHub Actions currently reports three push-triggered workflows completed successfully against exact main SHA `5583f0920ccb3a1c22a1d82c1ecf477d4427de18`:

| Workflow | Run | Result |
|---|---:|---|
| VARTA site checks | [50744207546](https://github.com/ashubagri/Varta/actions/runs/50744207546) | success |
| Individual Wealth Finder live acceptance | [50744207521](https://github.com/ashubagri/Varta/actions/runs/50744207521) | success |
| Mirror GitHub repository to GitLab | [50744207509](https://github.com/ashubagri/Varta/actions/runs/50744207509) | success |

Pages build and deployment also completed successfully for the same SHA: [50744204736](https://github.com/ashubagri/Varta/actions/runs/50744204736). Dynamic push-record workflows completed successfully as well.

These are current-main results, not results for this new handoff commit. Recheck Actions after the handoff commit; do not attribute parent results to a later SHA without matching run records.

## Workflow isolation audit

The current workflow directory contains eight files. The unrelated issuer-research workflows inspected (`mca-cse-ogd-issuer-research.yml`, `mca-ogd-issuer-research.yml`, `ogd-company-master-sync.yml`, `ogd-national-company-master-import.yml`) have manual `workflow_dispatch` triggers in their current contents; no automatic schedule trigger was present in the inspected files. The Grok research workflow is also manual-dispatch only. The national import file retains an old conditional code path for scheduled-run resume, but its current trigger block does not schedule it. Do not dispatch any unrelated workflow. Finder live acceptance and site checks remain enabled.

## Fresh official-source research — 21 December 2026

1. MCA IEPF-related services currently lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5, the investor search for unclaimed/unpaid amounts and shares, and the nodal-officer directory:  
   https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
2. MCA IEPF FAQ defines IEPF-2 as the statement of unclaimed/unpaid amounts; IEPF-4 as the statement of shares transferred and information about shares and unclaimed/unpaid dividends not transferred to IEPF; IEPF-5 as the investor claim form:  
   https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
3. MCA online help describes investor-wise search fields including investor name, a distinct father/husband-name field, folio number and DP ID/client ID/account number. This is an older help document; use it as field/context guidance and verify the current portal interface before publishing step-by-step screenshots:  
   https://www.mca.gov.in/MCA21/dca/WebHelp/Help_MCA21_English.pdf
4. MCA's 20-Nov-2026 dataset framework identifies investor-wise IEPF data as restricted. Do not ingest restricted investor-wise data into VARTA:  
   https://www.mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf
5. PIB's 29-May-2026 release says the Common Landing Portal for Unclaimed Financial Assets provides a common landing page with access to search facilities across banks, insurance, shares, dividends and mutual funds. Treat it as a directory/entry point to sectoral facilities, not proof of one unified personal-investor database:  
   https://www.pib.gov.in/PressReleasePage.aspx?PRID=2266714&lang=1&reg=3
6. PIB's investor guidance describes IEPFA's search facility and the seven-year transfer context; it states IEPFA claims have no filing charge and no specific time limit, but fees and procedures must be checked against current official instructions before any user-facing claim:  
   https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=156739&lang=2&reg=3
7. PIB's May 2025 release describes the IEPFA search facility and Form IEPF-5 route for shares already transferred to IEPF:  
   https://www.pib.gov.in/PressReleasePage.aspx?PRID=2128092&lang=2&reg=48

**Product implications:**
- Keep public issuer-level disclosure research separate from personal investor-level search.
- Keep father and husband relationship fields distinct; never infer one from the other.
- The Common Landing Portal is a useful additional official directory link, but VARTA must not claim it itself performs a single comprehensive search.
- Never request PAN, Aadhaar, OTP, bank details, signatures, full folio/DP identifiers or certificate images in the public Finder.
- Do not treat absence from an accessible dataset as evidence that no holding exists.

## Current acceptance position

- Forgotten Shareholders → Individual Wealth Finder navigation and responsive browser acceptance exist; latest-main live acceptance passed.
- Browser-local clue handling and restricted-record hand-offs exist; no private investor-wise MCA/IEPFA index is used.
- 14 synthetic scenarios exist as a catalogue, but each still needs complete browser-driven assertions for its expected result class, evidence/provenance, false-positive limitation and next action.
- Exact row counts, source vintage, retrieval timestamp and denominator availability still need a per-register ledger for the 39 configured public registers. The count 39 is not a nationwide denominator.
- Historical company-name, CIN, merger/demerger, ISIN and successor-security links still need primary-evidence reconciliation and conflict display.
- Independent privacy/false-positive review and full accessibility/error-state acceptance remain outstanding.
- No nationwide exhaustive discovery claim is permitted.

## Next action

Continue Finder-only work:
1. Convert all 14 synthetic scenarios into browser-driven tests covering classification, evidence state, confidence/limitations and official next step.
2. Build the public-register coverage/freshness ledger. Record title, publisher, URL, retrieval date, publication vintage, status, row count and whether a defensible denominator exists; use “denominator unavailable” where appropriate.
3. Reconcile historical issuer and successor/security links only against primary documents; preserve unresolved conflicts.
4. Re-fetch latest main immediately before every subsequent edit, then run tests, CI, Pages deployment and live browser checks against the resulting exact SHA.
5. Publish a final completion report only after all ten acceptance criteria pass.

No unrelated PR was merged, no unrelated workflow was dispatched, no registrar was contacted, no claim was submitted, and no new automation was created.
