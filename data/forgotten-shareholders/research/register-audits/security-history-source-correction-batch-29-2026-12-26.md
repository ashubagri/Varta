# Security-history source correction — batch 29 (SEC-0111 and SEC-0113)

**Checked:** 26 December 2026 (IST)  
**Scope:** Two existing security-history records cross-checked against the issuer-verification work completed in batch 28. No new records added.

## Findings and corrections

| Record | Issuer | Result | Correction |
|---|---|---|---|
| **SEC-0111 / VFS-0133** | ALLIED BLENDERS AND DISTILLERS LIMITED | **PARTIALLY VERIFIED** | Replaced the unsupported claim that the inaccessible FY2025-26 annual-report PDF had been inspected. NSE-filed FY2025-26 BRSR confirms the exact legal name and CIN `L15511MH2008PLC187368`; NSE integrated filing confirms BSE scrip `544203`, NSE symbol `ABDL` and ISIN `INE552Z01027`. Annual-report PDF direct retrieval failed; no IEPF conclusion is drawn from it. |
| **SEC-0113 / VFS-0135** | BIRLA CORPORATION LIMITED | **CONFLICT — source misattribution corrected** | The previously linked NSE PDF `AR_32219_BSL_2025_2026...` is BSL Limited, CIN `L24302RJ1970PLC002266`, NSE symbol BSL and BSE scrip 514045. It is not Birla Corporation. The CIN value in SEC-0113 is now explicitly an unverified candidate; the incorrect supporting source is withdrawn. Birla Corporation's official annual-report page links its FY2025-26 report, but direct PDF retrieval failed. |

## Source evidence

1. **Allied Blenders and Distillers Limited — NSE-filed BRSR, FY2025-26**, filed 12-Jun-2026, page 2: exact name, CIN, and BSE/NSE listing.
   https://nsearchives.nseindia.com/corporate/ABDINDIA_12062026223756_SE_Intimation_-_BRSR_sd.pdf#page=3
2. **Allied Blenders and Distillers Limited — NSE integrated filing**, 14-May-2026: BSE 544203, NSE ABDL, ISIN INE552Z01027.
   https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_157810_14052026235716_iXBRL_WEB.html
3. **NSE annual-report PDF previously attached to Birla Corporation**, inspected cover page and contents: it identifies BSL Limited, CIN L24302RJ1970PLC002266, NSE BSL and BSE 514045. Its IEPF section reports BSL Limited's transfers and balances; those figures are not attributable to Birla Corporation.
   https://nsearchives.nseindia.com/annual_reports/AR_32219_BSL_2025_2026_A_2896249_26102026120738.pdf
4. **Birla Corporation Limited — official annual-report page and company profile.** The annual-report page links FY2025-26 PDF; direct retrieval was blocked. The company profile describes incorporation as Birla Jute Manufacturing Company Limited in 1919 and renaming in 1998.
   https://birlacorporation.com/annual-report.html
   https://birlacorporation.com/investors/annual-reports/annual_reports_25_26.pdf
   https://birlacorporation.com/company-profile.html

## Structural validation

- Security-history register: **139 data rows, 14 columns, 139 unique record IDs, no duplicate record IDs**.
- The register currently covers **85 distinct VARTA issuer IDs**; this is not a count of fully reconciled security histories.
- Both corrections preserve the existing record IDs and do not add rows.
- No investor PII, folios, PAN, Aadhaar, bank/demat identifiers or restricted attachments were copied.

## Next actions

- Retrieve the correct Birla Corporation annual report and current MCA/exchange/depository evidence before verifying SEC-0113.
- Inspect Allied Blenders' annual report through an accessible issuer route; then capture the IEPF and RTA sections.
- Continue security-history reconciliation in record-ID order, prioritising candidate identifiers and conflicts. Do not promote an ISIN, CIN or old physical certificate crosswalk based only on name similarity.
