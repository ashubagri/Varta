# Individual Wealth Finder — scheduled verification handoff

**Run checkpoint:** 21 December 2026, 22:01 IST  
**Canonical repository:** https://github.com/ashubagri/Varta  
**Branch:** `main`  
**Main SHA fetched and inspected before this handoff:** `e424d7820194d071ad94c8b51a1f6cb053632052`  
**Priority:** Individual Wealth Finder only. No other VARTA feature, case study, research stream, automation or cosmetic work was advanced.

## Repository inspection

- Repository is public; default branch is `main`.
- Latest commit search returned `e424d7820194d071ad94c8b51a1f6cb053632052`, titled “Set Individual Wealth Finder as sole VARTA priority and refresh handoff”.
- Open pull-request search returned 14 PRs. Relevant unrelated work (including #120, #118, #98, #90 and the CSE notice PR series) was left untouched; none was merged, edited or closed.
- Existing cross-device handoff and acceptance report were fetched from `main` before adding this file.
- No force-push, branch rewrite or replacement of existing files was performed.

## Exact-SHA workflow results

For main SHA `e424d7820194d071ad94c8b51a1f6cb053632052`, the push-triggered workflow query returned:

- [Individual Wealth Finder live acceptance — run 50669997145](https://github.com/ashubagri/Varta/actions/runs/50669997145): completed, success.
- [VARTA site checks — run 50669997169](https://github.com/ashubagri/Varta/actions/runs/50669997169): completed, success.
- [GitLab mirror — run 50669997176](https://github.com/ashubagri/Varta/actions/runs/50669997176): completed, success.

The prior exact-SHA acceptance report describes the deployment-gated live Chromium test, responsive checks and synthetic privacy/failure-state checks. These results establish the tested paths only; they do not establish nationwide personal-investor discovery or independent human review.

## Current product boundary and blockers

The current committed handoff states that the Finder:
- keeps optional personal clues in the browser tab and does not submit them to VARTA;
- searches configured public issuer/source registers using company clues;
- routes personal investor verification to official MCA/IEPFA, issuer/RTA and depository channels;
- does not ingest restricted investor-wise IEPF filing attachments or private demat records.

Coverage remains bounded: 39 configured public registers; 2,821 mixed records in the prior release snapshot; 70-name OGD starter cohort with underlying data cutoff 3-Nov-2023. None is a validated nationwide issuer/investor denominator. Do not claim exhaustive national coverage.

The latest detailed acceptance handoff identifies remaining gates:
1. Demonstrate each required synthetic scenario with its own fixture and assertion, not merely a scenario catalogue or generic smoke test.
2. Validate source-level provenance, freshness and coverage accounting.
3. Reconcile historical issuer, successor, security and ISIN relationships with primary evidence and preserve conflicts.
4. Complete independent privacy, false-positive and accessibility review. Internal automated tests are not an independent human review.
5. Do not enable server-side personal data until the threat model, consent, encryption/key management, access control, retention/deletion, audit and incident-response controls are implemented and independently reviewed.
6. User acceptance has not been recorded.

## Official-source refresh — 21 December 2026

- [MCA IEPF related services](https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html) lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5 and the separate Search Unclaimed/Unpaid Amount and Shares service.
- [MCA IEPF FAQ](https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html) defines IEPF-2 as the company statement of unclaimed/unpaid amounts and IEPF-4 as the company statement of shares transferred plus relevant dividend information. It explains that IEPF-4 investor-wise Excel details are mandatory company filing attachments. These must not be scraped or republished as a public VARTA person-search index.
- [MCA IEPF services help-kit index](https://www.mca.gov.in/content/mca/global/en/help-faq/e-filing-help-kits/company-efilings/iepf-services.html) showed IEPF instruction kits uploaded 07-Oct-2025 at retrieval.
- [MCA nodal-officer directory](https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html) says its data is based on latest IEPF-2 filings, is not for legal purposes, and should be verified with the concerned company.
- [MCA legacy investor-search help PDF](https://www.mca.gov.in/MCA21/dca/WebHelp/Help_MCA21_English.pdf#page=45) describes older search combinations including investor name and father/husband name, folio and demat identifiers. Treat this as legacy guidance, not proof that every field remains in the current interface.
- [IEPFA official search/login entry](https://iepfa.gov.in/login) remains the personal verification hand-off. Do not ask users to paste PAN, OTP, bank details or credentials into VARTA.
- [PIB guidance](https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=156739&lang=2&reg=3) describes IEPFA's search and seven-year transfer context. Any fee or claim-process wording displayed in VARTA must retain its source date and be rechecked before publication.

## Files changed in this run

- Added only this file: `data/forgotten-shareholders/handoffs/2026-12-21-2201-individual-wealth-finder-run.md`.
- No existing file was edited.
- No personal or client identifiers were added.

## Next action

Continue only with Finder-owned work: inspect every required scenario fixture/assertion, close demonstrable gaps, validate per-register provenance/freshness, and reconcile primary-source security lineage. Re-fetch `main` and reconcile concurrent changes before each edit. Then rerun exact-SHA tests, Pages deployment and live mobile/desktop acceptance. Keep all unrelated PRs and workstreams untouched. Do not declare final acceptance until every required gate, independent review and user acceptance are evidenced.

No email, registrar contact, claim submission or representation was made.
