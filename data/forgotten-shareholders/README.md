# India's Forgotten Shareholders — research data

## Current public dataset
File: `sebi-vanishing-notice-1999.csv`

This file records the 70 company names enumerated in SEBI's public notice dated 14 September 1999.

Primary source:
- https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html

## Platform roadmap
- Shareholder wealth-history specification and authority routing: `shareholder-wealth-history-and-action-roadmap.md`. It covers rights/bonus/split/consolidation/merger/demerger, dated dividend states, successor securities and case-specific issuer/RTA/MCA/IEPFA/exchange/SEBI/depository/NCLT/IBBI/RBI routing.
See:
- Public roadmap: https://ashubagri.github.io/Varta/forgotten-shareholders-platform.html
- Detailed implementation plan: `platform-roadmap.md`

The wider platform is being built in stages. The public website currently provides the 70-company starter cohort, source-led research and recovery guidance. Identity research is now documented through VFS-0121. The 121 entries are evidence records, not 121 verified legal identities; provisional company-name/CIN or ISIN leads are not confirmed identity merges. The original 70-company SEBI cohort and additional CSE notice leads are separate research populations. Some records remain candidates or unresolved and none are holder-level matches. It does not yet provide full-market issuer disclosure coverage, private holder search, live market-price feeds, automatic corporate-action valuation, alerts or confidential uploads.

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

## IEPF filing-watch update — 14-Dec-2026

A new issuer-level pre-transfer notice was captured from the NSE archive: **Vipul Organics Limited** (CIN `L24100MH1972PLC015857`). The issuer notice is dated 02-Dec-2026 and appeared in the newspaper publication dated 04-Dec-2026. It concerns shares linked to final dividend FY2018-19 and later unpaid/unclaimed dividends, with the issuer stating a transfer to IEPF during FY2026-27 unless the claim is made by 01-Mar-2027. The notice identifies Bigshare Services Private Limited as RTA and links the issuer's due-for-transfer page: https://www.vipulorganics.com/IEPF.htm. The public disclosure row records issuer metadata, dates and source only. No shareholder list was opened, copied or published; the notice does not establish an IEPF-2/IEPF-4 filing or state an aggregate share count/value. Source: https://nsearchives.nseindia.com/corporate/PowericaNSE_04122026124410_Newspaper_intimation04122026signed.pdf#page=2 (Vipul Organics notice within the NSE-hosted newspaper PDF).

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
- File: `iepf-issuer-filing-index.csv` — 150 rows covering 75 issuer entries (70 SEBI starter-cohort issuers plus 5 supplemental evidence issuers) × IEPF-2 and IEPF-4.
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


## Research checkpoint — 11 December 2026

This checkpoint records the actual state of the issuer workqueues. It is not a declaration that the 70-company review is complete.

### Current verified coverage counts

- Identity cohort: 70 SEBI-notice issuers. MCA OGD exact-name run returned one exact-name candidate (ACME SPINNERS LIMITED, CIN U01711KA1992PLC013218) and 69 no-exact-name results. A no-exact-name result is not proof that a company is absent, dissolved or never incorporated. Former-name and CIN-history resolution remains open for the cohort.
- Issuer-year workqueue: 350 rows (70 issuers × FY2021-22 to FY2025-26). As of the 12-Dec-2026 review protocol, 5 rows for VFS-0032 Interactive Financial Services (all five FYs) have been reviewed and 345 remain not yet reviewed. The report disclosures do not prove issuer-specific MCA IEPF-2/4 filing status; those form checks remain a separate 150-row workqueue.
- IEPF workqueue: 150 rows (75 issuer entries: 70 starter-cohort issuers plus 5 supplemental evidence issuers × IEPF-2 and IEPF-4). These are not 150 verified original MCA form receipts. Capture issuer, CIN, form, SRN/filing date where publicly available, FY and aggregate figures only.
- Dividend disclosure register: 12 issuer-specific records currently present. Each record must retain its own source, period, amount unit and transfer dates; do not convert aggregate figures into holder entitlement.
- Delisting register: issuer-specific leads are mixed evidence quality. Maa Leafin & Capital Ltd (CSE scrip 23476) is included in the official CSE notice CSE/LD/15801/2023 dated 23-Mar-2023. The notice inclusion is verified, but its separate operative date and exit-offer terms are not stated there. Ankush Finstock, Kesar Greenfield and Naisargik Agritech remain provisional until original exchange orders/security records are captured.
- Corporate actions: no issuer-level successor ratio should be applied unless the official issuer/exchange scheme or corporate-action notice supplies the ratio, relevant dates, successor identifier and fractional-entitlement treatment.

### Official source handling notes

- MCA Corporate Data Management portal: https://mcacdm.nic.in/company-master-details. The portal displays Company Master Details with an as-of date; the live page observed on 11-Dec-2026 displayed data as of 04-Oct-2026. Use an exported official master dataset or MCA master-data record for each CIN; preserve the dataset as-of date. Do not treat the historical OGD exact-name query as a complete former-name search.
- MCA IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html. It defines IEPF-2 as the statement of unclaimed/unpaid amounts and nodal officer details, and IEPF-4 as the statement of shares transferred and information on shares and unpaid/unclaimed dividend not transferred. The FAQ describes mandatory investor-wise Excel attachments for IEPF forms in V3. VARTA's public archive must therefore retain issuer-level filing metadata and aggregate public disclosures only; do not ingest investor-wise attachments.
- MCA public documents service: annual returns and balance sheets are public documents, but MCA's help states that viewing the documents requires login and payment. Record a document as unavailable to this workflow rather than Not filed if the public document cannot be inspected.
- NSE/BSE/CSE exchange notice pages and downloadable workbooks are discovery sources. A batch notice/index is not an issuer-level event until the individual issuer row/order is parsed and linked to the correct legal entity and security identifier.

### Completion gates for each workstream

1. **Identity:** exact legal name, CIN and status from MCA; former-name event with effective date and filing evidence; separate security/ISIN/exchange corroboration. No merge on name similarity alone.
2. **Delisting:** original exchange notice/order, issuer/security identifier, operative date, applicable exit mechanism/price document and any subsequent appeal or revocation. Keep suspension, debarment and delisting as separate event types.
3. **Annual reports:** inspect the actual report or filing record for each issuer-year; capture page, document date, URL and whether the relevant IEPF/dividend/RTA disclosures are present. Use Not found only after a documented search; use Not accessible where a login/payment barrier prevents inspection.
4. **IEPF-2/4:** capture filing proof and aggregate data with form, FY, SRN/date and source. Never copy the investor-wise attachment into public VARTA data.
5. **Dividends:** capture dividend year, amount and unit, record/transfer due date, actual transfer date where disclosed, source page and whether shares were also transferred.
6. **Corporate actions:** verify official event type, ratio, record/effective dates, successor company/security/ISIN and fractional treatment before allowing calculator use.
7. **Scanner and recovery guidance:** extracted issuer/security clues remain candidate matches until human review against the verified registers. Recovery steps must link to issuer/RTA/IEPF official instructions and must not imply that a public issuer record proves a particular person's ownership.

### Evidence status vocabulary

Use Verified, Secondary lead, Pending, Conflicting, Not found after documented search, Not accessible or Not applicable. Keep the source URL and retrieval date for every completed check. Never replace an unreviewed row with Not found merely to close the queue.


## NSE delisting-index cohort cross-check — 11 December 2026

A reproducible exact-name cross-check is now stored at `nse-70-cohort-index-crosscheck-2026-12-11.csv`. It compares all 70 names in the 14-Sep-1999 SEBI cohort against the 30 issuer rows currently ingested from the NSE official Delisting Committee order index. The check found **zero exact-name matches**. This is a scoped negative result only: it does not prove that any issuer was never listed on NSE or has no NSE order, because former names, spelling variants, alias chains and the individual order attachments have not all been resolved. The source index itself lists issuer/order dates but individual orders are required to establish operative directions, effective dates and appeal/stay status.

The GitHub Actions checks for commit `0fb8c5ac5b044c615f3cfb7d72cfc1b8be1734c7` subsequently completed successfully: site validation, Pages build/deployment and GitLab mirror. These are deployment checks, not research-completion evidence.


## Lok Sabha 2000 vanishing-company status crosswalk

File: `lok-sabha-2000-142-company-status-crosswalk.csv`

This source-backed crosswalk records 49 matches or explicitly marked name variants between the 70-company SEBI starter cohort and the Government of India's answer to Lok Sabha Unstarred Question 533, answered 28-Feb-2000. The annexure is titled “Present Status of 142 Listed Companies Identified by SEBI as Vanishing Companies” and gives state/region, contemporaneous ROC comments and amounts reported in ₹ crore. Exact matches and spelling/abbreviation variants are distinguished; variants are not silently merged. This is a historical snapshot only, not current company status, verified CIN/ISIN, exchange admission, delisting outcome or shareholder entitlement.

Primary source: https://eparlib.sansad.in/bitstream/123456789/446102/1/6391.pdf


## Lok Sabha 2000 not-traceable 24-company crosswalk

File: `lok-sabha-2000-not-traceable-24-crosswalk.csv`

This crosswalk captures 13 names or explicitly marked name variants from the 70-company SEBI cohort that also appear in the 27-Jul-2000 Lok Sabha answer to Question 71. The answer states that the Department of Company Affairs identified 24 companies as not traceable, prosecutions and police complaints had been made, and directions had been issued to file winding-up petitions under sections 433/439 of the Companies Act, 1956. The table includes only the 13 overlapping cohort names; it does not imply all 24 were in the SEBI 70-company cohort. Historical not-traceable status is not proof of a current winding-up order, liquidation, successor identity, or shareholder entitlement.

Primary source: https://eparlib.sansad.in/bitstream/123456789/759370/1/lsd_13_04_27-07-2000.pdf#page=37


## Annual-report retrieval and IEPF access boundary — operational update

Annual-report workqueue: 350 issuer-period rows for FY2021-22 to FY2025-26; live-register recount on 17-Dec-2026 shows 14 reviewed rows (Charms Industries: five FYs; Front Line Financial Services: three FYs; Interactive Financial Services: five FYs; Gujarat Winding Systems: one FY), 5 access-restricted and 331 not yet checked (336 not reviewed). The restricted rows are not reviews. The official NSE Annual Reports filing page supports searching by company name or symbol and lists submitted annual reports; SEBI's 7-May-2010 circular directs stock exchanges to make reports from FY2009-10 onwards available on their websites. MCA's XBRL portal provides financial statements from FY2014-15 onwards but is not a substitute for reviewing the full annual report, auditor/director sections, dividend, IEPF and suspense-account disclosures. Sources: https://www.nseindia.in/companies-listing/corporate-filings-annual-reports ; https://www.sebi.gov.in/sebi_data/attachdocs/1288155184679.pdf ; https://www.mca.gov.in/content/mca/global/en/xbrl/mca-xbrl-filings.html

IEPF workqueue: 150 rows (75 issuer entries × IEPF-2 and IEPF-4, including five supplemental issuer entries). No issuer-specific original MCA filing history has been verified in this queue. MCA's dataset access framework classifies the underlying IEPF-2 and IEPF-4 datasets as restricted (CAT-3); this is a dataset-level access boundary, not an issuer-by-issuer finding that a form was or was not filed. Lawful next routes are issuer/RTA annual reports and dated public aggregate disclosures, or authorised MCA/IEPFA access. Never infer no filing from an empty public search, and never ingest investor-wise personal data.


## Identity evidence register checkpoint

The identity evidence register currently contains 62 rows, including 13 new parliamentary cross-reference records for the 27-Jul-2000 DCA not-traceable list. Evidence rows are not verified legal identities: candidate CINs, exchange admission, ISIN continuity and legal successor relationships remain separate checks. The register deliberately preserves unresolved spelling/name variants.


## Issuer identity progress — 13 December 2026

VFS-0001 ACME SPINNERS legal identity has been corroborated against an MCA-hosted CIN/name list (L01711KA1992PLC013218), the 2003 Lok Sabha committee report and the 1999 SEBI notice. This does not verify historical BSE admission, scrip code, ISIN or delisting. See the issuer verification register for evidence links and unresolved checks.


## Special historical restructuring case dossiers

- [Radico Khaitan / Rampur Fertilizers / Khaitan Soya — three-company restructuring case](radico-khaitan-three-company-restructuring-case.md). Documents the 1997 62:16:22 allocation, the residual Radico reverse merger, Maheshwari Drinks → Rampur Fertilizers, Khaitan Soya → KCFL merger ratio, later splits, current ISIN/RTA routes, aggregate IEPF disclosures and unresolved CIN/holder-level evidence. This is a special historical case dossier, not an addition to the SEBI 70-company cohort or the issuer-register row count.


### Radico three-company case — entity-match audit (15 December 2026)

The 1997 BSE-hosted Radico annual report directly confirms the 62:16:22 shareholder allotment per 100 original shares. The KCFL 2000–01 and 2001–02 annual reports confirm the Khaitan Soya → KCFL 4:11 conversion, 1,835,756 KCFL shares issued, court order and subsequent certificate-exchange instructions. KCFL's official history and contemporaneous 2002 shareholder reporting corroborate the Swaran Dhara → Khaitan Soya company-name/business bridge. Two different secondary CIN records remain unresolved; neither is marked as the conclusively identified KCFL merger party. See the case dossier for the evidence hierarchy and exact outstanding primary documents.


## Free-first claim assistance

- [Open Claim Assistance & Correspondence Builder](../../claim-assistance.html) — draft issuer/RTA, IEPF, suspense, duplicate-certificate, transmission, DP and grievance correspondence; prepare a physical dispatch cover sheet and track follow-ups.
- VARTA's core self-service workflow is intended to remain free and does not charge a percentage of recovered assets. Optional professional help is only for genuinely complex cases, with transparent written scope and fee terms; no guaranteed recovery or hidden referral commission.
- [Read the free-first support and professional-assistance policy](forgotten-shareholders-product-blueprint.md#free-first-claim-support-and-optional-professional-assistance).

## Investor entitlement reconstruction

- [Open the browser-local Investor Entitlement Reconstruction worksheet](../../investor-entitlement-checker.html) — enter an original holding, source-backed corporate-action branches and dated dividend evidence; calculate eligible successor quantities; export a case report.
- [Read the end-to-end case-engine specification](forgotten-shareholders-product-blueprint.md#investor-entitlement-reconstruction--end-to-end-case-engine-specification).
- This is an initial manual reconstruction worksheet, not a national auto-matching database or live RTA/depository/IEPF lookup. Current registered holdings, actual allotments and unpaid/IEPF status require official confirmation.

## Issuer and RTA contact verification directory — 15-Dec-2026

- Public workqueue: `issuer-rta-contact-directory.csv` — one row for each of the 70 issuer names in the 14-Sep-1999 SEBI public-notice cohort.
- Current checkpoint: 1 issuer/RTA contact record is verified from the issuer's own website (Charms Industries Limited / Bigshare Services); 1 record is held as a conflict/contact lead (Frontline Financial Services / Linkintime) pending reconciliation of conflicting issuer security-code information; 68 rows remain pending.
- A pending row means VARTA has not verified a current recipient. It does not mean no RTA exists, the company is dissolved, no shares remain or no claim is possible.
- The CSV separates the historical notice name from current issuer name, CIN, RTA, contact details, source URLs, checked date, verification status and limitations. Empty contact fields are intentionally blank.
- The interactive page `recipient-verification.html` loads and filters this public CSV. User-added records remain local to the browser and are not uploaded.
- Methodology and evidence rules: `issuer-rta-contact-directory-methodology.md`.
- Regulatory reference: SEBI's January 2026 Investor Service Requests FAQ says RTA addresses can be checked through SEBI's registered RTA list, BSE/NSE issuer pages and issuer websites. SEBI's 2025 Master Circular also requires RTAs to publish complete contact details on their websites and listed-company/exchange websites. Always re-check immediately before dispatch.
- This is a first cohort workqueue, not a complete national RTA directory. Do not send original certificates to an address unless the exact issuer/security mandate, current address and document requirement have been re-verified.


## Exchange delisting evidence register — 16 December 2026

The issuer-level event register is available at:
- `delisting-evidence-register.csv` — 153 notice-level event records across BSE, NSE, Calcutta Stock Exchange and Delhi Stock Exchange.
- `nse-delisting-committee-order-index.csv` — 30 NSE issuer-order index entries, six of which now have operative issuer-specific order/circular/final-notice evidence linked.
- `bse-2017-delisting-55.csv` — 55 BSE delisting events effective 23-Aug-2017.
- `bse-2023-compulsory-delisting-73.csv` — 73 BSE compulsory delisting notice rows effective 23-Nov-2023.
- `bse-delisting-status-corrections.csv` — later BSE status corrections, including five 2018 delisting rescissions and two 2026 compulsory delisting rows.

The 153 event records include 55 BSE 2017 rows, 73 BSE 2023 rows (one Naisargik Agritech row is represented once in the main register), five BSE 2018 rescission/status corrections, two BSE 2026 delisting events and other issuer-specific BSE/NSE/CSE/DSE events. A record proves only the event and fields supported by its cited exchange notice. It does not establish CIN/ISIN continuity, current legal status, liquidation, exit-offer payment to an individual, shareholder ownership or IEPF transfer.

Six issuer-specific NSE delistings are now shown as a sample on the public page: Poddar Housing, Varanium Cloud, Penta Gold, S.S. Infrastructure, Jindal Cotex and Soni Soya. Published fair values are exchange/valuer values only, not proof of payment. The direct NSE CML63287 PDF for Soni Soya's later Dissemination Board move was not independently retrieved; the public dataset explicitly labels that detail as a secondary lead.

Current national coverage remains incomplete. The MCA OGD company-master import has not succeeded; the 70-name identity cohort is not fully reconciled; 335 annual-report issuer-periods remain unchecked; and all 150 issuer/form IEPF filing checks remain unverified as original MCA filing receipts. Do not describe the project as a complete national issuer database.


## IEPF-2 public-search clarification — 17 December 2026

The Supreme Court's judgment in *Sucheta Dalal v. Union of India & Ors.*, W.P. (C) 185/2022, 2026 INSC 1282, records at paragraph 14 (PDF page 12) that MCA21 provides a publicly accessible search facility for company-filed IEPF-2 information, including unclaimed/unpaid amounts and nodal-officer details. The MCA CDM data framework separately classifies the underlying IEPF-2 and IEPF-4 datasets as CAT-3; do not conflate this backend dataset classification with the existence of a public IEPF-2 search service. The 75 IEPF-2 issuer-entry checks remain open and must be performed issuer-by-issuer after identity/CIN verification. IEPF-4 investor-wise records remain restricted and must not be ingested. See [the evidence and operational protocol](iepf-2-public-search-update-2026-12-17.md). Primary judgment: https://api.sci.gov.in/supremecourt/2022/6954/6954_2022_2_1501_76485_Judgement_27-Nov-2026.pdf#page=12.


Live-register correction (17-Dec-2026): 13/350 annual reports are marked reviewed; 5 are access-restricted; 332 remain not yet checked. The 150-row IEPF-2/IEPF-4 original filing queue remains entirely unverified (75 rows per form). See `research-completion-audit-2026-12-17.md` for the reconciled counts and evidence boundary.


## Supplemental listed-issuer evidence — 20 December 2026

VFS-0125 to VFS-0138 are supplemental current listed-issuer records added from FY2024-25/FY2025-26 exchange-filed annual reports. They are **not additions to the historical SEBI/vanishing-company starter cohort** and must not be counted as such. Their CIN/legal-name evidence is recorded in the issuer verification and identity registers; their IEPF entries are aggregate issuer disclosures or research-workqueue rows only. Original MCA IEPF-2/IEPF-4 receipts have not been captured for these issuers, and no investor-wise data is stored. The Cohance/Suven former-name link is source-backed but old ISIN continuity remains unverified.


Historical name matching is now source-backed for ACC (The Associated Cement Companies Limited → ACC Limited, 2006; exact day not captured), Birla Corporation (three recorded legal-name transitions from The Birla Jute Manufacturing Company Limited through Birla Jute & Industries Limited and Birla Corp Limited), and Infosys (Infosys Consultants Private Limited → Infosys Technologies Private Limited → Infosys Technologies Limited → Infosys Limited). See `issuer-alias-evidence-register.csv` and `company-name-successor-events.csv`. These records establish legal-name chronology only; no old/new ISIN continuity or physical-certificate conversion is inferred.


VFS-0137 adds Tribhovandas Bhimji Zaveri Limited (TBZ) with a primary issuer IEPF pre-transfer notice and current official resource page. VFS-0138 adds Akme Fintrade (India) Limited from primary NSE filings. Akme's current CIN is recorded as L67120RJ1996PLC011509, while a third-party LEI record uses U67120RJ1996PLC011509 and a similar-name profile uses L65910GJ1995PLC026064; these identifiers remain explicitly unresolved and are not merged without MCA evidence. The Akme notice contains holder-level rows; VARTA stores only the aggregate count and amount, never names, folios, addresses, DP IDs, bank details or signatures.
