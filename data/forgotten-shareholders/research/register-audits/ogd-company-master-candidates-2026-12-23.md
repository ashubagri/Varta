# Individual register audit — OGD company-master candidates

**Audit date:** 23 December 2026 (IST)  
**Audited main baseline:** `f66d01667b486793411a049baf5567f9ede6fb4a`  
**Register:** `data/forgotten-shareholders/ogd-company-master-candidates.csv`

## Structural and SEBI cohort reconciliation

- 70 data rows; 70 distinct VARTA IDs; 70 distinct SEBI notice-name labels.
- All 70 VARTA IDs are present in the 70-row SEBI 14-Sep-1999 public-notice cohort. No notice ID is missing.
- Match status: 35 “No match across conservative name variants”; 34 “Alias-variant candidate — manual legal-identity review required”; 1 “Exact-name candidate — verify CIN and issuer identity”.
- The 35 matched candidates have 35 distinct CINs in this file; no duplicate CIN values were found among those 35. A unique CIN in this candidate snapshot is not proof that it belongs to the historical listed issuer.
- All 70 rows carry the same data.gov.in Company Master Data catalogue and resource ID `4dbe5667-7b6b-41d7-82af-211562424d9a`. Source metadata reports API update `2026-10-13T09:47:32Z`, but the published source-data cutoff is `2023-11-03`; local synchronization observations are dated 17-Dec-2026. Do not call the underlying company-master data a 2026 snapshot.

## Material identity conflict retained

For VFS-0001 / ACME SPINNERS, the OGD candidate row proposes `ACME SPINNERS LIMITED` with CIN `U01711KA1992PLC013218`. The issuer-year coverage research note separately cites an official MCA company-name list with CIN `L01711KA1992PLC013218` for ACME SPINNERS LIMITED. The L/U prefix conflict is material. Do not resolve by choosing either candidate or silently normalizing the prefix; retrieve the current MCA master/registration history and original exchange/security evidence before any legal-entity or security mapping.

## Audit conclusion

This is a 70-row **candidate-generation dataset**, not a verified issuer register. The 35 no-match rows remain unmatched; the 34 alias candidates and one exact-name candidate remain manual legal-identity leads. The historical SEBI notice establishes only that the printed names appear in a 1999 public notice; it does not establish fraud, BSE listing, current status or individual shareholder entitlement. The ACME CIN prefix conflict remains open. No candidate status was upgraded.
