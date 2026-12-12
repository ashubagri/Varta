# Annual-report and IEPF filing review protocol

**Scope:** 70 historic issuer leads × five financial years (350 annual-report review rows), plus 70 issuer leads × two form types (140 IEPF-2/IEPF-4 review rows).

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
3. Search MCA public documents by CIN for AOC-4/AOC-4 XBRL and attached financial statements. MCA public-document access may require login and a fee; record that limitation rather than claiming a no-filing result.
   - MCA portal: https://www.mca.gov.in/
   - MCA annual filing FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/annual-filing.html
4. Record the exact FY, filing form, filing date/SRN where visible, document title, source URL, and whether the document itself was opened and reviewed.
5. If no document is located, use **No record located in sources searched** only after recording each source, query/identifier, date and access outcome. This is not equivalent to **No filing exists**.
6. If the entity was dissolved, struck off, merged, liquidated or otherwise not operating in the FY, record the primary order/date and classify the annual report as **Not applicable — legal status evidenced**, not missing.

## 3. IEPF-2 and IEPF-4 — each issuer × form type

For each of the 140 rows:
1. Confirm CIN and legal-entity continuity first.
2. Search MCA IEPF services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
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
- MCA's public-document workflow may require login/payment; IEPF V3 filings are web-based and some attachments are not public investor-level datasets.
- The 1999 SEBI public notice is a research lead, not proof that every named entity was listed on BSE, remains active, or has an outstanding shareholder claim.
- Therefore the 350 and 140 workqueue rows must remain unverified until the source-level evidence above is recorded.
