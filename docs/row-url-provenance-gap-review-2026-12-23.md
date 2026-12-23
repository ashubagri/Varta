# VARTA 39-Register Row URL-Provenance Gap Review

**Source URL repair commit:** `a7f75c217c7bd8dd415920928241e54d39289912`  
**Source snapshot:** main `28dd4cfd42024044f71437b6bbca292653bd181e`  
**Exact-head CI run after repairs:** `51400066096`  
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
| Non-empty URL-field cells containing no URL token | 3 |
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

Three populated URL-designated cells remain without URL tokens in the issuer-verification register:

| Register | Record ID | Field |
|---|---|---|
| issuer-verification-register.csv | VFS-0012 | primary_source_urls (value is `2`, not a URL) |
| issuer-verification-register.csv | VFS-0045 | other_source_urls |
| issuer-verification-register.csv | VFS-0116 | other_source_urls |

Row inspection found three remaining patterns: VFS-0012 has the literal value `2` in `primary_source_urls` while four official URLs appear in `other_source_urls`; VFS-0045 and VFS-0116 have explanatory prose in `other_source_urls`. These cells need manual field mapping review. The eight HLE repairs above were made only after official CSE pages/notice were checked; no inferred URLs were added.

## 4. Interpretation and next steps

1. Resolve the three remaining issuer-verification URL-field mapping defects (VFS-0012, VFS-0045, VFS-0116) after human review; do not infer or promote links between primary/other fields.
2. Review the 68 RTA contact-directory rows with no URL metadata. A contact email/phone alone does not establish that the contact is current or official.
3. Review the 336 issuer-year coverage rows with no document URL. Record whether the filing was not found, not applicable, not yet checked, or available from a verified source; do not infer non-filing from an empty link.
4. Add register-specific URL expectations and freshness policies. Not every URL-bearing field should have the same policy.
5. Later run a controlled retrieval/availability check against official publishers only, with retrieval date, response status, final URL, source hash and page evidence. No such reachability check is part of this audit.

**Boundary:** URL syntax is not publisher authority, reachability, freshness, document authenticity, completeness, issuer identity, ownership or entitlement. No investor-level data is involved.


## 5. Remaining field-mapping observations

| Record | Observed issue | Safe next action |
|---|---|---|
| VFS-0012 | `primary_source_urls` contains the literal `2`; four official URLs are present in `other_source_urls` | Determine whether `2` was intended as a count; do not promote the other URLs to primary without a field-by-field source assessment. |
| VFS-0045 | `other_source_urls` contains explanatory prose; `primary_source_urls` already contains the OGD company-master catalogue URL | Preserve the note in the appropriate assessment field after reviewer approval; keep URL field URL-only. |
| VFS-0116 | `other_source_urls` contains explanatory prose; `primary_source_urls` contains SEBI records and a secondary profile URL | Keep official SEBI records distinct from secondary directory leads; move prose to a note field only after reviewer approval. |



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
