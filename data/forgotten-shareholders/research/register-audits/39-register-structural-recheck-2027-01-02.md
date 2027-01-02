# Individual Wealth Finder — 39-register structural recheck

**Recheck date:** 2027-01-02  
**Authoritative baseline inspected:** main at `b986a004fa5dd1e59a35fc9f57e0b2b369aaa74f`  
**Scope:** CSV row counts, column counts, rectangularity and stale audit-count reconciliation. This is not a revalidation of every underlying source URL or its freshness.

## Summary

- All **39 configured register files** were fetched from GitHub `main`.
- All 39 files parsed as CSV.
- One malformed data row was found: HLE-0061 in `historical-listing-evidence.csv` had 26 fields where the header has 27. A draft-branch repair appends an empty final `last_reviewed` field. No date was guessed.
- `company-name-successor-events.csv` contains 14 rows, not 12 as stated in the older source-provenance audit. The 14 event IDs are unique.
- `issuer-verification-register.csv` contains 136 rows and 136 unique VFS IDs, not 137 as stated in the older source-provenance audit. The structural audit already recorded 136.
- No register rows were deleted or merged in this recheck. No issuer identity, security mapping, annual-report status or investor entitlement was inferred.

## Register counts at inspected main

| # | Register file | Data rows | Columns |
|---:|---|---:|---:|
| 1 | company-identity-aliases.csv | 84 | 9 |
| 2 | sebi-vanishing-notice-1999.csv | 70 | 9 |
| 3 | cse-217-ogd-company-master-candidates.csv | 228 | 27 |
| 4 | ogd-company-master-candidates.csv | 70 | 23 |
| 5 | issuer-year-coverage.csv | 352 | 14 |
| 6 | iepf-issuer-filing-index.csv | 164 | 16 |
| 7 | issuer-dividend-disclosures.csv | 46 | 14 |
| 8 | iepf-public-disclosures.csv | 23 | 10 |
| 9 | corporate-action-history.csv | 8 | 18 |
| 10 | company-name-successor-events.csv | 14 | 19 |
| 11 | bse-2017-delisting-55.csv | 55 | 9 |
| 12 | bse-2023-compulsory-delisting-73.csv | 73 | 9 |
| 13 | official-data-access-register.csv | 54 | 8 |
| 14 | rta-directory.csv | 4 | 5 |
| 15 | cse-217-issuer-research-queue.csv | 217 | 27 |
| 16 | cse-2023-rule21b-delist.csv | 217 | 12 |
| 17 | issuer-rta-contacts.csv | 5 | 13 |
| 18 | issuer-rta-contact-directory.csv | 71 | 18 |
| 19 | issuer-alias-evidence-register.csv | 14 | 16 |
| 20 | company-history-events.csv | 33 | 20 |
| 21 | national-source-coverage-register.csv | 12 | 7 |
| 22 | issuer-rta-evidence.csv | 6 | 15 |
| 23 | regional-exchange-register.csv | 24 | 14 |
| 24 | bse-delisting-status-corrections.csv | 8 | 10 |
| 25 | issuer-identity-evidence.csv | 115 | 11 |
| 26 | issuer-security-history.csv | 139 | 14 |
| 27 | issuer-verification-register.csv | 136 | 18 |
| 28 | historical-listing-evidence.csv | 63 | 27 |
| 29 | delisting-evidence-register.csv | 155 | 11 |
| 30 | issuer-iepfevidence-register.csv | 18 | 11 |
| 31 | nse-70-cohort-index-crosscheck-2026-12-11.csv | 70 | 7 |
| 32 | nse-delisting-committee-order-index.csv | 30 | 8 |
| 33 | nse-delisting-committee-orders-2016-2018.csv | 74 | 8 |
| 34 | nse-delisting-committee-orders-2020.csv | 27 | 8 |
| 35 | nse-scheme-document-index-sample.csv | 20 | 8 |
| 36 | sebi-capital-market-debarment-1999.csv | 49 | 7 |
| 37 | sebi-debarred-companies-1999.csv | 49 | 6 |
| 38 | lok-sabha-2000-142-company-status-crosswalk.csv | 49 | 11 |
| 39 | lok-sabha-2000-not-traceable-24-crosswalk.csv | 13 | 10 |

## Repairs and audit reconciliation

1. **HLE-0061:** appended an empty 27th field to preserve the schema. The field is `last_reviewed`; it remains blank because the previous record did not contain a date. This change is in the review branch only.
2. **Company-name successor events:** refreshed the structural audit count to 14 rows / 19 columns and corrected the source-provenance audit's stale 12-row count. No underlying name or successor assertion was changed.
3. **Issuer verification register:** corrected the source-provenance audit's stale 137-row count to 136. The current register has 136 rows / 18 columns and 136 unique VFS IDs.

## What this check does not establish

- It does not prove that the 39 source URLs are still live or that their underlying content is current.
- It does not independently re-open every BSE, NSE, CSE, SEBI, MCA, IEPFA, RTA or depository document.
- It does not complete the row-level provenance/freshness review required for acceptance.
- It does not certify privacy, false-positive resolution, accessibility or live Finder behavior.

The full provenance/freshness review remains open. Main was not changed; the repairs and audit refresh are proposed in this draft branch only.

## Source-level recheck completed during this audit

**Register:** `sebi-vanishing-notice-1999.csv` (70 rows).  
**Primary source:** SEBI, *Vanishing Companies - Public Notice*, dated 14-Sep-1999: https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html

The official SEBI page was opened directly on 2027-01-02. Its title/date are at lines 6-7; notice scope and the nature of the allegations/returned notices are at lines 13-23; the 70 numbered issuer-name entries are at lines 26-345; the date and SEBI publisher are at lines 354-356. The current CSV was fetched and checked: 70 data rows, 70 unique VFS IDs, and all 70 source_url fields point to this same official SEBI page. The previous exact 70/70 canonical-name crosswalk was recorded in the 2026-12-23 audit; this run reconfirms source accessibility and register structure, not a fresh legal-identity or listing review.

The provenance audit row is updated with the 2027-01-02 source recheck. The source remains only a historical notice-name lead; it does not establish fraud, current status, exchange listing, security identity, ownership or entitlement.

## Row-level URL-field coverage profile — ten registers

For the ten registers whose register-level primary_source_url field was blank in the provenance audit, the row-level URL fields were counted. These are multi-source registers, so an empty register-level URL does not mean the rows have no source links.

| Register | Rows | Row-level URL coverage | Distinct URLs |
|---|---:|---:|---:|
| issuer-year-coverage.csv | 352 | document_url 16 nonblank / 336 blank | 16 |
| issuer-identity-evidence.csv | 115 | source_url 115 / 115 nonblank | 95 |
| issuer-security-history.csv | 139 | source_url 139 / 139 nonblank | 124 |
| historical-listing-evidence.csv | 63 | source_url 63 / 63 nonblank | 57 |
| delisting-evidence-register.csv | 155 | source_url 155 / 155 nonblank | 23 |
| issuer-iepfevidence-register.csv | 18 | source_url 18 / 18 nonblank | 18 |
| nse-70-cohort-index-crosscheck-2026-12-11.csv | 70 | source_url 70 / 70 nonblank | 1 |
| nse-delisting-committee-order-index.csv | 30 | source_url 30 / 30 nonblank | 7 |
| nse-delisting-committee-orders-2016-2018.csv | 74 | source_url 74 / 74 nonblank | 2 |
| nse-delisting-committee-orders-2020.csv | 27 | source_url 27 / 27 nonblank | 8 |

This is a field-coverage profile only. URLs were not opened in this sub-check, so reachability, publisher authority, document authenticity, source vintage and whether each row's evidence actually supports its claim remain open. In the workqueue, 336 blank annual-report document_url fields are retrieval gaps, not proof of non-filing.

