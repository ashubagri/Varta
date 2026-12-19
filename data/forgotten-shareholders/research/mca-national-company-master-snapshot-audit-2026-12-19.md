# MCA national Company Master snapshot — import and integrity audit

**Audit date:** 19 December 2026  
**Status:** **Complete snapshot retrieved; all 748 compressed pages integrity-verified.**  
**Important freshness limitation:** the source resource itself states that underlying data is only through 3 November 2023. Retrieval in December 2026 does not make the underlying company records current to December 2026.

## 1. Source and workflow provenance

- Publisher: Ministry of Corporate Affairs, via data.gov.in Open Government Data.
- Resource: Registrars of Companies (RoC)-wise Company Master Data.
- Catalogue: https://data.gov.in/catalog/company-master-data
- Resource page: https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data
- API resource: `4dbe5667-7b6b-41d7-82af-211562424d9a`
- Published underlying-data cutoff: **3 November 2023**.
- Catalogue metadata observed on public resource page: updated **13 October 2026**.
- National import workflow: https://github.com/ashubagri/Varta/actions/runs/50443405166
- Workflow run ID: `50443405166`; job `import-national-company-master`.
- Workflow head: main commit `24c3cb8960ef3b5078800e030ebd2638a44e1df1` (MCA importer resume-hash fix).
- Job conclusion: **success**. Steps 4–8 all completed: offline tests, resumable snapshot discovery, restoration, national import, and upload of verified pages/manifest.

## 2. Snapshot manifest

- Snapshot ID: `mca-company-master-20261218T150010Z`.
- Import started: `2026-12-18T15:00:10Z`.
- Import completed: `2026-12-19T05:51:40Z`.
- API-reported total: **3,738,721**.
- Page size: 5,000.
- Pages: **748**.
- Last offset: 3,735,000.
- Last page rows: 3,721.
- Final next offset: 3,738,721.
- Manifest status: `complete`.

## 3. Independent integrity audit of downloaded workflow artifact

Artifact:
- Name: `mca-national-company-master`.
- Artifact ID: `17294587794`.
- Size: **84,471,116 bytes**.
- GitHub artifact digest: `sha256:76f2788cb0aeaa20701945a07f3a11525617c9d67eecc3cf4f2dfbd8a14ee865`.
- Artifact URL: https://github.com/ashubagri/Varta/actions/runs/50443405166
- Artifact retention expiry reported by GitHub: **19 March 2027**.

Independent checks performed against the downloaded ZIP:
- ZIP SHA-256 recomputed and matched GitHub's artifact digest: **match**.
- Manifest SHA-256: `f72400133e3add94fd2a101639d268e34dbda142d972e15a9833367ba379b1dc`.
- Manifest page entries: 748.
- Compressed page files found: 748.
- Per-page `csv_gzip_sha256` recomputed: **748/748 matched**.
- Decompressed CSV rows: **3,738,721**, matching API total and manifest offsets.
- Per-page returned row counts: all matched manifest.
- Blank CIN rows: **0**.
- Duplicate CIN/identifier values across the snapshot: **0** in the independent exact-value uniqueness check.
- Unexpected/missing page errors: **0**.
- Published schema fields: CIN, CompanyName, CompanyROCcode, CompanyCategory, CompanySubCategory, CompanyClass, AuthorizedCapital, PaidupCapital, CompanyRegistrationdate_date, Listingstatus, CompanyStatus, CompanyStateCode, nic_code, CompanyIndustrialClassification.
- Registered-office address field: **excluded** from the snapshot schema, consistent with the importer privacy allowlist.
- No investor-level fields were collected.

The downloaded ZIP was audited locally for integrity; the full 84 MB artifact is not copied into Git history. The workflow artifact remains subject to its stated retention expiry. This committed report records its exact artifact ID and digest so it can be independently located and re-downloaded while retained.

## 4. What this establishes — and what it does not

**Established:**
1. The corrected national importer ran to completion against the official OGD API.
2. It retrieved the entire API-reported result set of 3,738,721 rows in 748 pages.
3. Every compressed page matches its manifest SHA-256.
4. Row totals, offsets, blank-CIN count and exact-value uniqueness checks reconcile.
5. The importer omitted registered-office addresses and unexpected fields.

**Not established:**
1. Current MCA status as of December 2026; the source data cutoff remains 3 November 2023.
2. Historical exchange listings, suspension, revocation, delisting or relisting.
3. ISIN/depository continuity, corporate actions, successor securities or shareholder entitlement.
4. Issuer-specific IEPF-2 filing status or transfer amounts.
5. Annual-report review completion.

This is a complete import of the identified OGD resource snapshot, not a complete or current national shareholder-history graph. Exact CIN/name identity matching against exchange issuers still needs a separate reconciliation pass.

## 5. Reproducibility

The integrity audit:
- Opened the GitHub Actions ZIP artifact.
- Parsed `manifest.json`.
- Recomputed SHA-256 for every `pages/*.csv.gz` member.
- Decompressed each CSV page and checked row count against its manifest entry.
- Counted blank CIN values.
- Inserted CIN values into an exact-value SQLite primary-key table to detect duplicate values across pages.
- Compared total decompressed rows with `api_total` and `next_offset`.

No investor-level data was extracted, copied or published. No API key or secret is included in this report.
