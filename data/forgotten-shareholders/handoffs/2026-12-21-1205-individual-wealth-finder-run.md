# Individual Wealth Finder — 12:05 IST scheduled run handoff

**Run date:** 2026-12-21 (Asia/Kolkata)  
**Parent main SHA fetched immediately before this edit:** `c012b73708e28f849d4b2d7e67ec98bff8f584ac`  
**Priority:** Individual Wealth Finder only  
**Acceptance:** NOT ACCEPTED — release gate remains open.

## Repository state

- Repository: https://github.com/ashubagri/Varta
- Default branch: `main`; latest commit was fetched again immediately before this handoff. No newer commit appeared between inspection and this write.
- Open PRs inspected: #41, #40, #120, #118, #98, #90, #89, #83, #81, #80, #79, #78, #77 and #76. They remain unmerged and untouched. The non-Finder feature/research PRs were not advanced.
- Branch search returned `main` plus existing research/fix branches. No branch was force-updated.
- Earlier handoff records branch protection disabled; this run did not change repository settings.

## Exact-main workflow results

Fetched push-triggered workflow runs for exact SHA `c012b73708e28f849d4b2d7e67ec98bff8f584ac`. All three completed successfully:

| Workflow | Run | Result |
|---|---:|---|
| Individual Wealth Finder live acceptance | [50736807391](https://github.com/ashubagri/Varta/actions/runs/50736807391) | success |
| VARTA site checks | [50736807315](https://github.com/ashubagri/Varta/actions/runs/50736807315) | success |
| GitLab mirror | [50736807356](https://github.com/ashubagri/Varta/actions/runs/50736807356) | success |

These runs are associated with the exact parent main SHA above. This handoff commit is documentation-only; no test result is attributed to the resulting documentation SHA unless a workflow explicitly runs for it.

## Fresh official-source research — 21 December 2026

1. MCA IEPF related services currently lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5, Search Unclaimed/Unpaid Amount and Shares, and the nodal-officer directory:  
   https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
2. MCA IEPF FAQ defines IEPF-2 as the statement of unclaimed/unpaid amounts; IEPF-4 as the statement of shares transferred and information about shares and unclaimed/unpaid dividend not transferred to IEPF; IEPF-5 is the investor claim form:  
   https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
3. The MCA nodal-officer directory states its information is based on the latest IEPF-2 submitted and cannot be used for legal purposes; claimants are advised to verify details with the concerned company's nodal officer:  
   https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html
4. MCA's IEPF-5 instruction kit describes a logged-in MCA application flow, generation of an SRN, claimant intimation to the company/bank, dispatch of documents and submission of postal receipt:  
   https://www.iepf.gov.in/content/dam/iepf/pdf/iepf-forms/Instruction-Kit-Form-No-IEPF-5-20240718.pdf
5. MCA's 20-Nov-2026 dataset catalogue identifies IEPF-2, IEPF-1 and investor-wise IEPF-4 data as restricted categories. Do not ingest restricted investor-wise data into VARTA:  
   https://www.mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf
6. PIB's 7-Aug-2026 release described IEPFA Portal 2.0 as a proposed portal, with a planned November 2026 rollout after UAT, stakeholder training and pilot:  
   https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2296238&lang=2&reg=48
7. A 17-Nov-2026 Business Standard interview with the IEPFA CEO reported the Portal 2.0 rollout was then expected by March 2027, later than the earlier November target:  
   https://www.business-standard.com/amp/industry/news/iepfa-to-upgrade-investor-claims-portal-targets-200-crore-in-disbursals-126111701349_1.html
8. PIB's year-end review confirms the existing integrated IEPFA portal was launched in August 2025, integrating MCA-21, NSDL/CDSL and PFMS:  
   https://www.pib.gov.in/PressReleasePage.aspx?PRID=2210429&lang=1&reg=1

**Product implication:** Keep the present official MCA/IEPFA search and claim routes as the live hand-off baseline. Do not describe Portal 2.0 features as available merely because they were demonstrated or planned. Recheck official launch status before updating user instructions. The existing integrated portal and the proposed Portal 2.0 are distinct.

## Current acceptance position

The current implementation audit and preceding handoff establish:
- Forgotten Shareholders → Finder navigation and responsive browser journeys exist.
- Browser-only optional clues are kept separate from public issuer evidence; restricted personal investor records are not scraped or indexed.
- Official MCA/IEPFA and depository hand-offs are present.
- 39 configured public CSV registers are a configuration count, not a national denominator. A durable per-register row-count, vintage, retrieval and status ledger is still required.
- The browser suite tests multiple viewport widths, navigation, privacy boundaries, no-result behavior, company-name normalization and selected accessibility checks.
- The 14-scenario fixture catalogue is not yet evidence that all 14 cases have complete independent end-to-end assertions for result classification, evidence, limitations and next action.
- Full primary-evidence reconciliation of all historical issuer/CIN/ISIN/merger/successor links remains incomplete.
- Independent privacy and false-positive review and explicit user acceptance remain outstanding.

## Next action

Continue only Finder work:
1. Turn each required synthetic scenario into a browser assertion covering result class, evidence/provenance state, false-positive limitation and official next-step guidance.
2. Build the public-register coverage/freshness ledger. Record source title, publisher, URL, retrieval date, publication vintage, retrieval status, row count and denominator availability; state “denominator unavailable” rather than inventing one.
3. Reconcile historical issuer and successor/security links only from primary evidence and preserve conflicts.
4. Run full Python, site, Pages and live-browser checks against the resulting exact main SHA; report exact run IDs.
5. Publish final acceptance only when every one of the ten criteria has evidence.

Do not resume unrelated PRs, Case A/B, national issuer research, hydrogen, SEO/analytics, cosmetic work or other automations. Do not contact registrars, send emails, submit claims, make representations, bypass CAPTCHA or access restricted investor-wise data.

**Privacy:** This public handoff contains no real claimant identity, folio/DP number, certificate identifier, address, signature, bank information or private investor record.
