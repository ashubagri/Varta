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
- VFS-0032 Interactive Financial Services: FY2021-22 through FY2025-26 annual reports reviewed. The FY2025-26 report is the issuer-hosted 102-page report at https://www.ifinservices.in/wp-content/uploads/2026/09/annual-report-25-26.pdf. Relevant disclosures include IEPF provisions stated as not applicable for FY2025-26, zero shares in the IEPF shareholding category as at 31-Mar-2026, no dividend recommended for FY2025-26, and RTA identification. These are annual-report disclosures only; original MCA IEPF-2/4 filing-history status remains unverified.
- The 350-row annual-report workqueue therefore has 5 reviewed rows (one issuer × five years) and 345 not yet reviewed.
- The 140-row IEPF-2/IEPF-4 workqueue has no issuer-specific original MCA filing history verified. The IFSL annual-report disclosures are separately recorded and must not be misrepresented as proof of MCA filing status.
- Other issuer identity, security-history, delisting, RTA and public-disclosure evidence is held in the dedicated registers; a populated lead is not automatically a verified identity or shareholder entitlement.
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


## Claimant-facing guidance — official route
- IEPF-5 is the claimant's online form for claiming unpaid amounts and shares. MCA's current V3 claimant FAQ describes registration/login, filing, SRN generation, intimation to the company/bank, dispatch of required documents to the company's nodal officer and status tracking. The FAQ states there is no fee for IEPF-5.
- A legal heir must first complete the issuer/RTA transmission and entitlement documentation applicable to the case; requirements depend on the facts and current rules. Do not promise a refund or quote obsolete thresholds.
- Official current claimant FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website/iepf-5-Claimant.html
- Official IEPF-5 instruction kit: https://www.iepf.gov.in/content/dam/iepf/pdf/iepf-forms/Instruction-Kit-Form-No-IEPF-5-20240718.pdf
- Official SEBI FAQ explains that securities in an unclaimed suspense account are claimed from the listed company/RTA in demat mode; securities or money already transferred to IEPF are claimed through IEPFA, not SEBI SCORES: https://www.sebi.gov.in/sebi_data/faqfiles/sep-2024/1727418250017.pdf
