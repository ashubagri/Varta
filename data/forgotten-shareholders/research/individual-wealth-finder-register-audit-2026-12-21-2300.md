# Individual Wealth Finder — live 39-register structural audit

**Audit time:** 21 December 2026, 23:00 IST  
**Repository:** https://github.com/ashubagri/Varta  
**Branch:** main  
**Baseline SHA inspected:** `b20665053a2ea81e042b9bcd2f921dc1f9a07932`  
**Scope:** all 39 CSV registers referenced by the 21-Dec Individual Wealth Finder acceptance report.

## Method

Each of the 39 current-main CSV files was fetched individually from GitHub at the baseline SHA and parsed as CSV (quoted fields and escaped quotes handled). Counts below exclude the header. Full-row duplicate checks were run on the parsed records. URL-populated count means the number of data rows with at least one non-empty cell in a header whose name contains `url` or `source_link`; it is a structural indicator, not proof that a link is live or primary. Where a register has no URL-named column, the count is 0 and its source metadata may instead be a catalogue/resource identifier or narrative source field. Unique row count is not a unique-issuer count.

## Register-by-register results

| # | Register | Data rows | Exact duplicate rows | Rows with URL-named field populated |
|---:|---|---:|---:|---:|
| 1 | issuer-dividend-disclosures.csv | 46 | 0 | 46 |
| 2 | iepf-public-disclosures.csv | 23 | 0 | 23 |
| 3 | corporate-action-history.csv | 8 | 0 | 8 |
| 4 | company-name-successor-events.csv | 12 | 0 | 12 |
| 5 | company-history-events.csv | 33 | 0 | 33 |
| 6 | company-identity-aliases.csv | 84 | 0 | 0 (candidate alias register; no URL column) |
| 7 | issuer-alias-evidence-register.csv | 14 | 0 | 14 |
| 8 | issuer-identity-evidence.csv | 115 | 0 | 105 |
| 9 | issuer-security-history.csv | 120 | 0 | 120 |
| 10 | historical-listing-evidence.csv | 63 | 0 | 63 |
| 11 | delisting-evidence-register.csv | 155 | 0 | 155 |
| 12 | iepf-issuer-filing-index.csv | 164 | 0 | 164 |
| 13 | issuer-iepfevidence-register.csv | 18 | 0 | 18 |
| 14 | issuer-year-coverage.csv | 352 | 0 | 16 |
| 15 | issuer-rta-contact-directory.csv | 71 | 0 | 3 |
| 16 | issuer-rta-contacts.csv | 5 | 0 | 5 |
| 17 | issuer-rta-evidence.csv | 6 | 0 | 6 |
| 18 | issuer-verification-register.csv | 136 | 0 | 104 |
| 19 | bse-2017-delisting-55.csv | 55 | 0 | 55 |
| 20 | bse-2023-compulsory-delisting-73.csv | 73 | 0 | 73 |
| 21 | bse-delisting-status-corrections.csv | 8 | 0 | 8 |
| 22 | cse-2023-rule21b-delist.csv | 217 | 0 | 217 |
| 23 | cse-217-issuer-research-queue.csv | 217 | 0 | 217 |
| 24 | cse-217-ogd-company-master-candidates.csv | 228 | 0 | 0 (catalogue/resource metadata; no URL-named column) |
| 25 | nse-70-cohort-index-crosscheck-2026-12-11.csv | 70 | 0 | 70 |
| 26 | nse-delisting-committee-order-index.csv | 32 | 0 | 32 |
| 27 | nse-delisting-committee-orders-2016-2018.csv | 74 | 0 | 74 |
| 28 | nse-delisting-committee-orders-2020.csv | 27 | 0 | 27 |
| 29 | nse-scheme-document-index-sample.csv | 20 | 0 | 20 |
| 30 | sebi-capital-market-debarment-1999.csv | 49 | 0 | 49 |
| 31 | sebi-debarred-companies-1999.csv | 49 | 0 | 49 |
| 32 | sebi-vanishing-notice-1999.csv | 70 | 0 | 0 (no URL-named column) |
| 33 | ogd-company-master-candidates.csv | 70 | 0 | 0 (catalogue/resource metadata; no URL-named column) |
| 34 | lok-sabha-2000-142-company-status-crosswalk.csv | 49 | 0 | 49 |
| 35 | lok-sabha-2000-not-traceable-24-crosswalk.csv | 13 | 0 | 13 |
| 36 | regional-exchange-register.csv | 24 | 0 | 24 |
| 37 | national-source-coverage-register.csv | 10 | 0 | 10 |
| 38 | official-data-access-register.csv | 53 | 0 | 53 |
| 39 | rta-directory.csv | 4 | 0 | 4 |
| | **TOTAL** | **2,837** | **0** | **1,939** |

## Findings and limits

- All 39 configured CSV files were present, readable and parseable at the inspected main SHA.
- The files contain 2,837 mixed data rows. This is not a unique issuer, shareholder, folio, security or entitlement count.
- No exact duplicate full rows were found within any individual register. This does not detect semantic duplicates across different registers or near-duplicate issuer identities.
- The URL-field measure is structural. Several registers have no URL-named column and use catalogue/resource identifiers or descriptive source fields. A populated URL can still be stale, inaccessible, secondary, or insufficient to prove the entire row.
- Issuer-year coverage and RTA directory/contact rows have low URL-field population relative to their row count. These remain provenance gaps, not silently treated as verified.
- Unique issuer counts are not reported here because issuer identity requires field-specific normalization and cross-register legal-entity reconciliation; counting distinct display names would conflate aliases, homonyms and predecessor/successor entities.
- The 39-register set is a configured source collection, not a denominator for all Indian issuers and not an investor-wise national register.

## Primary-source freshness anchors checked during this run

1. **MCA Company Master Data catalogue:** Ministry of Corporate Affairs contributor, OGD Platform India; catalogue reports “Updated On: 13/10/2026”. The linked ROC-wise resource separately states that the underlying data is only up to **3 November 2023**. Catalogue update date must not be represented as underlying company-data freshness.  
   - https://data.gov.in/catalog/company-master-data  
   - https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data
2. **SEBI ISIN Directory:** the public directory was reachable during this audit. Its current alphabetic pages provide issuer/security/ISIN and demat-ISIN fields. This supports checking selected identifier rows, but the directory alone does not prove predecessor-to-successor continuity or physical-certificate conversion.  
   - https://www.sebi.gov.in/isin/isin.html  
   - Example issuer page: https://www.sebi.gov.in/isin/isin_i.html
3. **MCA/IEPFA boundary:** use official issuer/RTA and IEPFA personal-verification routes for investor-specific folios and claims. Do not ingest restricted investor-wise attachments or imply that aggregate issuer disclosures identify a claimant.

## Acceptance impact

This run closes the mechanical presence/parse/row-count/full-row-duplicate check for all 39 configured registers at the stated SHA. It does **not** close gate A's full provenance/freshness requirement: row-level source title, publisher, document date, retrieval date, page/row and source-status still need verification for incomplete records. It also does not resolve the known historical lineage conflicts or replace external independent review.

No investor personal data was used or added. No restricted portal, CAPTCHA or login was accessed. No unrelated VARTA work was advanced.
