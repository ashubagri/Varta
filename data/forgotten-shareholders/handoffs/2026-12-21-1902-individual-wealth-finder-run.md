# VARTA Individual Wealth Finder — 19:02 current-main verification handoff

**Evidence date:** 21 December 2026, 19:02 IST  
**Repository:** https://github.com/ashubagri/Varta  
**Branch:** main  
**Main SHA fetched before this handoff write:** `e9c12ed13f671f6d0ebcd56754c5f55d07e8ff31`  
**Scope:** Individual Wealth Finder only.

## Start-of-run repository audit

- Fetched `main`; head was `e9c12ed13f671f6d0ebcd56754c5f55d07e8ff31`, commit message: `Record 18:01 Individual Wealth Finder exact-main handoff`.
- Inspected recent commit history, open PRs and recent Actions runs.
- Open PRs #120, #118, #98, #90, #89, #83, #81, #80, #79, #78, #77, #76, #41 and #40 remain open and untouched. No unrelated PR was merged, closed or edited.
- Existing 18:01 handoff was read. It identifies the current bounded scope and outstanding scenario/coverage/privacy acceptance blockers.

## Exact-SHA workflow results — e9c12ed13f671f6d0ebcd56754c5f55d07e8ff31

All relevant runs returned completed/success for this exact SHA:

- Finder live acceptance, run 50801342216: SUCCESS — https://github.com/ashubagri/Varta/actions/runs/50801342216
- VARTA site checks, run 50801342262: SUCCESS — https://github.com/ashubagri/Varta/actions/runs/50801342262
- GitHub Pages deployment, run 50801338539: SUCCESS — https://github.com/ashubagri/Varta/actions/runs/50801338539
- GitLab mirror, run 50801342263: SUCCESS — https://github.com/ashubagri/Varta/actions/runs/50801342263
- Main push workflow, run 50801339586: SUCCESS — https://github.com/ashubagri/Varta/actions/runs/50801339586
- Handoff workflow, run 50801340262: SUCCESS — https://github.com/ashubagri/Varta/actions/runs/50801340262

These prove the configured checks ran successfully on this SHA. They do not, by themselves, prove every required synthetic scenario, every historical security link, a nationwide coverage denominator, or final user acceptance.

## New official-source finding — 21-Dec-2026

The Ministry of Corporate Affairs' public Data Framework Datasets document, retrieved during this run, classifies IEPF-2 and IEPF-4 investor-level datasets as **Restricted Access (CAT-3)**. The IEPF-4 description includes investor-wise identity and holding fields. This reinforces the product boundary: do not ingest, mirror, index or republish investor-wise IEPF-4 attachment data as a public VARTA dataset.

Source: https://www.mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf  
Document title: Data_Framework_Datasets for upload  
Retrieval date: 21-Dec-2026.

Official MCA services and FAQ were also checked:
- https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
- https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html

MCA distinguishes company filing forms IEPF-2/IEPF-4 from the investor-facing search facility. MCA's nodal-officer directory states that results are based on latest IEPF-2 filings and should be verified with the company:
https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html

The IEPFA official search entry remains:
https://iepfa.gov.in/login

## Current acceptance blockers

1. Demonstrate every requested synthetic scenario with a named fixture and assertion, including joint holders, father/husband distinction, duplicate/common names, historical merger, physical folio, IEPF transfer, issuer-held dividend, demat hand-off, restricted/no-result, false-positive and deceased/legal-heir route.
2. Publish defensible per-register coverage and freshness denominators. The 39 configured registers and 2,821 mixed rows are not a nationwide issuer or investor denominator.
3. Validate historical issuer/successor/security relationships individually against primary evidence; preserve conflicts.
4. Complete independent privacy, false-positive and accessibility review.
5. Re-run exact-SHA live mobile/desktop acceptance after any feature-code changes.
6. Obtain user acceptance. Do not declare final acceptance until all ten criteria have evidence.

Personal identity clues remain local-only notes; they are not matched against private investor-wise records. Official personal verification remains on IEPFA/MCA, issuer/RTA and authorised depository routes. No private backend is enabled.

## Files changed in this run

- Added only this progress handoff.
- No Finder code or public source dataset changed.
- No unrelated feature, case study, research batch, automation or cosmetic work advanced.
- No emails sent, registrars contacted, claims filed or representations made.
- No real investor identifiers added.

## Next action

Inventory the current Finder test suite and fixtures against the complete requested scenario list. Implement/verify only missing Finder-owned synthetic tests and honest source-coverage accounting. Re-fetch main before each edit, reconcile concurrent commits, preserve unrelated PRs, and run the complete exact-SHA test/deployment/live-browser matrix. Keep the acceptance gate open until every criterion is evidenced.
