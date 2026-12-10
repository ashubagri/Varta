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

The wider platform is being built in stages. The public website currently provides the 70-company starter cohort, source-led research and recovery guidance. It does not yet provide full-market issuer disclosure coverage, private holder search, live corporate-action valuation, alerts or confidential uploads.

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
