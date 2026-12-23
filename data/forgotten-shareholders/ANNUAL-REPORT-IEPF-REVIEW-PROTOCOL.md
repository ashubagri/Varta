# Annual-report and IEPF filing review protocol

**Scope:** The current issuer-year register contains 352 rows across 71 VFS IDs (the 70-name SEBI 1999 starter cohort plus one additional issuer-period lead; the grid is not rectangular). The current IEPF filing index contains 164 rows across 82 VFS IDs (82 IEPF-2 and 82 IEPF-4 rows). These are research workqueues, not verified filing counts.

**Purpose:** Record evidence, not infer filing status from a search failure. A row is not complete until the required source checks and identity controls are documented.

## 1. Identity gate (mandatory before issuer-level conclusions)

For each VFS ID, establish the legal entity using:
- MCA Company Master Data: https://www.data.gov.in/catalog/company-master-data
- MCA Company Master Details (interactive search; CAPTCHA may apply): https://www.mcacdm.nic.in/company-master-details.php
- MCA public-document service: https://www.mca.gov.in/content/mca/global/en/mca/master-data/company-master-details.html

Record the exact legal name, CIN, incorporation date, ROC, company status, listing status, source date, and any name-change/merger evidence. A similar name, private-company suffix, or matching business description is not sufficient. Do not merge two names without CIN continuity or primary name-change evidence.

## 2. Annual-report review — each issuer × FY2021-22 to FY2025-26

For each of the 350 rows:
1. Confirm the issuer's legal identity and status for the relevant period.
2. Search the exchange issuer page and corporate-filings annual-report records where a historical/current listing is established:
   - NSE corporate filings: https://www.nseindia.com/companies-listing/corporate-filings-annual-reports
   - BSE corporate announcements/filings: https://www.bseindia.com/corporates/ann.html
3. Search MCA V3 View Public Documents / VPD-GCC by verified CIN for AOC-4/AOC-4 XBRL and attached financial statements. MCA's current V3 company-services FAQ states that company-filed public forms from the beginning to date can be viewed/downloaded through VPD/GCC. Record exact document title, filing date, SRN and retrieval outcome. Older MCA21 help describes pre-login search of the document list but login/payment to request the document; verify the current V3 access flow rather than assuming the older process is unchanged. If login/payment is required, record the barrier and do not claim that no filing exists.
   - MCA portal: https://www.mca.gov.in/
   - MCA annual filing FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/annual-filing.html
4. Record the exact FY, filing form, filing date/SRN where visible, document title, source URL, and whether the document itself was opened and reviewed.
5. If no document is located, use **No record located in sources searched** only after recording each source, query/identifier, date and access outcome. This is not equivalent to **No filing exists**.
6. If the entity was dissolved, struck off, merged, liquidated or otherwise not operating in the FY, record the primary order/date and classify the annual report as **Not applicable — legal status evidenced**, not missing.

## 3. IEPF-2 and IEPF-4 — each issuer × form type

For each of the 140 rows:
1. Confirm CIN and legal-entity continuity first.
2. Search both MCA IEPF services and MCA V3 View Public Documents / VPD-GCC by verified CIN: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html and https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/company-services/others.html. The V3 FAQ says company-filed public forms can be viewed/downloaded under VPD/GCC. Record the exact IEPF-2/IEPF-4 form title, filing date, SRN, financial year and access outcome. Do not assume the V2 login/payment process is unchanged in V3; verify the current access flow.
3. Check the issuer's annual reports, investor notices, unclaimed-dividend pages, suspense-account notices and nodal-officer disclosures.
4. IEPF-2 is the statement of unclaimed/unpaid amounts and nodal-officer details. IEPF-4 is the statement of shares transferred and information on shares and unclaimed/unpaid dividend not transferred to IEPF. Use the MCA form definitions and V3 filing guidance: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
5. Record filing period, filing date/SRN if public, issuer disclosure period, aggregate amount and share count only when explicitly stated, source URL, and evidence class.
6. Do not copy investor-wise personal data from IEPF attachments into VARTA. Do not infer an individual's entitlement from aggregate disclosures.
7. Where MCA filing details are not publicly exposed without an authenticated company account, record **Portal access required — filing not independently verified**. Do not mark **Not filed**.

## 4. Controlled status vocabulary

Use only the following evidence statuses (with a note and source):
- **Verified filing — original/official document reviewed**
- **Verified issuer disclosure — annual report/issuer notice reviewed**
- **No record located — source-by-source search logged**
- **Not applicable — legal status evidenced**
- **Portal access required — filing not independently verified**
- **Identity unresolved — do not attribute filing**
- **Source unavailable — retry required**

Never convert an empty search result, missing exchange page, expired URL, or unresolved name into a negative legal conclusion.

## 5. Minimum evidence fields

Every completed review must carry: VFS ID, exact legal name, CIN, financial year or form type, review date, source name, exact source URL, document title/form, filing date or SRN if available, reviewer outcome, evidence class, and a concise explanation. Preserve conflicting identifiers as conflicts until a primary source resolves them.

## 6. Current limitations

- The OGD Company Master Data API is an identity-candidate source, not a searchable archive of all historic annual reports or IEPF-2/4 filings.
- MCA V3 VPD/GCC is the required public-document search route for original IEPF-2/IEPF-4 and AOC-4 forms. Older MCA21 help describes a pre-login document-list search and login/payment for document retrieval; confirm current V3 access and record any barrier. IEPF V3 forms are web-based and their investor-wise attachments contain personal data that must not be copied into VARTA.
- The 1999 SEBI public notice is a research lead, not proof that every named entity was listed on BSE, remains active, or has an outstanding shareholder claim.
- The current 352 annual-report workqueue rows and 164 IEPF form rows must remain unverified until source-level evidence above is recorded.
