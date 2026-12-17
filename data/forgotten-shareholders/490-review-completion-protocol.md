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
- VFS-0012 Charms Industries: FY2021-22 through FY2025-26 annual reports reviewed (five rows). The issuer reports no dividend recommended in each reviewed year; Section 125/IEPF provisions are described as not applicable in FY2021-22 to FY2024-25. The FY2025-26 searchable report text did not yield an IEPF reference; this is not proof of no filing or zero unclaimed shares. The reports identify Bigshare Services as RTA. Capital reduction from ₹10 to ₹1 was approved by NCLT on 26-Mar-2026 and registered by ROC on 21-Apr-2026; BSE approval for the new ₹1 shares is recorded as 14-Aug-2026. These are report disclosures and corporate-action evidence, not MCA filing-history proof.
- VFS-0032 Interactive Financial Services: FY2021-22 through FY2025-26 annual reports reviewed (five rows). Reports state IEPF provisions are not applicable; FY2025-26 reports zero shares in the IEPF shareholding category at 31-Mar-2026, no dividend recommended, BSE scrip 539692, ISIN INE064T01018 and Satellite Corporate Services as RTA. These are annual-report disclosures only; original MCA IEPF-2/4 filing-history status remains unverified.
- Reconciliation against the actual `issuer-year-coverage.csv` register: 10 of 350 annual-report rows are marked reviewed (five Charms Industries + five Interactive Financial Services); 340 remain `Not yet checked`. The prior five-reviewed/345-pending snapshot was stale.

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


## Official annual-report discovery routes (free public sources)
1. Search the issuer's legal name and known exchange symbol on the official NSE Annual Reports page: https://www.nseindia.in/companies-listing/corporate-filings-annual-reports . Save the exact PDF URL, broadcast date, financial year and exchange submission label before marking “Official report located”. The page itself says reports are based on company submissions.
2. Search the BSE corporate-announcement archive and issuer investor-relations archive using both exact SEBI notice name and any independently proven former name. Keep candidate name matches separate until CIN/ISIN continuity is established.
3. SEBI Circular 07-May-2010 directs exchanges to make annual reports from FY2009-10 onwards available on exchange websites: https://www.sebi.gov.in/sebi_data/attachdocs/1288155184679.pdf . This does not guarantee every delisted issuer's historical report remains accessible.
4. MCA XBRL financial statements are available FY2014-15 onwards: https://www.mca.gov.in/content/mca/global/en/xbrl/mca-xbrl-filings.html . Use only as a supplementary financial-statement source; it does not replace a complete annual report review.
5. For each located report, inspect and cite the actual PDF pages for directors' report, auditor's report, balance sheet/notes, dividend, IEPF, suspense account, RTA and auditor qualifications. Do not mark “reviewed” from a search snippet or metadata alone.

## IEPF-2 / IEPF-4 issuer-level boundary
The MCA data framework identifies the underlying IEPF-2 and IEPF-4 datasets as restricted (CAT-3). This is a dataset-level classification, not proof of any individual issuer's filing or non-filing. The 140-row cohort queue therefore remains issuer-specific “not verified” unless a dated issuer/RTA disclosure or authorised MCA/IEPFA record is captured. Public disclosures may support aggregate-only evidence; never store or expose investor-wise names, folios, PAN, addresses, DP IDs, bank details or signatures. Record access limitation separately from filing status.

## Repository delivery verification — 12 December 2026

The following GitHub Actions runs were checked against the current `main` commit `62a2b1109c10343a97a938a5d04ba9a7eb8f9cdd`:

- [VARTA site checks — run 49004499379](https://github.com/ashubagri/Varta/actions/runs/49004499379): **success**; HTML/local-link validation and mobile/tablet browser test job completed successfully.
- [GitLab mirror — run 49004499317](https://github.com/ashubagri/Varta/actions/runs/49004499317): **success**; repository mirror job completed successfully.
- [GitHub Pages deployment — run 49004497713](https://github.com/ashubagri/Varta/actions/runs/49004497713): **success**; build, deploy and status-report jobs completed successfully.

These results verify delivery of this commit only. They do not close the research workqueues: the 350-row annual-report queue still requires issuer-period review, and issuer-specific MCA IEPF-2/IEPF-4 filing history remains unverified where restricted access or original records are unavailable. A successful build or deployment is not evidence that research records are complete.


## Dated progress log — 13 December 2026

- Re-read the live `issuer-year-coverage.csv` register rather than relying on the earlier protocol snapshot. It contains 350 rows: 10 reviewed across VFS-0012 Charms Industries and VFS-0032 Interactive Financial Services; 340 remain `Not yet checked`.
- Confirmed all 140 IEPF-2/IEPF-4 workqueue rows remain without issuer-specific original MCA filing-history verification. Issuer annual-report disclosures are not substituted for MCA filing evidence.
- Confirmed the 70-row issuer verification register is present. Identity evidence rows and verified legal identities remain distinct; unresolved CIN/security links must not be promoted.
- Files updated in this run: this protocol, `data/forgotten-shareholders/README.md`, and `forgotten-shareholders-platform.html` to correct the stale annual-report completion count.
- Access limitation: MCA IEPF datasets are classified restricted access (CAT-3) in the cited framework; public open-data absence cannot establish issuer-specific filing or non-filing.
- No new annual report was newly reviewed in this run; this run reconciles and corrects published progress reporting. No new IEPF filing was independently verified.


## Additional issuer identity review — 13 December 2026

- VFS-0001 ACME SPINNERS: legal identity corroborated by the MCA-hosted company list, which records CIN L01711KA1992PLC013218 for ACME SPINNERS LIMITED. A 2003 Lok Sabha committee report independently records ACME SPINNERS LTD. and incorporation date 04-Jun-1992 in Karnataka; SEBI’s 14-Sep-1999 notice also records the exact issuer name and Bidar, Karnataka address.
- This resolves the legal-entity identity link for issuer-level research, but does not verify BSE scrip 514342, ISIN, exchange admission or the reported delisting date. The BSE/security trail remains secondary-lead-only until original exchange documents are captured.
- Updated `issuer-verification-register.csv` in commit `87f7a425d23c7e8fb230c686e906b1cc526b7d95`. Annual-report and IEPF workqueue counts are unchanged by this identity-only review.


## Update — 17 December 2026: public IEPF-2 search
The Supreme Court judgment *Sucheta Dalal v. Union of India & Ors.*, W.P. (C) 185/2022, 2026 INSC 1282, paragraph 14 (PDF page 12), records that MCA21 provides a publicly accessible search facility for company-filed IEPF-2 information, including unclaimed/unpaid amounts and nodal-officer details. Therefore, the CAT-3 classification of the underlying MCA dataset must not be read as meaning that IEPF-2 has no public search route. Work all 70 IEPF-2 rows through that public search service where the issuer identity gate is satisfied. Record exact query, CIN, date, result and access outcome. IEPF-4 investor-wise data remains restricted. This update does not itself verify any issuer filing. Full source and field protocol: [IEPF-2 public-search update](iepf-2-public-search-update-2026-12-17.md).


## Live-register recount correction — 17 December 2026

A fresh parse of the current default-branch `issuer-year-coverage.csv` corrects the older 10-reviewed/340-not-reviewed snapshot above. Current status is **14 reviewed**, **5 access-restricted**, and **331 not yet checked** (350 total). The reviewed issuers are Charms Industries Ltd. (five financial years), Front Line Financial Services Ltd. (three financial years), Interactive Financial Services Ltd. (five financial years), and Gujarat Winding Systems Ltd. (one financial year, FY2024-25; formerly Hi-Tech Winding Systems Ltd.). The restricted rows are not reviewed reports. The separate `iepf-issuer-filing-index.csv` contains 140 rows (70 IEPF-2 + 70 IEPF-4), all still “Not verified; no issuer-specific original filing captured”. This is a register recount only; it does not add annual-report reviews or original MCA filings. The older snapshot above is retained as historical context and is superseded by this correction.
