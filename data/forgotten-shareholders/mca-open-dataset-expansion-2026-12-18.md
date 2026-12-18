# MCA open-dataset expansion and IEPF claim-routing evidence — 18 December 2026

## Why this batch matters

The current MCA OGD importer resolves a 70-name SEBI 1999 starter cohort only. The official MCA Corporate Data Management (CDM) dataset framework dated 20-Nov-2026 identifies a materially broader set of open-access corporate datasets. This is a source-backed expansion plan, not an assertion that VARTA has already downloaded or ingested those datasets.

## Official MCA data framework findings

Source: MCA CDM, *Data Framework — Dataset Details and Access Classification*, PDF retrieved 18-Dec-2026:
https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf

| Framework row | Dataset | Approx. count shown | Access class | Relevance to VARTA | Current VARTA ingestion state |
|---:|---|---:|---|---|---|
| 18 | Company Master Dataset | 5,825,126 | Open Access (CAT-1) | CIN, exact company name, status, listed/unlisted flag, incorporation date, ROC, capital | Existing data.gov.in resource is only a 70-name resolver; national snapshot not yet imported |
| 20 | Name Reservation & Name Change Dataset | 3,047,988 | Open Access (CAT-1) | Former/current names linked by CIN and effective date; highest priority for legal identity graph | Not yet ingested; dataset access/export endpoint must be established |
| 21 | Registered Office & Address Movement Dataset | 1,931,154 | Open Access (CAT-1) | Corroborates jurisdiction/ROC changes and identity conflicts; keep addresses out of public investor records | Not yet ingested |
| 22 | Company Conversion / Status Change Dataset | 58,005 | Open Access (CAT-1) | Private/public and other statutory conversion events, effective dates | Not yet ingested |
| 23 | Share Capital Alteration Dataset | 12,872,454 | Open Access (CAT-1) | Capital increase/reduction, consolidation/subdivision, face value and class changes | Not yet ingested |
| 28 | Share Capital Reduction Dataset | 766,685 | Registered Access (CAT-2) | Potential capital-reduction wealth-chain evidence | Registered access; do not bypass |
| 29 | Buy-back of Securities Dataset | 605,724 | Registered Access (CAT-2) | Buyback event and post-buyback capital | Registered access; do not bypass |
| 33 | Annual Return / Corporate Profile Dataset | 10,161,036 | Restricted Access (CAT-3) | Not a public bulk source under this framework | Not available for VARTA bulk ingestion |
| 34 | Financial Statements Dataset | 10,175,413 | Registered Access (CAT-2) | Annual financial statements, subject to registered access | Access entitlement and terms must be checked |
| 1 | Corporate Entity and Compliance Master (IEPF-2) | 57,874 | Restricted Access (CAT-3) | Not a bulk public filing dataset | Do not attempt restricted bulk access |
| 3 | Share Transaction Details (IEPF-4) | 24,397 | Restricted Access (CAT-3) | Investor-wise holder records, expressly sensitive | Prohibited from VARTA ingestion |

Counts above are the framework's approximate volumes, not issuer counts, annual report counts, filing counts or proof of downloadable records. The framework distinguishes access categories. The Company Master, name-change, office-movement, conversion and share-capital-alteration rows are explicitly CAT-1; do not infer that every other MCA form is open merely because the company master is open.

### Existing official OGD resource

- Catalogue: https://www.data.gov.in/catalog/company-master-data
- RoC-wise resource: https://www.data.gov.in/resource/registrars-companies-roc-wise-company-master-data
- API resource ID currently used by the importer: `4dbe5667-7b6b-41d7-82af-211562424d9a`
- Catalogue update displayed: 13-Oct-2026.
- Existing importer: `tools/import_ogd_company_master.py`; current workflow: `.github/workflows/ogd-company-master-sync.yml`.
- Latest committed status manifest inspected: `data/forgotten-shareholders/ogd-sync-status.json`, run 50185349921, successful 17-Dec-2026 23:41:34 UTC; 70 candidate rows, 0 rows processed in that run. This is a successful no-op on the starter cohort, not a national import.

The MCA CDM framework is a discovery catalogue for datasets and access classification. It does not itself provide a confirmed public API endpoint for each CAT-1 row. Before implementation, locate the corresponding official download/API endpoint, record schema and licensing/terms, then add a separately tested importer. Do not guess a resource ID or scrape a protected interface.

## Priority implementation sequence

1. **National company master snapshot** — acquire the official OGD export/API response lawfully; preserve original file, retrieval timestamp, dataset vintage, SHA-256, row count, field schema and pagination metadata. Normalize CIN as the stable company identifier; preserve raw names.
2. **Name-change graph** — acquire the CAT-1 name-change dataset and link events only on exact CIN. Store former name, approved name, effective date and source row. Same-name/different-CIN remains separate. Different-name/same-CIN is an alias/event, not a new legal issuer, unless primary records show a conversion/merger that changes the legal entity.
3. **Conversion/status graph** — ingest the CAT-1 conversion/status events separately from name changes. Never treat private/public conversion as a name change or as evidence of exchange listing.
4. **Capital event ledger** — use CAT-1 share-capital alteration records as leads; verify corporate actions and shareholder effects against issuer notices, exchange filings, operative schemes/orders and depository records. Registered-access capital reduction and buyback datasets stay outside the public pipeline unless VARTA obtains legitimate registered access.
5. **Exchange lifecycle** — independently reconcile BSE/NSE and regional exchange primary records. Distinguish admission/listing, trading suspension, revocation/restoration, compulsory/voluntary delisting and relisting/re-admission. An MCA company status or listed/unlisted flag is not an exchange order.
6. **Annual reports** — search issuer/exchange public archives by verified CIN/name/symbol/ISIN; inspect the actual report. MCA public-document portal access/payment restrictions must be logged per issuer-year. Do not count an unlocated report as a no-filing result.
7. **IEPF** — use the public MCA nodal-officer search only for exact identity-resolved issuer queries where the ordinary page permits. Capture only issuer-level public result metadata and the displayed caveat. Do not harvest bulk records or use investor-wise IEPF-4. The internal IEPF-2 and IEPF-4 datasets are CAT-3 in the 20-Nov-2026 framework.

## IEPF-2 public search and claim-routing boundaries

Official entry points:
- MCA IEPF services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
- MCA nodal/deputy nodal search: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html
- MCA IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
- IEPF-2 instruction kit (18-Jul-2024): https://www.iepf.gov.in/content/dam/iepf/pdf/iepf-forms/Instruction-Kit-Form-No-IEPF-2-20240718.pdf

The nodal search page says it is based on the latest IEPF-2 submitted by companies and warns that details are not for legal use and should be verified with the concerned company's nodal officer. An unsuccessful search, CAPTCHA, unavailable page or timeout is **not** evidence that no IEPF-2 was filed. The form's filing workflow and attachments are not a general bulk-download interface.

For individual claims, route according to the asset's verified present custodian:
- **Still with issuer / unpaid dividend not transferred:** contact the exact issuer's currently appointed RTA or company nodal officer using a dated issuer/exchange appointment disclosure; use issuer's own investor/unclaimed-dividend process.
- **Transferred to IEPF:** use the official IEPF-5 claim route and current MCA/IEPFA instructions; issuer/RTA verification remains part of the process. VARTA must not promise approval or infer a holder's entitlement.
- **Unknown custodian:** do not choose a route from a similar company name. First resolve legal issuer, security and dividend/share transfer evidence using issuer, exchange and depository primary records.

## Supreme Court judgment — legal context for claim guides

Official judgment: *Sucheta Dalal v. Union of India & Ors.*, W.P. (C) 185/2022, 2026 INSC 1282, judgment dated 27-Nov-2026:
https://api.sci.gov.in/supremecourt/2022/6954/6954_2022_2_1501_76485_Judgement_27-Nov-2026.pdf

Relevant passages:
- Paragraph 3.2(ii), printed page 3: IEPF is established under Companies Act section 125; specified unclaimed dividends and other sums are transferred, and shares liable under section 124(6) are credited to the IEPF Authority's demat account; refunds/restoration are governed by the 2016 Rules.
- Paragraphs 5–7, printed pages 6–7: transfer of unclaimed financial assets to statutory funds does not by itself extinguish rights of persons lawfully entitled; access should be fair and reasonably accessible while retaining safeguards against fraudulent or competing claims.
- Paragraphs 13–15, printed pages 11–12: the judgment records the Union/MCA/IEPFA affidavit's description of MCA21 public IEPF-2 search and an integrated IEPF portal introduced in August 2025.

Use this judgment as legal and process context, not as proof of any particular issuer filing, current portal functionality beyond the described affidavit, or individual entitlement. It does not replace the Companies Act, 2013, the IEPF Rules, current MCA instructions or issuer-specific evidence.

## Privacy and evidence controls

- Never ingest or publish investor names, folios, PAN/Aadhaar/passport, bank details, investor addresses, DP/client IDs, signatures, OTPs, credentials or investor-wise IEPF-4 data.
- Do not collect such information in public issues, CSVs, screenshots, logs or test fixtures.
- Keep issuer-level aggregate figures only where a public issuer/exchange/annual-report document explicitly discloses them.
- Every event row must preserve source title, exact URL, publication date, effective date, retrieval date, page/table/row, source hash when downloaded, identity key and evidence status.
- Allowed states: verified, partial, unresolved, conflicting, restricted/inaccessible, not checked. No negative filing conclusion from a failed lookup.

## Batch result and next actions

- New official dataset families identified for national-scale legal identity and capital-event expansion: 5 CAT-1 datasets (company master, name change, office movement, conversion/status, share-capital alteration).
- New issuer-specific rows ingested in this batch: 0. The framework catalogue does not supply the actual dataset payload or endpoint.
- New IEPF issuer search results: 0; no exact-name/CIN query was submitted during this source-framework review.
- Annual reports newly reviewed: 0.
- Security lifecycle or successor links newly verified: 0.
- Importer code changed: no; current scheduled run evidence does not show a failing importer. The next engineering task is to identify official CAT-1 resource endpoints and implement national ingestion without guessing resource IDs.
- Tests: source and schema assertions below are suitable for review; no code was changed and no repository test suite is claimed to have run for this documentation-only batch.

### Source provenance

| Source title | Date | URL | Relevant pages/rows | Retrieval |
|---|---|---|---|---|
| MCA CDM Data Framework — Dataset Details and Access Classification | 20-Nov-2026 | https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf | Table rows 1–6, 18, 20–23, 28–29, 33–34 | 18-Dec-2026 |
| Company Master Data, OGD catalogue | Catalogue displays update 13-Oct-2026 | https://www.data.gov.in/catalog/company-master-data | Catalogue metadata | 18-Dec-2026 |
| RoC-wise Company Master Data, OGD resource | Updated 13-Oct-2026 | https://www.data.gov.in/resource/registrars-companies-roc-wise-company-master-data | Resource metadata and fields | 18-Dec-2026 |
| Sucheta Dalal v Union of India, 2026 INSC 1282 | 27-Nov-2026 | https://api.sci.gov.in/supremecourt/2022/6954/6954_2022_2_1501_76485_Judgement_27-Nov-2026.pdf | Paras 3.2(ii), 5–7, 13–15 | 18-Dec-2026 |
| MCA nodal officer search | Current page retrieved 18-Dec-2026 | https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html | Search basis and disclaimer | 18-Dec-2026 |

No investor-level data was accessed or published.
