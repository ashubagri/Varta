# MCA public-document retrieval route for IEPF filings — 23 December 2026

## Finding

The earlier conclusion that original issuer-specific IEPF-2/IEPF-4 receipts were not captured remains correct, but the next retrieval path is now more specific.

MCA's current V3 company-services FAQ states that company/LLP public documents, including company-filed forms from the beginning to date, can be viewed and downloaded through the Public Search / View Public Documents (VPD/GCC) service. This means original filed IEPF forms should be searched issuer-by-issuer in the company public-document index before the record is left as “not verified”.

MCA's older MCA21 online-help guide states that users can search a company and view the list of available public documents before login, while placing a request to view/download the actual document and paying the applicable fee requires login. Because this is an older V2 workflow guide, its fee/login details must not be assumed unchanged in V3; the current V3 workflow needs live verification.

## Form identity and filing workflow

- MCA's IEPF FAQ identifies IEPF-2 as the annual statement of unclaimed/unpaid amounts and nodal-officer details.
- The IEPF-2 instruction kit says the company/business user logs into MCA V3, submits the webform, receives an SRN, uploads the digitally signed PDF and investor-wise attachment, pays applicable fees, and receives an acknowledgement.
- MCA's official IEPF-4 form identifies it as the statement of shares transferred and information on shares/unclaimed or unpaid dividend not transferred to IEPF. It includes company CIN, purpose, aggregate shares/nominal value, financial year, and office-use SRN/filing-date fields. It also specifies an investor-wise Excel attachment. Do not retrieve, publish or copy investor-wise attachments into VARTA.
- MCA's general V3 filing FAQ says an SRN is generated upon submission and can be used for future correspondence. That filing workflow describes the filer-side receipt; it does not prove that any particular issuer filed a form.

## Sources

1. MCA V3 FAQ — company-filed forms can be viewed/downloaded under VPD/GCC: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/company-services/others.html
2. MCA V3 IEPF FAQ — form list and V3 filing changes: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
3. MCA IEPF related services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
4. MCA official IEPF-4 form: https://www.mca.gov.in/bin/ebook/dms/getdocument?actionType=open&doc=MTMzNTI%3D&docCategory=Forms
5. IEPFA/MCA IEPF-2 instruction kit (18-Jul-2024): https://www.iepf.gov.in/content/dam/iepf/pdf/iepf-forms/Instruction-Kit-Form-No-IEPF-2-20240718.pdf
6. MCA general e-filing steps and SRN generation: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/e-filing2/steps-for-e-filing.html
7. MCA21 online-help (older V2 workflow), public document search before login and paid view/download after login: https://www.mca.gov.in/MCA21/dca/WebHelp/Help_MCA21_English.pdf#page=35
8. MCA homepage notice that VPD V3 service was introduced and that V2 VPD remained available: https://www.mca.gov.in/content/mca/global/en/home.html

## VARTA retrieval protocol change

For every issuer/form row in `iepf-issuer-filing-index.csv`:

1. Confirm the legal entity and CIN first. Do not search by name alone where multiple similar entities exist.
2. Search the MCA V3 VPD/GCC public-document list by CIN and issuer name.
3. Filter/inspect available company-filed forms for IEPF-2 and IEPF-4; record exact document title, filing date, SRN, financial year and source URL where visible.
4. If the document list is visible but the actual document requires login/payment, record the list observation and the access barrier separately. Do not infer the filing contents.
5. If the form is retrieved, inspect the original company-level form and record aggregate fields only. Never ingest the investor-wise Excel attachment into VARTA.
6. Distinguish original MCA form, acknowledgement/receipt, issuer annual-report statement, public notice and nodal-officer directory result. They are different evidence classes.
7. If no entry is found, record the CIN, VPD query, retrieval date, document categories searched and any access limitation. “No entry visible in this search” is not a declaration that no filing exists.

## Current execution boundary

A live VPD search was not completed in this research pass. The current browser automation attempt could not start because the connected browser-research wallet was below zero. No login, payment, document retrieval or bypass was attempted. Accordingly, no issuer-specific original IEPF-2/IEPF-4 receipt is newly verified here.

**Conclusion:** VPD/GCC is now an explicit required retrieval route for the 164-row IEPF issuer filing index. The 164 filing statuses remain unchanged until each issuer's original company-filed form/receipt is actually observed and checked.
