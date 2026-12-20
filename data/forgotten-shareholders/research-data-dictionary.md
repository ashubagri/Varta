# VARTA Indian Unclaimed Share & Dividend Research Database

## Purpose
A public, source-linked research database for issuer-level unpaid dividend disclosures, IEPF evidence, listing/delisting history, legal-entity identity, corporate actions, share-quantity reconstruction and official claim contacts.

## Evidence rules
- **Primary**: issuer filing, exchange notice, MCA/IEPFA/SEBI record, depository or official RTA page.
- **Secondary lead**: commercial directory, news or third-party index; never promoted to verified without primary corroboration.
- **Provisional**: identity/date/status conflict or incomplete primary evidence.
- **Verified**: reviewer has checked the primary source and recorded the relevant page/clause and date.
- A source link is not itself proof of a holder's entitlement.
- Suspension, trading halt, compulsory delisting, voluntary delisting, liquidation and strike-off are separate event types.
- Preserve original issuer name; normalize names only in a separate alias field.
- CIN, exchange code, ISIN and RTA are distinct identifiers with effective dates.
- Never publish PAN, Aadhaar, folio, DP/client ID, bank details, signatures, addresses or shareholder-level datasets.

## Dataset catalogue
| File | Grain | Required evidence |
|---|---|---|
| issuer-dividend-disclosures.csv | One issuer disclosure / dividend period | Source, period, amount/unit, due or transfer date, evidence status |
| issuer-iepfevidence-register.csv | One public issuer-level IEPF evidence item | Form/evidence type, date, source, public-data boundary |
| delisting-evidence-register.csv | One listing/suspension/delisting event | Exchange, event type, effective date, primary order or explicit provisional status |
| issuer-verification-register.csv | One issuer candidate/legal-identity review record | Unique VARTA ID, candidate CIN, evidence status, primary sources, explicit unresolved fields |
| issuer-identity-evidence.csv | One issuer-name to legal-entity candidate evidence record | CIN/name evidence and explicit match assessment |
| company-name-successor-events.csv | One rename, merger or successor event | Old/new name, CIN/ISIN, effective date, primary filing |
| corporate-action-history.csv | One corporate action per security/event | Action type, ratio, record/ex-date/effective date, source |
| quantity-reconstruction-rules.csv | One calculation rule / linked event chain | Original holding date/quantity, verified events only, rounding rule |
| issuer-rta-contacts.csv | One issuer/RTA contact snapshot | Official source URL, role, contact, last checked date |
| issuer-security-history.csv | One issuer/security identifier evidence item | Exact issuer name, CIN/ISIN/scrip, authority, status, source, limits and next check |

## Quantity reconstruction
A reconstructed quantity is an estimate of arithmetic continuity, not proof of ownership. Begin with the certificate/demat quantity and acquisition/holding date. Apply only verified bonus, split, consolidation and successor-share ratios effective after that date. Treat rights issues, cash entitlements, fractional cash-outs, buybacks, mergers with multiple consideration legs and missing certificates separately. Preserve every event in the audit trail and show excluded/conflicting events.

## MCA and IEPF data boundary
MCA Company Master Data can help identify legal entities, CIN, status and registration attributes. It does not establish beneficial ownership, individual unpaid dividend, IEPF-2/IEPF-4 contents or entitlement. Restricted datasets and personal identifiers are not scraped or republished.

## Update process
Every imported record must include source URL, source date, retrieval/check date, evidence class and reviewer note. Recheck RTA contacts and claim instructions before a user acts. Do not describe the database as comprehensive until issuer universe, event coverage and source completeness are measured.
## Current source-backed coverage added in this research pass
- Dividend disclosures: ACC, Birla Corporation and Infosys added alongside prior issuer records.
- IEPF evidence: ACC annual-report due-date schedule; Birla Corporation and Infosys issuer-level transfer evidence; NSE compulsory-delisting notice index and delisting workbook index.
- Corporate actions: Vesuvius India 1:10 split and BSE Limited 2:1 bonus issue entered as completed events; India Glycols 1:2 split retained as proposal only and excluded from calculations.
- Successor/ISIN evidence: SEBI directory cross-reference for IB Infotech Enterprises / Indian Beverages; existing Hi-Tech Winding / Gujarat Winding link retained.
- RTA: Vesuvius, Infosys and BSE issuer contacts added. Vesuvius registrar transition is explicitly flagged because its FY2025 annual report and current issuer page name different RTAs.
- Quantity reconstruction: examples for 100 Vesuvius pre-split shares -> 1,000 and 100 eligible BSE bonus shares -> 300. These are arithmetic examples only, not investor entitlement determinations.
## BSE primary notice ingestion (additional)
- `bse-2023-compulsory-delisting-73.csv` imports all 73 company names and BSE scrip codes from Notice 20231121-33. BSE notice date: 21-Nov-2023; stated effective date: 23-Nov-2023. The row-level source is the original BSE notice page. The 73 rows establish the exchange notice's issuer list and effective event, not each issuer's later exit price, current legal status or IEPF position.
- `bse-delisting-status-corrections.csv` records Naisargik Agritech against the BSE primary notice, two 2026 BSE compulsory delistings, and five 2018 delisting rescissions/status reversals. Do not treat the 2018 rescinded delistings as continuing delisting events without later status evidence.
- The NSE archive page exposes a long history of initial/final public notices and an Orders of Delisting Committee page. These are indexed source repositories; PDF attachments and all issuer-level contents still require separate extraction. No claim of complete NSE notice ingestion is made.
- BSE Notice 20231121-33 is primary evidence that Naisargik Agritech (scrip 531365) was among the 73 issuers delisted effective 23-Nov-2023. Its ISIN conflict remains open and must not be resolved from name/scrip alone.
- `nse-delisting-committee-order-index.csv` imports 30 issuer/date entries shown on the official NSE Orders of Delisting Committee page. These are index entries only; individual orders must be read for operative direction, effective date, appeal/stay status and final delisting outcome.
## Expanded historical exchange indexes
- `bse-2017-delisting-55.csv` imports the 55 issuer rows and scrip codes in BSE Notice 20170821-27 (notice 21-Aug-2017; BSE effective date 23-Aug-2017). This is a BSE cross-delisting notice for companies already compulsorily delisted by NSE. The notice flags liquidation cases where exit price is not applicable.
- BSE Notice 20180702-28 is confirmed as a primary notice for 210 BSE-suspended issuers and six companies previously compulsorily delisted by NSE, effective 04-Jul-2018. The notice page identifies two annexures, but the annexure files were not successfully extracted into issuer-level rows in this pass. The five 2018 rescissions in `bse-delisting-status-corrections.csv` are explicit exceptions and must not be counted as current delistings without later evidence.
- `nse-delisting-committee-orders-2016-2018.csv` and `nse-delisting-committee-orders-2020.csv` extend the NSE order-index issuer list. Together with the existing 2021–2026 index file, the repository now has 131 issuer/date entries across these NSE order-index extracts. Each remains an index-level record until its linked order PDF is reviewed.
- NSE public notice archive exposes initial and final public notices from 2016 through 2026. The 2025–2026 final notices and historical final-notice cohorts still require systematic PDF extraction. The archive is a source inventory, not proof every proposed issuer reached final delisting.
- National completeness is not asserted: BSE 2018 Annexures I/II, older BSE notice years, all NSE individual PDFs, suspension/revocation/cancellation corrections and subsequent exit-price notices remain to be extracted and reconciled.
## Scheme documents, corporate actions and national source coverage
- `nse-scheme-document-index-sample.csv` records 20 issuer-level scheme-document index leads from the official NSE scheme-document page. These are filings/proposals, not completed mergers. No successor ISIN or share entitlement is inferred from a scheme index row.
- `national-source-coverage-register.csv` records official exchange/regulator sources, observed coverage, ingestion status and next extraction requirements for BSE, NSE, SEBI, MCA, issuer/RTA and IEPFA sources.
- NSE corporate actions feed (`https://www.nseindia.in/companies-listing/corporate-filings-actions`) exposes symbol, ISIN, company, purpose, face value, ex-date and record-date fields and a downloadable CSV control. It is the preferred free primary-source starting point for bulk bonus/split/corporate-action extraction. The feed is linked but not yet fully bulk-exported into VARTA; the starter corporate-action history must not be described as a national event history.
- NSE scheme document feed (`https://www.nseindia.in/companies-listing/corporate-filings-scheme-document`) is the primary starting point for scheme documents, observation letters and complaint reports. Every scheme requires an NCLT order/effective-date check and depository/issuer ISIN confirmation before recording a completed successor chain.
- RTA coverage remains issuer-by-issuer. The official NSE corporate filings directory and issuer shareholder-service pages are the source discovery points; current RTA identity must be confirmed against the issuer's latest investor page/annual report. Do not treat a generic exchange directory or old annual report as current contact proof.
- National completion requires an explicit universe denominator (all currently listed and historical delisted issuers across BSE/NSE, including SME/old exchanges where in scope), event coverage, PDF/workbook extraction, deduplication, legal entity/ISIN reconciliation and freshness checks. Until those are measured, the database is a research system with partial coverage.

## Security-history and RTA evidence update (10-Dec-2026)
- `issuer-security-history.csv` adds primary-source identifier records for Ankush Finstock, Global Blooms (India), Ichalkaranji Soya, Interactive Financial Services, Maa Leafin & Capital and Frontline Financial Services. ISIN ACTIVE is a regulator-directory status, not proof of current exchange trading or beneficial ownership. A CSE delisted-list inclusion is not a substitute for the operative delisting order/date.
- Frontline Financial Services' issuer website publishes CIN, BSE scrip and ISIN. Its issuer-published 2018 contact sheet names Link Intime as RTA; this is a historical contact snapshot only and must be reconfirmed before any claim.
- No new IEPF transfer assertion has been made for these six issuers in this pass because an issuer-specific IEPF-4 filing or completed transfer record was not located. Absence from this register is not evidence that no transfer occurred.
- The new evidence remains corporate/issuer-level. It does not identify a shareholder, prove folio ownership, or establish claim entitlement.

## SEBI PR 291/99 capital-market debarment cross-reference (10-Dec-2026)
- `sebi-pr291-1999-annexure-b-cross-reference.md` records the 49 issuer names in SEBI Press Release PR 291/99 dated 17-Dec-1999. SEBI stated that these 49 companies were debarred from the capital market for five years after failing to respond to the 20-Sep-1999 show-cause notice.
- Cross-reference to the 70-company starter cohort: 44 exact normalized name matches, four spelling/spacing variants held for manual review, and one Annexure B issuer (Caldyn Aircon Ltd.) not safely mapped to the cohort's Caldyn A Ltd. Do not auto-merge variants.
- The order is historical. This record does not imply a current restriction, delisting, liquidation, CIN, ISIN, ownership or IEPF entitlement.


### Supplemental listed-issuer records (VFS-0125–VFS-0133)
These fourteen records are supplemental current listed-issuer evidence, separate from the historical SEBI/vanishing-company cohort. CIN/name association is supported by primary issuer annual reports; complete exchange/security history, ISIN lifecycle and holder-level entitlement are not inferred. The IEPF issuer workqueue has two form research rows per issuer, but these are not proof that original MCA IEPF-2/IEPF-4 filings have been retrieved. The annual-report disclosures are aggregate only.
