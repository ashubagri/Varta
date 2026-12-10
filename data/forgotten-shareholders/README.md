# India's Forgotten Shareholders — research data

## Current public dataset
File: `sebi-vanishing-notice-1999.csv`

This file records the 70 company names enumerated in SEBI's public notice dated 14 September 1999.

Primary source:
- https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html

## Platform roadmap
See:
- Public roadmap: https://ashubagri.github.io/Varta/forgotten-shareholders-platform.html
- Detailed implementation plan: `platform-roadmap.md`

The wider platform is being built in stages. The public website currently provides the 70-company starter cohort, source-led research and recovery guidance. Identity research is now documented through VFS-0048; the seven newest additions are provisional company-name/CIN or ISIN leads, not confirmed identity merges. Some records remain candidates or unresolved and none are holder-level matches. It does not yet provide full-market issuer disclosure coverage, private holder search, live market-price feeds, automatic corporate-action valuation, alerts or confidential uploads.

## Important interpretation limits
- Inclusion means the company was named in this historical SEBI public notice concerning listing-agreement non-compliance and non-traceability.
- Inclusion is **not** a final finding of fraud.
- The notice refers to concerned stock exchanges; it does **not** by itself establish that each named company was listed on BSE.
- CIN, historical exchange admission, present MCA status, delisting status, IEPF linkage and later regulatory/court outcomes must be independently verified.
- Names are preserved as published in the notice. Normalised aliases must be stored separately after authoritative identity matching.
- Personal addresses and director contact details from historical notices are intentionally excluded.

## Data coverage and source quality
- Track coverage by issuer × financial year × form/document type.
- Record source URL, title, source date, retrieval date, page/row, evidence class, parser/reviewer status and any conflict.
- Prefer primary official records: MCA/IEPF, SEBI, BSE, NSE, NSDL, CDSL, issuer/RTA, courts, NCLT and IBBI.
- Label secondary reproductions as secondary; do not promote them to primary evidence.
- Respect source terms, rate limits and access controls. Do not bypass CAPTCHAs or scrape private RTA databases.

## Privacy boundary
The public repository is for corporate and issuer-level research. Never commit shareholder names, joint-holder names, father/spouse names, family relationships, exact addresses, PIN-linked identities, PAN, Aadhaar, folio numbers, demat identifiers, bank details, signatures, OTPs, logins or certificate images.

Any future holder-level matching must be isolated in a separate private workspace, with a documented lawful basis and purpose, data minimisation, access control, security, retention/deletion and legal review. Public surname-plus-PIN search and public genealogy matching are excluded.

## Status vocabulary
Use `Verified`, `Secondary lead`, `Pending`, `Conflicting`, `Not found` or `Not applicable`. Unknown is not the same as no. Never infer recovery entitlement from an active ISIN, historic listing, delisting, IEPF national total or company name similarity.

## Project objectives
1. Build a traceable archive of historical Indian issuers and securities.
2. Index public pre-IEPF disclosures and IEPF records by issuer and financial year.
3. Connect corporate actions and successor securities with a sourced audit trail.
4. Help investors and legal heirs understand official routes without promising recovery.
5. Keep private shareholder data out of the public archive.

## Maintainer note
This is a public-interest research and investor-awareness project, not a shareholder register, government portal, investment recommendation, legal opinion or claim-filing service.


## Private backend foundation

The existing VARTA Supabase project now contains a private `varta_research` schema with RLS-enabled tables for issuer master data, company-history events, market quotes and integration status. `anon` and `authenticated` have no direct table privileges; future ingestion must use a server-side service-role function. The tables are currently empty. API keys, data-feed contracts and institutional authorisations are not configured. No investor/holder-level personal data is accepted.

## Public company data import

The `company-data-import.html` page provides a browser-local CSV preparation workflow for official MCA/OGD company master exports and sourced company-history event records. It maps source columns, validates required fields, removes duplicate CIN rows in a master import, retains source/retrieval metadata and downloads a review CSV. It does not upload files, update GitHub automatically, or mark records as legally verified. Official OGD catalogue: https://data.gov.in/catalog/company-master-data.

## Public research workqueues (starter release)

These files are structured research queues, not a completed national dataset:

- `issuer-year-coverage.csv`: 70 SEBI 1999 notice names × five financial years (FY2021-22 to FY2025-26). Every row is initially **Not yet checked**; no missing document is inferred to mean no filing.
- `iepf-filing-index-template.csv`: blank index for evidence-backed IEPF-2 / IEPF-4 records. Record official source URLs and filing metadata; do not add holder-level personal data.
- `rta-directory.csv`: provider-level starting points only. No provider is assigned to an issuer without dated issuer-specific evidence.
- `company-identity-aliases.csv`: exact notice-name leads awaiting CIN, former-name, registered-office, security and exchange corroboration. No automatic entity merges.
- `corporate-action-calculator-template.csv`: event-input template. Use only official action ratios, record/effective dates, successor security identifiers and fractional-entitlement rules.
- `fuzzy-company-search.js`: browser-side fuzzy search over the 70 public company names only. Scores are discovery hints, not identity verification.

## Official filing references

- MCA IEPF related services (IEPF-2, IEPF-4, IEPF-5 and public search): https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
- MCA V3 IEPF forms FAQ: https://www.mca.gov.in/Ministry/pdf/V3-IEPF-Forms-FAQs.pdf
- IEPF-4 instruction kit: https://www.iepf.gov.in/content/dam/iepf/pdf/iepf-forms/Instruction-Kit-Form-No-IEPF-4-20240718.pdf
- IEPF-2 instruction kit: https://www.iepf.gov.in/content/dam/iepf/pdf/iepf-forms/Instruction-Kit-Form-No-IEPF-2-20240718.pdf

## Evidence and privacy rules

Keep company legal identity, exchange listing, security/ISIN, RTA appointment, IEPF filing, regulatory proceedings and insolvency status as separate facts. Preserve source date, effective date and source page. A SEBI public-notice lead is not a finding of fraud and does not independently establish exchange listing. Delisting alone does not cancel ownership. Do not publish folio numbers, PAN/Aadhaar, addresses of investors, demat identifiers, bank details, signatures, OTPs or credentials. Private-holder workflows require a separate secure backend and legal/security review.

- `issuer-identity-evidence.csv`: first three issuer-name leads reviewed. Candidate CINs/codes from non-primary sources are explicitly labelled and not treated as confirmed identity. The similarly named Adithya Alkaloids private company is not merged with the Aditya Alkaloids notice lead.

- The issuer identity evidence log now covers VFS-0001 to VFS-0024. VFS-0011, VFS-0012, VFS-0014, VFS-0016 and VFS-0023 have official MCA name/CIN evidence; VFS-0012 also has a BSE-hosted issuer filing. VFS-0014 and VFS-0024 have SEBI ISIN-directory leads. VFS-0018 to VFS-0021 and VFS-0024 have separate official SEBI/exchange evidence, while VFS-0013, VFS-0015, VFS-0017 and VFS-0022 remain unresolved. Some exchange/status details remain secondary leads. None of these entries proves an IEPF holding, successor status or individual claim entitlement.

## Product priority implementation notes

- Public IEPF index: aggregate issuer/form/FY filing data only. Do not copy investor names, father/husband names, home addresses, folios, DP IDs or account numbers into the public repository. MCA already offers official investor-wise unclaimed/unpaid search; direct users to MCA for personal lookups.
- Company history: use `company-history-events.csv` for dated, sourced legal name changes, mergers, demergers, delistings, ISIN changes and successor links. Do not infer a successor from similar names.
- Certificate identification: `certificate-decoder.html` is a limited local-preview prototype. It does not upload images, perform OCR, confirm ownership, identify successor securities or calculate live value.
- Claim guides: `iepf-5-guide-hindi.html` and `iepf-5-guide-marwari.html` provide Hindi and Marwari self-claim guidance. They link to official IEPF-5 instructions and FAQs and explain the SEBI 2026 physical-securities special window. VARTA never asks users to send original certificates; official processes may require originals to be sent to the issuer/RTA under written instructions.
- Company SEO pages should be generated only when a company has meaningful, verified, unique evidence; avoid thin duplicate pages.
- Alerts and bank/mutual-fund/insurance/PF modules remain future work and need their own official data sources and privacy/security review.

- The identity evidence log now extends through VFS-0034. VFS-0027 has a verified exchange-notified rename to Gujarat Winding Systems Limited (effective 20-Feb-2025; CIN L22122GJ1988PLC010503; scrip 541627). VFS-0032 has a strong exact-name issuer match (CIN L65910GJ1994PLC023393; ISIN INE064T01018; BSE scrip 539692). Individual research pages exist for these two records. VFS-0033 has a Delhi Stock Exchange suspension-list lead; VFS-0028 has a secondary market-data code lead. Other names in VFS-0025–0034 remain unresolved until primary evidence is found.
- The archive search now performs typo-tolerant fuzzy matching across the 70 public company names. This is not a national company search and does not search personal holder data. The archive links personal investor searches directly to MCA.


## IEPF issuer filing workqueue
- File: `iepf-issuer-filing-index.csv` — 140 rows covering 70 SEBI starter-cohort issuers × IEPF-2 and IEPF-4.
- Every row is currently marked not verified; no IEPF filing has been claimed as ingested from this register.
- MCA Corporate Data Management's 20-Nov-2026 dataset framework classifies IEPF-2 and investor-wise IEPF-4 as Restricted Access (CAT-3). Do not attempt to bypass access controls or copy personal holder records into VARTA.
- Public aggregate figures may be indexed only when sourced from issuer annual reports, exchange filings or other lawful public disclosures.
- Public index: https://ashubagri.github.io/Varta/iepf-filing-index.html

## New public tools
- Company history tracker: https://ashubagri.github.io/Varta/company-history-tracker.html
- Certificate OCR and indicative value worksheet: https://ashubagri.github.io/Varta/certificate-decoder.html. OCR runs in the browser; the price is manually entered, not live.
- Official unclaimed-asset portal guide: https://ashubagri.github.io/Varta/unclaimed-assets.html

- Official dataset access and privacy matrix: `official-data-access-register.csv`.


## National issuer data and privacy controls
- Official OGD/MCA company master resource ID: `4dbe5667-7b6b-41d7-82af-211562424d9a`; use `company-data-import.html` for bounded batch downloads (maximum 5,000 per batch) or official CSV/ZIP imports.
- Runbook: `national-issuer-import-runbook.md`. National master import is **not complete** until all batches are imported, deduplicated and reconciled.
- Public aggregate disclosure template: `public-disclosure-evidence-template.csv`; process: `public-disclosure-research-protocol.md`.
- Private family research: `private-research-security-blueprint.md` — design-only, not activated on the public website.
- Market valuation: `market-data-integration-contract.md` — blocked until authorised data access and display rights exist.
