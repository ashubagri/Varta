# VARTA research update — IEPF-2 public search and access distinction

**Checked:** 17 December 2026  
**Scope:** Correct the distinction between MCA's internal dataset classification and the public search service for issuer-filed IEPF-2 information.

## Finding

The November 2026 MCA Corporate Data Management data framework classifies the underlying Corporate Entity and Compliance Master (IEPF-2) and Share Transaction Details (IEPF-4) datasets as Restricted Access (CAT-3). This classification must not be simplified into a claim that no IEPF-2 information is publicly searchable.

The Supreme Court of India's judgment in *Sucheta Dalal v. Union of India & Ors.*, W.P. (C) No. 185 of 2022, reported as **2026 INSC 1282**, records at paragraph 14 (PDF page 12) that MCA21 provides a publicly accessible search facility through which information furnished by companies in Form IEPF-2, including particulars of unclaimed/unpaid amounts and nodal officers, can be accessed. The judgment also records the integrated portal introduced in August 2025.

Primary judgment: https://api.sci.gov.in/supremecourt/2022/6954/6954_2022_2_1501_76485_Judgement_27-Nov-2026.pdf#page=12  
Official MCA IEPF services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html  
MCA data framework: https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf

## Operational interpretation for VARTA

1. **IEPF-2:** Use the public MCA search service as a lawful issuer-level discovery and verification route. For each cohort issuer, capture the exact company/CIN searched, result date, form/year or filing metadata shown, source URL or reproducible service path, and the aggregate issuer-level fields actually visible. If no result is returned, record the query, date and service outcome; do not infer that no filing exists.
2. **IEPF-4:** The underlying share-transaction dataset contains investor-wise personal identifiers and holdings and remains classified CAT-3 in the MCA framework. Do not bulk-ingest, scrape, republish or seek to expose investor-wise records. Use only lawful public issuer disclosures and authorised access routes.
3. **Annual reports:** The 350 issuer-year workqueue is a separate research stream. A public IEPF-2 search result does not mean the annual report has been retrieved or reviewed.
4. **Issuer identity:** Resolve the exact legal entity/CIN before attributing an IEPF-2 search result to a historical SEBI notice name. Preserve unresolved identities and similar-name conflicts.
5. **No negative inference:** A missing result, inaccessible interface, CAPTCHA, timeout or name mismatch is not proof of non-filing.

## Workqueue effect

The 140-row workqueue remains open. Its 70 IEPF-2 rows should now be worked through the public search service where the issuer identity gate is satisfied. Its 70 IEPF-4 rows remain limited to public aggregate issuer disclosures or authorised access; no investor-wise attachments are to be copied into VARTA. No issuer-specific IEPF filing is marked verified by this methodology update alone.

## Next evidence capture fields

For each IEPF-2 public search check, record: VARTA ID; exact legal name; verified CIN; query string/identifier; service URL; date/time checked; result count; form/year/filing date/SRN only if displayed; aggregate amount/share fields only if explicitly displayed; screenshot or official export reference where lawful; reviewer; and outcome (verified public result / no result in documented query / access or service failure / identity unresolved).

This update corrects the access interpretation and improves the next research step. It does **not** complete the 70 IEPF-2 searches, the 70 IEPF-4 checks, the 350 annual-report reviews or the national issuer import.

 
## Official MCA IEPF-2 public-search interface inspection — 17 December 2026

The official MCA IEPF-2-related public search page was opened and its rendered interface inspected:
https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html

The page labels its search as based on the latest IEPF-2 submitted by companies and displays company name/CIN plus nodal and deputy nodal officer details. Its own disclaimer says the search output cannot be used for legal purposes and should be verified through the concerned company's nodal officer. The rendered page includes a CAPTCHA. Accordingly, VARTA must use the page only for documented, individual issuer lookups; no CAPTCHA bypass, bulk scraping, or automated high-volume access is permitted. A result is a discovery/issuer-contact lead, not a substitute for an original filing receipt or legal confirmation. A no-result outcome must be recorded as a no-result from the dated query, not as “not filed”.

The interface inspection did not submit a company query and therefore verifies no issuer-specific IEPF-2 result. The 70 IEPF-2 rows remain open pending identity-gated individual searches.
