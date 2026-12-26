# Individual Wealth Finder — 39-register snapshot and provenance audit

**Audit date:** 26 December 2026 (IST)  
**Repository:** https://github.com/ashubagri/Varta  
**Repository branch inspected:** `main`  
**Exact main commit:** `bd012745047c529006a6ddcc92ec378c5cb03a49`  
**Scope:** the 39 CSV files configured in `individual-wealth-finder.html` at that exact main commit.

## Executive result

- All **39 of 39** configured CSV files were fetched from the exact main commit and parsed successfully.
- The 39 files contain **2,859 mixed-grain data rows**. This is not a unique issuer, shareholder, folio, security, claimant or entitlement count.
- No exact duplicate full rows were found within any of the 39 individual files.
- **2,065 register-row observations** contain at least one syntactically valid HTTP(S) URL in a URL/source field. This is not a live HTTP check, proof of source authority, or evidence that the link supports every field in the row.
- **12 populated URL-field cells** are not HTTP(S), across two files: `historical-listing-evidence.csv` (8 narrative reference cells stored in `source_url`) and `issuer-verification-register.csv` (4 mixed/numeric/narrative cells in source URL fields). These are data-quality issues, not necessarily dead links.
- The previous 22-Dec structural/provenance snapshot is stale for some counts. Updated row counts and Git blob SHAs are recorded in the accompanying CSV; the previous audit values are retained for comparison.

## Exact register-by-register snapshot

| Register | Rows | Columns | HTTP(S)-bearing rows | URL-cell values | Malformed URL cells |
|---|---:|---:|---:|---:|---:|
| `issuer-dividend-disclosures.csv` | 46 | 14 | 46 | 37 | 0 |
| `iepf-public-disclosures.csv` | 23 | 10 | 23 | 23 | 0 |
| `corporate-action-history.csv` | 8 | 18 | 8 | 8 | 0 |
| `company-name-successor-events.csv` | 14 | 19 | 14 | 13 | 0 |
| `company-history-events.csv` | 33 | 20 | 33 | 20 | 0 |
| `company-identity-aliases.csv` | 84 | 9 | 0 | 0 | 0 |
| `issuer-alias-evidence-register.csv` | 14 | 16 | 14 | 12 | 0 |
| `issuer-identity-evidence.csv` | 115 | 11 | 115 | 95 | 0 |
| `issuer-security-history.csv` | 139 | 14 | 139 | 124 | 0 |
| `historical-listing-evidence.csv` | 63 | 27 | 55 | 49 | 8 |
| `delisting-evidence-register.csv` | 155 | 11 | 155 | 23 | 0 |
| `iepf-issuer-filing-index.csv` | 164 | 16 | 164 | 15 | 0 |
| `issuer-iepfevidence-register.csv` | 18 | 11 | 18 | 18 | 0 |
| `issuer-year-coverage.csv` | 352 | 14 | 16 | 16 | 0 |
| `issuer-rta-contact-directory.csv` | 71 | 18 | 3 | 6 | 0 |
| `issuer-rta-contacts.csv` | 5 | 13 | 5 | 8 | 0 |
| `issuer-rta-evidence.csv` | 6 | 15 | 6 | 6 | 0 |
| `issuer-verification-register.csv` | 136 | 18 | 136 | 147 | 4 |
| `bse-2017-delisting-55.csv` | 55 | 9 | 55 | 1 | 0 |
| `bse-2023-compulsory-delisting-73.csv` | 73 | 9 | 73 | 1 | 0 |
| `bse-delisting-status-corrections.csv` | 8 | 10 | 8 | 3 | 0 |
| `cse-2023-rule21b-delist.csv` | 217 | 12 | 217 | 1 | 0 |
| `cse-217-issuer-research-queue.csv` | 217 | 27 | 217 | 4 | 0 |
| `cse-217-ogd-company-master-candidates.csv` | 228 | 27 | 0 | 0 | 0 |
| `nse-70-cohort-index-crosscheck-2026-12-11.csv` | 70 | 7 | 70 | 1 | 0 |
| `nse-delisting-committee-order-index.csv` | 30 | 8 | 30 | 7 | 0 |
| `nse-delisting-committee-orders-2016-2018.csv` | 74 | 8 | 74 | 2 | 0 |
| `nse-delisting-committee-orders-2020.csv` | 27 | 8 | 27 | 8 | 0 |
| `nse-scheme-document-index-sample.csv` | 20 | 8 | 20 | 1 | 0 |
| `sebi-capital-market-debarment-1999.csv` | 49 | 7 | 49 | 1 | 0 |
| `sebi-debarred-companies-1999.csv` | 49 | 6 | 49 | 1 | 0 |
| `sebi-vanishing-notice-1999.csv` | 70 | 9 | 70 | 1 | 0 |
| `ogd-company-master-candidates.csv` | 70 | 23 | 0 | 0 | 0 |
| `lok-sabha-2000-142-company-status-crosswalk.csv` | 49 | 11 | 49 | 1 | 0 |
| `lok-sabha-2000-not-traceable-24-crosswalk.csv` | 13 | 10 | 13 | 1 | 0 |
| `regional-exchange-register.csv` | 24 | 14 | 24 | 7 | 0 |
| `national-source-coverage-register.csv` | 12 | 7 | 12 | 12 | 0 |
| `official-data-access-register.csv` | 54 | 8 | 54 | 45 | 0 |
| `rta-directory.csv` | 4 | 5 | 4 | 4 | 0 |

## Count changes against the 22-Dec audit

- `company-name-successor-events.csv`: 12 → **14** rows.
- `issuer-verification-register.csv`: 137 → **136** rows.

These changes are not issuer growth metrics. The largest changes are the security-history register (120 → 139), successor/name events (12 → 14), NSE committee-order index (32 → 30), national-source coverage register (10 → 12), and official-data access register (53 → 54).

## Source provenance, vintage and retrieval limits

The accompanying CSV carries forward, for each of the 39 registers, the prior source title, publisher, source publication/cutoff vintage, source last-updated date, retrieval/recheck date, source-lineage/row-coverage description, access/test outcome and known gaps. It also carries the previous audit row count and previous register blob SHA so changes are traceable.

**Important:** this 26-Dec pass re-fetched the repository CSVs and checked their structure; it did **not** re-fetch all 39 external source URLs. Therefore the external source access results and recheck dates remain the prior recorded observations (mostly 22–23 Dec), not fresh 26-Dec confirmations. The audit does not upgrade any evidence status or assert that a source URL is live.

## Material findings requiring follow-up

1. **Historical listing links:** eight `source_url` cells contain prose/source descriptions rather than HTTP(S) URLs. The descriptions are retained as evidence notes, but the field is not a usable source link. Add a separate source-reference field or replace each only after the primary source URL is confirmed.
2. **Issuer verification source fields:** four cells are not clean URL lists: one numeric value (`2`), one mixed count-plus-URLs field, and two narrative descriptions in URL columns. Do not treat these as links; preserve the text and normalize only with row-level evidence.
3. **Annual-report coverage:** `issuer-year-coverage.csv` contains 352 issuer-financial-year workqueue rows, but only 16 rows have a document URL. The existing provenance audit records 331 annual-report rows not yet checked, 5 access restricted and 16 reviewed. This is a workqueue, not 352 completed annual-report verifications.
4. **Issuer/RTA contact directory:** 71 mixed contact/mandate evidence rows contain URL evidence in only 3 rows. The prior provenance audit states that 68 historical-name entries lack a verified current issuer/RTA contact. Do not present this as 71 verified issuer mandates.
5. **IEPF filing index:** 164 form-status queue rows span 82 VFS identifiers; they are not 164 issuers. The prior provenance audit states original issuer-specific IEPF-2/IEPF-4 filing receipts remain unverified. A generic MCA service URL is not a filing receipt.
6. **MCA OGD company-master candidates:** the CSE crosswalk has 228 candidate rows and the SEBI notice crosswalk 70 rows; these use dataset catalogue/resource IDs and source cutoff metadata rather than row-level URLs. The prior provenance audit records the underlying MCA dataset cutoff as 3-Nov-2023 despite the later 13-Oct-2026 API/catalogue update. Preserve the older data vintage.
7. **SEBI 1999 notice cohort:** 70 rows are historical notice-name leads, not a final fraud finding, current compliance finding, verified listing, current legal-entity register or shareholder entitlement evidence.
8. **Access register and RTA provider directory:** `official-data-access-register.csv` is access-control metadata, not an issuer register. `rta-directory.csv` contains provider seed rows, not proof of an issuer-specific RTA mandate.

## Evidence boundaries and privacy

- No investor-wise restricted IEPF-2/IEPF-4 attachments, private demat data, PAN, Aadhaar, OTP, bank credentials, signatures, full folio/DP/client IDs or certificate numbers were accessed or added.
- No CAPTCHA/login/access-control bypass was attempted.
- No company-name candidate or issuer row is promoted to personal ownership or entitlement.
- A no-match remains inconclusive; private verification must use the official IEPFA/MCA, issuer/RTA or depository route.

## Acceptance impact

This closes a fresh **repository snapshot/structural audit** of all 39 configured CSVs at the stated main SHA. It does **not** close the full source-freshness/provenance gate, live URL verification, primary identity/successor/security reconciliation, independent privacy/false-positive/accessibility review or user acceptance. The 39-register count is the configured Finder source list, not a national coverage denominator.

## Files

- `individual-wealth-finder-register-snapshot-audit-2026-12-26.csv` — 39 per-register records with exact blob SHAs, row/column counts, duplicate counts, URL syntax/population checks, source metadata and carried-forward provenance notes.
- This report — methodology, aggregate findings and remaining verification gates.
