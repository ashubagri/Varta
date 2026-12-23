# Individual register audit — issuer-year-coverage.csv

**Audit date:** 23 December 2026 (IST)  
**Audited main baseline:** `c29900f4fa4a56cd310454cc98f7b96f7fcb2f79`  
**Register:** `data/forgotten-shareholders/issuer-year-coverage.csv`

## Structural reconciliation

- 352 issuer-period rows across 71 VARTA IDs.
- Six financial-year labels are present: FY2020-21 through FY2025-26.
- Most IDs have five annual periods, but the coverage grid is not perfectly rectangular: VFS-0021 has six period rows (FY2020-21 to FY2025-26), while VFS-0124 has only FY2025-26 in this snapshot. Do not imply every issuer has all six years.
- All 352 rows have issuer label, financial year, review/status fields and a provenance-status note.
- 336/352 rows have no direct document URL; 341/352 have no filing date; 331/352 have no last-checked date. Sixteen rows have direct document URLs and report-review status.
- Annual-report status: 331 not yet checked; 5 access restricted; 16 reviewed from issuer/exchange documents.
- IEPF-2 status: 336 not yet checked; 16 rows contain issuer-report statements or other partial status, but no original IEPF-2 receipt is verified.
- IEPF-4 status: 336 not yet checked; the 16 non-default rows retain issuer-report limitations or restricted investor-level exclusions; no original IEPF-4 filing receipt is verified.
- Suspense-account status: 340 not yet checked; 12 rows contain a report-search outcome or aggregate issuer disclosure.
- RTA status: 340 not yet checked; 12 rows contain an RTA name/contact observation, often without appointment-start or current appointment confirmation.

## Interpretation controls

This file is a coverage workqueue, not evidence that a report was filed, that a filing is absent, or that an issuer has no IEPF activity. “Not yet checked” is not “no filing”; “restricted / login or paid access required” is an access blocker, not “not filed”; “not located in reviewed searchable text” is not proof of absence. Annual-report statements are not original MCA IEPF-2/IEPF-4 receipts. RTA names in annual reports do not automatically establish the current registrar appointment.

## Audit conclusion

The coverage matrix has been individually reconciled for row count, issuer/period coverage, direct-document availability, status missingness and access boundaries. It remains substantially incomplete: 331 report rows are not yet checked, and 336 IEPF-2 and 336 IEPF-4 statuses remain not yet checked. This is an **audited research workqueue**, not a verified nationwide annual-report/IEPF filing database. No holder-level records or entitlements are inferred.
