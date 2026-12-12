# 490-review completion protocol — 70-issuer cohort

Checked: 12 December 2026

## Scope
- 350 annual-report reviews: 70 issuers × FY2021-22 through FY2025-26.
- 140 IEPF form checks: 70 issuers × IEPF-2 and IEPF-4.

## Evidence access findings
1. MCA's official IEPF service identifies IEPF-2 as the statement of unclaimed/unpaid amounts and IEPF-4 as the statement of shares transferred and related unclaimed/unpaid dividend information. The forms moved to MCA V3 from 15 July 2024.
2. MCA Corporate Data Management's November 2026 data-framework workbook classifies the Corporate Entity and Compliance Master (IEPF-2) and Share Transaction Details (IEPF-4) as Restricted Access (CAT-3). IEPF-4 includes investor-wise records and personal identifiers. Therefore, an open-data API lookup cannot establish issuer-by-issuer IEPF-2/4 filing status or investor entitlement.
3. MCA's official public-document instructions say company annual returns and balance sheets can be searched by company name/CIN, but viewing documents requires login and payment. Thus an open OGD company-master result is not an annual-report filing register and does not substitute for report retrieval/review.
4. SEBI's investor FAQ points users to BSE/NSE corporate filings and issuer websites for annual reports, dividend and RTA details. These routes can be searched where a verified exchange identity exists.

## Classification rules
- Reviewed — official annual report: the actual issuer/exchange-hosted report was opened and relevant sections reviewed.
- Official report located — review pending: document link is verified but contents have not been reviewed.
- Issuer disclosure recorded: a specific statement in an actual report was captured; this does not prove MCA form filing status.
- MCA filing-history verified: only use after a specific official MCA filing record/result is captured for the issuer, form and period.
- Restricted / login or paid access required: a portal-access limitation was confirmed; this is not a negative filing result.
- Not yet checked: no adequate issuer-specific source check has been completed.
- Never convert an unlocated document, missing search result, company status, or statement that IEPF provisions are not applicable into a claim that no filing or no shareholder entitlement exists.

## Current cohort progress snapshot
- VFS-0032 Interactive Financial Services: FY2021-22 to FY2024-25 reports reviewed/recorded; FY2025-26 report link noted but full review pending. Its annual reports state IEPF provisions were not applicable for the periods reviewed; original MCA IEPF-2/4 filing-history status remains unverified.
- All other annual-report and IEPF queue rows remain unverified unless separately evidenced in the issuer registers.
- This protocol is not a claim that the 490 issuer-period/form checks are complete.

## Official sources
- MCA IEPF services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
- MCA IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
- MCA IEPF V3 forms FAQ: https://www.mca.gov.in/Ministry/pdf/V3-IEPF-Forms-FAQs.pdf
- MCA data framework workbook: https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf
- MCA public document help: https://www.mca.gov.in/MCA21/dca/WebHelp/Help_MCA21_English.pdf
- SEBI investor FAQ: https://www.sebi.gov.in/sebi_data/faqfiles/jan-2026/1767611333081.pdf

## What is required to finish
- For each annual-report row: verify legal entity and exchange identity, retrieve actual FY report (issuer/exchange or MCA public documents), inspect directors' report, auditor report, financial statements, dividend and IEPF sections, record filing date and URL.
- For each IEPF-2/4 row: retrieve issuer-specific filing record from MCA V3/IEPFA access route or issuer's dated public disclosure. Record form number, CIN, financial year, SRN/filing date and aggregate values only. Do not ingest investor-wise personal data.
- Where MCA access is restricted, record that exact limitation and request the issuer/RTA's public aggregate disclosure; do not mark not filed.
