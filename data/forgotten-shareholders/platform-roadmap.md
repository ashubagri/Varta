# VARTA Forgotten Shareholders — Platform Roadmap

Last updated: 10 December 2026

This roadmap turns the platform vision into staged work. It does **not** imply that planned integrations or private services are already live.

## Current public product
- A searchable starter cohort of 70 company names from SEBI's 14-Sep-1999 public notice.
- Source-led company research, evidence-quality labels, regulatory-event chronology and recovery guidance.
- A public-interest archive, not a claim agent, government portal, RTA, law firm or recovery guarantee.

## Build principles
1. **Evidence before assertion.** Every published fact must have a source, retrieval date, evidence class and review state.
2. **Separate tracks.** Legal issuer identity, security/ISIN, exchange listing, RTA mandate, IEPF status, corporate actions and court proceedings must not be conflated.
3. **Unknown is not no.** Missing or inaccessible data remains unknown.
4. **Public corporate records only in the public index.** Do not publish holder names, joint holders, addresses, PIN-linked identities, family relationships, PAN/Aadhaar, folios, demat identifiers, bank data, signatures or certificate images.
5. **No scraping around controls.** Use public/authorised records, respect terms, rate limits and access controls. No CAPTCHA bypass or private RTA database scraping.
6. **No false precision.** Calculations stop when a corporate-action link, fractional treatment, price or dividend entitlement is unverified.

## Capability roadmap
### 1. Unified source aggregation
- Issuer/year index of annual reports and investor disclosures.
- MCA/IEPF Form IEPF-2: unclaimed/unpaid amounts and nodal-officer details.
- MCA/IEPF Form IEPF-4: shares transferred and information about shares and unclaimed/unpaid dividends not transferred.
- Public issuer/RTA unclaimed suspense account notices and claim contacts.
- BSE/NSE/SEBI notices, regional exchange archives, depository issuer/ISIN records, court and insolvency records.
- Coverage is measured issuer × financial year × document type. Do not claim 5,000+ issuer coverage until measured and independently QA'd.

### 2. Search and identity resolution
- Fuzzy/phonetic search for company names, former names, abbreviations, CINs, ISINs and exchange codes.
- Show match reasons and candidate identity conflicts; never auto-merge on name similarity alone.
- Holder-name, joint-holder, father/spouse, address/PIN and genealogy matching is **not** a public feature. Any future user-authorised matching must be isolated in a private workspace after legal, privacy and security review.

### 3. Corporate-action time machine
- Build a sourced chain of splits, bonus issues, rights, mergers, demergers, successor securities, name/ISIN changes, cash consideration and fractional treatment.
- Store ratio, record date, ex-date, effective date, source, security identity and reviewer status.
- Current valuation requires a timestamped official or licensed quote. Dividend estimates require verified declared rates, entitlement and payment/IEPF status.
- No live quote, historic dividend or current value is invented. Unlisted/delisted cases can show “not currently priceable”.

### 4. Recovery pathway engine
- Route checklists for issuer/RTA, suspense account, IEPF, physical certificates, transmission, duplicate certificates, name/signature mismatch, merger/successor and liquidation.
- Templates are drafts only; the user reviews and submits via the official issuer/RTA/MCA process.
- Never collect OTPs, DSC private keys, bank passwords or claim-portal credentials.

### 5. Research and B2B tools
- Bulk scans and watchlists only in a private, access-controlled workspace.
- Pre-IEPF alerts must use verified dividend dates and current rules; show assumptions and uncertainty.
- No sale or advertising use of holder-level personal data.

## Privacy and legal readiness
- DPDP Act 2023 and DPDP Rules 2025 have staggered commencement dates. Track provisions and rules by effective date; do not claim full commencement on the notification date.
- Before holder-level data processing: legal review of lawful basis, purpose, notice, minimisation, security, retention, deletion, grievance and processor arrangements.
- Static GitHub Pages is suitable for public corporate research, not confidential holder records, OTP/KYC, private uploads or family-tree matching.

## Private backend foundation (10-Dec-2026)
A private `varta_research` schema has been created in the existing VARTA Supabase project with four RLS-enabled tables: `issuer_master`, `company_history_events`, `market_quotes` and `integration_registry`. Direct `anon` and `authenticated` table access is revoked; service-role access is reserved for future server-side connectors. The integration registry records OGD/MCA, NSE, BSE, IEPF, RBI AA, UDGAM, IRDAI, SEBI MITRA and EPFO access states. The tables currently contain no research rows; no external API credentials, agreements or regulator approvals were supplied or configured. No holder-level personal data is stored.

## Implemented local ingestion workflow (10-Dec-2026)
- Browser-only CSV import for OGD/MCA company master snapshots and issuer corporate-event data.
- Column mapping, required-field checks, duplicate CIN suppression, source metadata and downloadable review CSV.
- Import files remain on the user's device; no personal shareholder data is supported.
- This prepares review-ready data but does not replace official event research or automatically publish to GitHub.

## First implementation milestones
1. Source coverage tracker by issuer/year/form.
2. Public IEPF-2/IEPF-4 filing index with aggregate-only extraction.
3. RTA and unclaimed suspense public notice directory.
4. Company identity graph and company-name fuzzy search.
5. Corporate-action event graph and test cases.
6. Versioned recovery checklists and source review.
7. Private workspace only after a separate security/privacy project.

## Official starting sources
- MCA IEPF services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
- IEPF-2 instructions: https://www.iepf.gov.in/content/dam/iepf/pdf/iepf-forms/Instruction-Kit-Form-No-IEPF-2-20240718.pdf
- SEBI Investor FAQ (July 2025): https://www.sebi.gov.in/sebi_data/faqfiles/jul-2025/1752726453064.pdf
- MeitY DPDP Rules Gazette: https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf

## Status language
- **Live:** visible on the public VARTA website now.
- **In progress:** manual research or implementation underway.
- **Planned:** not yet implemented.
- **Blocked:** requires licensed data, private backend, legal/security review or other dependency.


## Implemented tools (10 December 2026)
- Searchable issuer-level IEPF workqueue: 140 rows (70 cohort issuers × IEPF-2 and IEPF-4); all remain unverified until an original public issuer filing or aggregate disclosure is captured. MCA's 20-Nov-2026 data framework classifies IEPF-2 and investor-wise IEPF-4 datasets as CAT-3 restricted access. VARTA will not bypass access controls or publish personal investor records.
- Company history tracker: public search page backed by the 70-name cohort, alias CSV and event CSV. Verified and provisional events are distinguished.
- Certificate worksheet: browser-side English OCR using Tesseract.js and an indicative value calculation using a user-entered market price and verified current share quantity. No live market quote, automated corporate-action engine or proof of ownership is provided.
- Unclaimed-assets navigator: official entry links for the Government Common Landing Portal, RBI UDGAM, IRDAI Bima Bharosa, SEBI/MF Central MITRA, IEPFA/MCA and EPFO member/passbook services. No private account credentials are collected.
- New public URLs: `company-history-tracker.html`, `iepf-filing-index.html`, `unclaimed-assets.html`.


## Implementation update — 10 December 2026

### Newly published interactive tools
- `corporate-action-calculator.html`: source-URL-gated chronological share-quantity worksheet. Supports split/subdivision, bonus, consolidation, merger/scheme ratio and demerger entitlement as manually entered events. Only events manually marked verified are applied; pending/conflicting events are excluded; rights issues are not counted as free shares. Exports the event ledger as CSV. This is a worksheet, not a sourced national action database or legal entitlement determination.
- `recovery-pathway.html`: browser-local checklist builder for unknown, active RTA, suspense, IEPF and successor/delisted situations; alive, deceased with/without Will and NRI cases; physical/demat holdings; and common mismatch issues. It does not collect personal identifiers or generate/submit legal forms.
- `issuer-document-coverage-template.csv`: issuer × financial year × document type coverage schema.
- `corporate-actions-template.csv`: evidence schema for corporate action chains and security continuity.

### Still not complete
- National issuer identity data has not yet been populated from the full OGD/MCA company master; OGD catalog lists an open Company Master Data resource and API, while the MCA Corporate Data Management export interface currently presents a CAPTCHA. API credentials and a verified bulk export are not present in this repository.
- Public pre-IEPF annual-report/suspense-account disclosures have not been ingested at national scale. The SEBI LODR annual-report disclosure requirement is an appropriate issuer-level source for aggregate suspense-account balances; holder identities are not required for this public index.
- No automated corporate-action source ingestion, live quote service, historic dividend accrual engine, private family workspace, alerts or production API integrations are live.
- The public research scope excludes personal shareholder names, joint-holder/family relationships, PAN, exact addresses and folio/demat identifiers. Private family matching remains blocked pending separate lawful-basis, privacy, security and retention design.
- The calculator and checklist pages have been published, but browser/CI validation must still complete before they can be called fully QA-passed.

### Official source notes
- OGD Company Master Data catalogue: https://data.gov.in/catalog/company-master-data
- MCA Corporate Data Management company master page: https://www.mcacdm.nic.in/company-master-details.php
- SEBI LODR Regulation 39(4), Schedule VI suspense-account disclosures: https://www.sebi.gov.in/sebi_data/attachdocs/sep-2023/1695374243341.pdf
- DPDP Rules and commencement are staggered; track the Gazette timeline rather than claiming every provision commenced on notification day: https://www.meity.gov.in/documents/act-and-policies/digital-personal-data-protection-rules-2025-gDOxUjMtQWa


### Additional implementation update — issuer watchlist
- `pre-iepf-watchlist.html`: local browser watchlist for public issuer-published transfer/review dates, with CSV export and optional notifications while the page is open. It stores only public issuer-level metadata in browser local storage. It is not a background monitor, not a shareholder folio tracker and does not calculate legal transfer dates from incomplete data.
- Legal basis displayed in the tool: Companies Act 2013 section 124 distinguishes seven years from transfer to the Unpaid Dividend Account for unpaid dividend amounts from the seven-consecutive-year test for shares. The statutory explanation says a dividend paid or claimed during the period interrupts the share-transfer condition. See India Code: https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf


## National issuer import workflow (10-Dec-2026)
- Added bounded browser-side API batch import for the official OGD/MCA company-master resource `4dbe5667-7b6b-41d7-82af-211562424d9a` (up to 5,000 records per batch). A free OGD API key is supplied by the maintainer at runtime and is not saved or committed. If browser CORS blocks the call, use the official OGD catalogue CSV/ZIP download.
- Added import runbook: `national-issuer-import-runbook.md`.
- **Not yet complete:** the full multi-million-row national dataset has not been imported, deduplicated, reconciled or QA'd. No national coverage claim is made.

## Public disclosure collection controls (10-Dec-2026)
- Added aggregate-only disclosure evidence template: `public-disclosure-evidence-template.csv`.
- Added source and extraction protocol: `public-disclosure-research-protocol.md`.
- Nationwide issuer/year/document collection remains in progress. The 70-company × five-year queue is a research workqueue, not verified coverage.

## Privacy and valuation gates (10-Dec-2026)
- Added `private-research-security-blueprint.md`. Family/shareholder personal-data research remains design-only and must run, if approved, in a separate private application. It is intentionally not activated on public GitHub Pages.
- Added `market-data-integration-contract.md`. Live quotes/valuation remain blocked until an authorised provider agreement, credentials and public display rights are obtained. No live feed is connected.
- Platform roadmap now links to these specifications and the public OGD importer.
