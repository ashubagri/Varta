# VARTA 39-Register Row URL-Provenance Gap Review

**Historical-listing source URL repair commit:** `a7f75c217c7bd8dd415920928241e54d39289912`  
**Issuer-verification field mapping correction commit:** `04378a730821f51854d13e07312f383c94fd010d`  
**Source snapshot:** main `28dd4cfd42024044f71437b6bbca292653bd181e`  
**Exact-head CI run after URL-field cleanup and semantic audit:** `51402559341`  
**Scope:** the automated register audit is offline and made no network requests. Separately, the eight CSE URLs listed below were manually opened and checked against official CSE database/profile pages and the 23 March 2023 notice on 2026-12-23. No systematic reachability check of all 2,619 URL references was performed.

## 1. Structural baseline

- 39 of 39 configured CSV files found.
- 2,465 source rows inspected.
- 39 exact-byte SHA-256 digests recorded.
- Zero header or row-width schema errors.
- 38 structural passes.
- One structural data-quality review: HLE-0061 in `historical-listing-evidence.csv` omits the trailing optional `last_reviewed` cell. The audit pads only its in-memory tuple; source bytes remain unchanged.
- Zero exact duplicate full rows and zero duplicate candidate-key groups after evidence-grain key refinement.

## 2. URL syntax and coverage metrics

| Measure | Result |
|---|---:|
| URL references parsed after verified CSE source repairs | 2,619 |
| Malformed URL authorities / embedded credentials | 0 |
| Non-HTTPS URL references | 0 |
| Non-empty URL-field cells containing no URL token | 0 |
| Rows in registers with URL columns but no URL value | 404 |

The 404 missing-URL rows are concentrated in:
- `issuer-rta-contact-directory.csv`: 68 of 71 rows have no URL value in its URL column. These may still contain contact details, but the evidence/source link for most entries is not recorded in that field.
- `issuer-year-coverage.csv`: 336 of 352 rows have no `document_url`. A coverage status or research note is not a substitute for a retrievable filing/document source.

These are coverage indicators, not proof that every row is expected to have a URL. They require review against the intended row grain and source policy.

## 3. Eight historical-listing URL cells repaired; three issuer-verification cells remain

The eight historical-listing records listed below were updated on the isolated research branch with exact official CSE links after checking the exchange pages and the 23 March 2023 delisting notice. The main branch was not changed. The records remain historical-listing evidence only; links do not prove legal identity, security continuity, shareholder ownership or entitlement.

| Record | Verified CSE evidence added | What it establishes / caveat |
|---|---|---|
| HLE-0007 — ABNER PHARMACEUTICALS LTD | CSE Rule 21(2)(b) notice, page 1, serial 3 / scrip 11160 | Notice lists the company for delisting; original admission/security-class and ISIN/RTA bridge remain open. |
| HLE-0022 — B C L TRANSPORT FINANCE LTD | CSE database page 220, scrip 029460 | CSE database shows Suspended, not delisted; this record must not be described as delisted. |
| HLE-0031 — BHARATPUR NUTRITIONAL PRODUCTS LTD | CSE database page 290, scrip 14025; CSE delisting notice page 1, serial 23 | Both CSE records show the issuer as de-listed. The MCA PDF URL remains unverified in this review. |
| HLE-0032 — BHUTTA PRINTING AND ALLIED INDUSTRIES LTD | CSE delisting notice page 1, serial 24 / scrip 12081 | Notice lists the company for delisting; direct company database/identity evidence remains open. |
| HLE-0041 — CHAIN IMPEX LTD | CSE database page 410; CSE profile page 400; notice page 2, serial 33 / scrip 13059 | CSE database and notice say De-listed, while the profile page reports Trading Suspended. Preserve the conflict; do not collapse status. |
| HLE-0042 — CHINAR EXPORTS LTD | CSE database page 420; CSE profile page 420; notice page 2, serial 34 / scrip 13179 | CSE database and notice say De-listed, while the profile page reports Trading Suspended. Preserve the conflict; do not collapse status. |
| HLE-0049 — DHAR INDUSTRIES LTD | CSE database page 520, scrip 14129; notice page 2, serial 41 | CSE database and notice both list the issuer as De-listed. |
| HLE-0050 — DIARUZA EXPORTS LTD | CSE database page 510, scrip 14036; notice page 2, serial 42 | CSE database and notice both list the issuer as De-listed. |

One populated URL-designated cell remains without a URL token in the issuer-verification register:

| Register | Record ID | Field |
|---|---|---|
| issuer-verification-register.csv | VFS-0116 | linked_verified_history_events (contains source URLs rather than event IDs) |

Three issuer-verification URL-field cleanups were made on the research branch after row-level review. VFS-0012 now places three directly reviewed official SEBI/BSE links in `primary_source_urls`, retains the MCA registration-list URL in `other_source_urls` as not independently retrieved, and preserves the legacy literal `2` in `source_assessment`. VFS-0045's explanatory prose was moved from `other_source_urls` into `source_assessment`; its official OGD catalogue link remains in `primary_source_urls`. VFS-0116's explanatory prose was moved from `other_source_urls` into `source_assessment`; its URL list in `linked_verified_history_events` was retained and flagged because the field may be intended for event IDs rather than source links.

## 4. Interpretation and next steps

1. Resolve the VFS-0116 semantic field-mapping issue after review; do not rearrange URL values between `linked_verified_history_events`, `primary_source_urls` and `other_source_urls` without source-by-source adjudication.
2. Review the 68 RTA contact-directory rows with no URL metadata. A contact email/phone alone does not establish that the contact is current or official.
3. Review the 336 issuer-year coverage rows with no document URL. Record whether the filing was not found, not applicable, not yet checked, or available from a verified source; do not infer non-filing from an empty link.
4. Add register-specific URL expectations and freshness policies. Not every URL-bearing field should have the same policy.
5. Later run a controlled retrieval/availability check against official publishers only, with retrieval date, response status, final URL, source hash and page evidence. No such reachability check is part of this audit.

**Boundary:** URL syntax is not publisher authority, reachability, freshness, document authenticity, completeness, issuer identity, ownership or entitlement. No investor-level data is involved.


## 5. Remaining field-mapping observations

| Record | Observed issue | Safe next action |
|---|---|---|
| VFS-0012 | Corrected: three directly reviewed SEBI/BSE URLs in `primary_source_urls`; MCA link retained as not independently retrieved; legacy `2` preserved in `source_assessment` | Keep the MCA URL's retrieval status explicit; do not infer a complete source list. |
| VFS-0045 | Corrected: explanatory prose moved to `source_assessment`; OGD catalogue URL remains in `primary_source_urls` | Future contact/listing evidence still requires issuer history and historic exchange proof. |
| VFS-0116 | Explanatory prose moved to `source_assessment`; `linked_verified_history_events` still contains a list of source URLs | Human semantic review needed to determine whether this field stores event IDs or source links; do not change the current values until the field contract is approved. |



## 6. Verified official CSE source links used for the eight repairs

- CSE delisting notice dated 23 March 2023, Ref. CSE/LD/15801/2023: https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf
- CSE company database page 220 (B C L Transport Finance): https://www.cse-india.com/listi/database/220
- CSE company database page 290 (Bharatpur Nutritional Products): https://www.cse-india.com/listi/database/290
- CSE company database page 410 (Chain Impex): https://www.cse-india.com/listi/database/410
- CSE company profile page 400 (Chain Impex): https://www.cse-india.com/listi/company/400
- CSE company database page 420 (Chinar Exports): https://www.cse-india.com/listi/database/420
- CSE company profile page 420 (Chinar Exports): https://www.cse-india.com/listi/company/420
- CSE company database page 520 (Dhar Industries): https://www.cse-india.com/listi/database/520
- CSE company database page 510 (Diaruza Exports): https://www.cse-india.com/listi/database/510

The MCA 1980 registration-list URL previously present in HLE-0031's source-title field could not be retrieved in this review; it remains explicitly unverified and was not added as a verified URL.


## 7. Exact-head semantic URL audit

Research run `51402559341` passed **76 standard-library tests** and **33 dependency-backed tests**. The audit now reports:
- 2,619 HTTPS URL references;
- zero malformed URL authorities or non-HTTPS references;
- zero non-URL values in URL-designated columns;
- one URL-bearing value in `linked_verified_history_events`, which is flagged for semantic review rather than silently reassigned;
- 404 rows without URL metadata in URL-bearing registers;
- 38 structural passes and one HLE-0061 optional-field omission requiring human review.

No source rows were dropped. Main remains unchanged.
