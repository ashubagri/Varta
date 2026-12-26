# Security-history verification — batch 33 (SEC-0006–SEC-0010, plus SEC-0004 resolution)

**Checked:** 26 December 2026 (IST)  
**Scope:** Five consecutive existing records SEC-0006–SEC-0010. SEC-0004 was revisited because SEC-0010 supplies a second independent issuer/security observation. No rows or issuer IDs added.

## Findings

| Record | Result | Source-level finding | Remaining |
|---|---|---|---|
| SEC-0004 / VFS-0032 — INTERACTIVE FINANCIAL SERVICES LIMITED | PARTIALLY VERIFIED | SEBI ISIN_I lists INE395601011 as fully paid-up equity / ACTIVE. Separately, original BSE-hosted issuer filing dated 21-Sep-2024 identifies the same issuer, BSE scrip 539692, ISIN INE064T01018 and CIN L65910GJ1994PLC023393. Both associations are evidenced, but the relationship between the two ISINs is not. | NSDL/CDSL activation, closure and corporate-action history for both ISINs; original BSE security-master history; MCA name/CIN history. |
| SEC-0006 / VFS-0021 — FRONTLINE FINANCIAL SERVICES LIMITED | CONFLICT | Current issuer website homepage identifies the issuer and CIN L65910GJ1991PLC016289. Its Investor's Corner page states BSE scrip 531682. Existing issuer/BSE evidence separately supports scrip 531685 and ISIN INE776R01011. The website's own discrepancy is retained; no identifier is selected. | Direct BSE security master and issuer filing history to resolve 531682 vs 531685; NSDL/CDSL ISIN lifecycle; current RTA mandate independently. |
| SEC-0007 / VFS-0001 — ACME SPINNERS LIMITED | ACCESS BLOCKED | The recorded MCA-hosted CompanyListA_F.pdf could not be retrieved for direct inspection in this run. SEBI/Lok Sabha historical-name sources do not establish the candidate CIN. | Retrieve MCA master/company history and original BSE admission/security records. |
| SEC-0008 / VFS-0007 — ANKUSH FINSTOCK LIMITED | PARTIALLY VERIFIED | Issuer-originated letter dated 15-Jul-2017 addressed to BSE identifies Ankush Finstock Ltd and scrip 531519 (PDF page 1, lines 1–24). The PDF copy is hosted by Business Standard, not the original BSE archive. | Original BSE archive/security master, operative delisting order and depository lifecycle. |
| SEC-0009 / VFS-0027 — GUJARAT WINDING SYSTEMS LIMITED | PARTIALLY VERIFIED | Issuer-originated letter dated 11-Aug-2025 addressed to BSE identifies Gujarat Winding Systems Limited, formerly Hi-Tech Winding Systems Limited, and scrip 541627 (PDF page 1, lines 1–24). The copy is on Business Standard's announcement mirror. | Certified MCA/ROC name-change certificate/effective date, original BSE archive and depository lifecycle. |
| SEC-0010 / VFS-0032 — INTERACTIVE FINANCIAL SERVICES LIMITED | PARTIALLY VERIFIED | Original BSE-hosted filing dated 21-Sep-2024, Letter IFSL/030/2024-25, identifies BSE scrip 539692, ISIN INE064T01018 and CIN L65910GJ1994PLC023393 (PDF page 1, lines 0–20 and 51–53). | Link to the separate SEBI directory ISIN INE395601011 and 1999 notice issuer requires independent historic and depository continuity evidence. |

## Primary documents inspected

1. **Frontline Financial Services Limited — official website homepage**, https://frontlinefsl.com/ ; current page retrieved 26-Dec-2026. Lines 19–27 and 137–147 identify the issuer, incorporation year and CIN. No scrip/ISIN evidence on homepage.
2. **Frontline Financial Services Limited — official Investor's Corner**, https://frontlinefsl.com/investors-corner/ ; retrieved 26-Dec-2026. Lines 14–22 state issuer name and BSE scrip 531682. This conflicts with the separate 531685 / INE776R01011 evidence. The page also contains personal information about individuals; none is reproduced in this audit or register.
3. **Ankush Finstock Limited — issuer-originated letter to BSE**, 15-Jul-2017, PDF page 1, https://bsmedia.business-standard.com/_media/bs/data/announcements/bse/15072017/a9fb9c30-b2f6-4ff3-b2ed-0f77a2bae264.pdf#page=1 . Business Standard mirror copy, not original BSE archive.
4. **Gujarat Winding Systems Limited — issuer-originated letter to BSE**, 11-Aug-2025, PDF page 1, https://bsmedia.business-standard.com/_media/bs/data/announcements/bse/11082025/5868929e-55c9-499c-b69c-adc9b54264b6.pdf#page=1 . Business Standard mirror copy, not original BSE archive.
5. **Interactive Financial Services Limited — issuer letter to BSE, IFSL/030/2024-25**, 21-Sep-2024, PDF page 1, https://www.bseindia.com/xml-data/corpfiling/AttachHis/b8f5d131-017b-497d-a68c-4755d6d529ab.pdf#page=1 . Original BSE-hosted corporate filing.
6. **SEBI — ISIN_I**, https://www.sebi.gov.in/isin/isin_i.html ; retrieved 26-Dec-2026. Lists Interactive Financial Services Limited with INE395601011 / ACTIVE. This directory row does not explain its relationship to INE064T01018.
7. **MCA — CompanyListA_F.pdf**, https://www.mca.gov.in/LLP/dca/EES_Companies_List/CompanyListA_F.pdf#page=35 ; retrieval failed on 26-Dec-2026. Access blocker recorded; not interpreted as absence.

## Structural validation

- Security-history CSV: 139 data rows, 14 columns, 139 unique record IDs.
- Changed IDs: SEC-0004, SEC-0006, SEC-0007, SEC-0008, SEC-0009, SEC-0010.
- No row insertion/deletion; no new issuer IDs.
- No investor PII, claimant data or restricted attachments copied.
- The two Interactive Financial Services ISIN associations are preserved as separate records; no conversion or succession is asserted.

## Next

Continue SEC-0011–SEC-0015. Inspect each underlying source; preserve access blockers and mismatches. For SEC-0006, resolve the Frontline scrip conflict through original BSE evidence before changing the identifier.

## Security-history follow-up batch 34 — 26-Dec-2026
- Re-examined existing SEC-0011 and SEC-0015 against current primary source pages; no records added or removed.
- SEC-0011: MCA-hosted EES company list and MCA Defaulters List both directly show ACME SPINNERS LIMITED with CIN L01711KA1992PLC013218. A separate official MCA OGD candidate output reports U01711KA1992PLC013218 for the exact name. The two official observations remain a CONFLICT; no conversion date or certificate inferred. Sources: https://www.mca.gov.in/LLP/dca/EES_Companies_List/CompanyListA_F.pdf#page=35 and https://www.mca.gov.in/LLP/dca/Defaulters_List/CompanyListA_F.pdf#page=37. Retrieved/rechecked 2026-12-26.
- SEC-0015: CSE profile for scrip 13069 reports initial listing 05-Aug-1995 and SUSPENDED; CSE company database reports 03-Aug-1995 and De-listed. The CSE notice dated 23-Mar-2023 includes scrip 13069 in its Rule 21(2)(b) list of 217 companies being delisted. Status/date discrepancies retained; notice inclusion is not an individually specified implementation date. Sources: https://www.cse-india.com/listi/company/420 ; https://www.cse-india.com/listi/database/390 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2. Retrieved/rechecked 2026-12-26.
- SEC-0012: IDBI Direct page confirms BSE code 539692, ISIN Demat INE064T01018 and reports Interactive Financial Services Ltd → Ideaum Technologies Ltd dated 14-Feb-2017. This is a broker-published secondary record, not an ROC certificate or original exchange notice; legal name-change status remains unverified. https://idbidirect.in/Markets/CompanyInformation/Name-Change/Interactive_Fin ; retrieved 2026-12-26.
- SEC-0013: BSE notice endpoint was inaccessible during this run. Existing scrip/effective-date observation remains attributed to the prior recorded BSE notice reference; no new document inspection or ISIN verification claimed.
- SEC-0014: no primary BSE admission/delisting document retrieved; secondary scrip lead remains unverified.
- Register structure retained: 139 data rows, 14 columns, 139 unique record IDs; changed IDs SEC-0011 and SEC-0015 only; zero insertions/deletions. No holder data or restricted attachments accessed.
- Register commit: 22298b33e1ece38da5877a57d2371e906b5d80ca. Audit update follows. Branch remains isolated; main untouched. PR #161 remains Draft; exact-head CI to be checked after audit commit.
