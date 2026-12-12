# VARTA Forgotten Shareholders — Top Five Feature Plan

Last updated: 10 December 2026

## Product focus — only these five features

Development priority is restricted to the following features. Do not start unrelated modules until these five are stable, evidence-backed, mobile-tested and documented.

1. **Searchable IEPF Database** — searchable public issuer-disclosure evidence register related to IEPF-2 / IEPF-4; not a copy of restricted MCA filing datasets; includes public aggregate annual-report disclosures. Show issuer, CIN/ISIN where verified, form, FY, source, filing date, aggregate shares/amount where lawfully public and evidence status. The current 70-company cohort has 140 issuer/form workqueue rows and zero issuer-specific filing rows verified. A separate dated-disclosure history captures two annual-report statements for one issuer (FY2021-22 and FY2024-25); neither is an IEPF-2/IEPF-4 filing. Both MCA IEPF-2 and IEPF-4 datasets are CAT-3 restricted access; personal name/folio searches stay on official MCA services.
2. **Company History Tracker** — source-backed legal name, CIN, ISIN, exchange, merger, demerger, delisting and successor history. Never merge entities on name similarity alone. Preserve conflicting and provisional evidence.
3. **Corporate Action Calculator** — chronological split, bonus, consolidation, merger and demerger share-quantity chain. Only primary-source verified events are applied; pending/conflicting events are excluded. Fractional entitlements, multiple successor securities, eligibility and cash-in-lieu require explicit source terms.
4. **AI Share Certificate Scanner** — build on local OCR, issuer-name matching and human review. The current release uses browser-side Tesseract OCR, issuer-name matching and local rule-based hints for likely issuer/share count/face value; no AI extraction model is connected. Never infer ownership, legal entitlement or successor status from OCR alone. Do not upload/store certificate images or sensitive identifiers on the public site.
5. **Personalized Claim Roadmap** — browser-local checklist based on holding location, holder situation, holding format and issue type. It provides general next steps only; current issuer/RTA/IEPF requirements must be confirmed from official instructions.

## Current feature status

| Feature | Current implementation | Remaining work |
|---|---|---|
| Searchable IEPF Database | Searchable 70-issuer / 140-form workqueue | Verify and ingest issuer-level public filings and annual-report aggregate disclosures; national expansion |
| Company History Tracker | Searchable 70-company cohort, alias file and 25 dated events (15 verified, 9 provisional, 1 supported with date unresolved). Thirteen additional entries record the 27-Jul-2000 Lok Sabha answer identifying overlapping cohort companies as not traceable; spelling-variant cohort mappings remain provisional.; the latest adds the official 28-Feb-2000 Lok Sabha answer for Advance Bio-Coal, recording the exact issuer name and ROC prosecution action. CIN, BSE scrip and ISIN continuity remain separately unverified.; the latest adds an official 2003 Lok Sabha answer naming ADITYA ALKALOIDS in the prosecution list, without resolving its CIN or identity continuity with a similarly named private-company candidate.; the newest is a 2003 parliamentary/DCA historical-list entry for ACME Spinners (incorporation date stated as 04-Jun-1992), not proof of CIN or exchange listing. | Expand authoritative CIN/ISIN/name-history coverage and resolve conflicts |
| Corporate Action Calculator | Manual source-gated calculation worksheet and CSV ledger; reviewer attestation is explicit, and verified events require a source URL plus page/clause note | Automated verified action ingestion, multi-successor and fractional treatment, QA |
| AI Share Certificate Scanner | Browser-local OCR and candidate issuer-name search | better rule-based field coverage, explicit confidence/review cues and safer guided redaction; optional local AI only if a free model can run without sending certificate data to a server |
| Personalized Claim Roadmap | Browser-local personalized checklist | Better route rules and dated issuer/RTA/IEPF guidance |

## Evidence and privacy rules

- Every published fact must have source URL, retrieval date, evidence class, effective/publication date and review status.
- Separate legal issuer identity, security identity, exchange listing, RTA appointment, IEPF status, corporate actions and court proceedings.
- Unknown is not no. A missing document is not zero or proof of no entitlement.
- Public data may contain corporate identity and aggregate issuer-level figures only.
- Never publish holder names, joint holders, family relationships, exact addresses, PIN-linked identities, PAN/Aadhaar, folios, DP/client IDs, bank data, signatures, OTPs, logins or certificate images.
- Personal investor lookups must stay on official MCA/IEPFA services. Private family research is not a public feature and is not activated.
- Do not bypass CAPTCHA, login, licence, rate limits or access controls.
- Do not claim a live quote, national coverage, filing ingestion, OCR accuracy or legal entitlement without evidence.

## Release gates

1. Search and filters return correct issuer/form/status records and disclose denominator and verification counts.
2. Company history events have dated sources and clear confidence/verification states.
3. Calculator test cases cover ratios, chronology, excluded events, cash consideration and invalid inputs.
4. OCR runs locally, reports limitations and requires human confirmation; no AI model is claimed until connected and evaluated.
5. Claim roadmap branches correctly across the supported combinations and links current official sources.
6. Mobile layout, accessibility, link checks and browser tests pass on the latest commit before release is marked complete.

## Not in scope until the five features are stable

Pre-IEPF alerts, unrelated bank/insurance/PF/mutual-fund modules, paid market-data integrations, public family search, broad AI modules and unrelated product work. Keep existing experimental pages archived if needed, but do not allocate new development effort to them.
