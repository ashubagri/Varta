# Stage 1 source-access audit — 16 December 2026

## MCA Company Master: official route assessment

Retrieval date: 2026-12-16.

### Official OGD resource
- Catalogue: https://data.gov.in/catalog/company-master-data
- Resource: https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data
- Contributor: Ministry of Corporate Affairs.
- Resource page reports publication 24-Apr-2024 and page/catalogue update 13-Oct-2026.
- The resource page explicitly states: "The data upto 3rd November 2023."
- Fields exposed include CIN, CompanyName and ROC-related company-master fields.
- The resource is described as monthly and open on the public catalogue.
- Search result identifies one API-enabled resource; prior repository workflow has a configured OGD key but direct api.data.gov.in HTTPS connections timed out from the GitHub-hosted Windows runner.

### MCA CDM export route
- URL: https://mcacdm.nic.in/company-master-details
- The public page exposes company-state and industrial-classification filters, a CAPTCHA input and an Export Data control.
- The Data Framework linked by MCA is https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf.
- The framework identifies Company Master Data as an open-access category; however, the interactive export page still presents CAPTCHA. No CAPTCHA was solved, bypassed or automated.
- No raw company-master export was obtained in this audit.

### Evidence and batch accounting
- Raw-file SHA-256: not applicable; no file downloaded.
- Imported raw rows: 0.
- Coverage period of available OGD snapshot: through 03-Nov-2023 (as stated by resource page).
- Duplicate check: not run; no raw rows.
- CIN/name identity reconciliation: not run; no raw rows.
- Unresolved: obtaining a lawful downloadable file or a successful documented OGD API response; validating the exact export schema; calculating raw hash, row count, duplicate counts and CIN reconciliation.
- Do not use the 13-Oct-2026 page update as the data vintage. The stated underlying data cutoff is 03-Nov-2023.
- Do not describe the OGD snapshot as current national status or as complete historical listed-company coverage.

## NSE official indexes — fresh discovery
- Delisting Committee index: https://www.nseindia.com/static/list/orders-of-delisting
- Compulsory Delisting Final Public Notices: https://www.nseindia.com/static/list/public-notice-compulsory-delisting
- The current search result for the orders index lists 09-Oct-2026 orders for SecUR Credentials Limited, Suumaya Industries Limited and Poddar Housing and Development Limited, plus older dated orders.
- The final-notice index lists the 45th Final Public Notice dated 07-Nov-2026 and says index updated 17-Nov-2026.
- Index entries are discovery leads only. Each operative PDF must be read and linked to an issuer/security identifier before an event is upgraded to verified.
- Existing VARTA evidence for SecUR and Suumaya remains exchange-event evidence; CIN, ISIN, current legal status, dissolution and IEPF transfer are separate unresolved checks.

## Evidence discipline
Statuses remain: verified, partial, unresolved, restricted/inaccessible, not checked. No absent listing or filing is treated as proof of non-existence. No investor-wise IEPF-4 data is collected or published. No raw hashes or issuer-level import totals are claimed without a downloaded source file.
