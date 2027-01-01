# IEPF issuer filing index — evidence correction batch 30

**Checked:** 26 December 2026 (IST)  
**Scope:** Correct existing IEPF-2/IEPF-4 aggregate evidence for VFS-0133, VFS-0135 and VFS-0136. No new issuer/form rows added.

## Corrections

| VARTA ID | Forms | Result | Register correction |
|---|---|---|---|
| **VFS-0133 — Allied Blenders and Distillers Limited** | IEPF-2 and IEPF-4 | **ACCESS BLOCKED / NOT VERIFIED** | The annual-report PDF URL was found but direct retrieval failed. The previous ₹43,901.40 unpaid-dividend balance and “no FY2025-26 transfer” statement are withdrawn until the actual report is inspected. The BRSR confirms issuer identity only. No IEPF absence conclusion is made. |
| **VFS-0135 — Birla Corporation Limited** | IEPF-2 and IEPF-4 | **CONFLICT — WRONG ISSUER SOURCE WITHDRAWN** | The previous ₹34,14,704.55 cumulative amount came from a report that is actually BSL Limited, not Birla Corporation. Both the amount and any associated share data are withdrawn from Birla Corporation. The correct Birla Corporation FY2025-26 annual report link is on its official site, but the PDF was not retrievable in this pass. CIN is downgraded to candidate pending primary confirmation. |
| **VFS-0136 — Infosys Limited** | IEPF-2 and IEPF-4 | **AGGREGATE DISCLOSURE VERIFIED; ORIGINAL MCA RECEIPTS NOT VERIFIED** | Updated the annual-report aggregates: ₹6,12,63,126 unclaimed dividend and 7,23,720 corresponding shares transferred in FY2025-26; separate ₹3,39,64,248 dividend/corporate benefits on shares already held by IEPF; transfer batches 82,811 + 6,34,785 + 6,124 = 7,23,720; 1,20,193 shares reclaimed; 14,35,117 held at year-end. The year-end balance is not the transfer quantity. |

## Evidence inspected

1. **Allied Blenders and Distillers Limited — NSE-filed FY2025-26 BRSR**, page 2, confirms company name, CIN and both listing exchanges. This does not supply an inspected IEPF report section.  
   https://nsearchives.nseindia.com/corporate/ABDINDIA_12062026223756_SE_Intimation_-_BRSR_sd.pdf#page=3

2. **Birla Corporation / BSL source mismatch.** The previously used NSE annual-report PDF cover page identifies BSL Limited, CIN `L24302RJ1970PLC002266`, not Birla Corporation. The BSL report's IEPF section belongs to BSL Limited and cannot support Birla Corporation. Birla Corporation's official site links a separate FY2025-26 report, but that PDF could not be inspected.  
   https://nsearchives.nseindia.com/annual_reports/AR_32219_BSL_2025_2026_A_2896249_26102026120738.pdf  
   https://birlacorporation.com/annual-report.html  
   https://birlacorporation.com/investors/annual-reports/annual_reports_25_26.pdf

3. **Infosys Limited — Integrated Annual Report 2025-26**, PDF pages 119–120 / printed pages 151–152, details IEPF dividend remittances, three share-transfer batches, claims and year-end IEPF-held balance. PDF pages 127 and 121–122 support CIN and KFin RTA.  
   https://nsearchives.nseindia.com/annual_reports/AR_29297_INFY_2025_2026_A_8985010_29052026200926.pdf#page=121

## Structural and integrity validation

- **164 data rows / 16 columns**.
- **82 distinct VARTA issuer IDs**.
- Exactly **82 IEPF-2** and **82 IEPF-4** rows.
- **164 unique issuer/form pairs**; no duplicate pair keys.
- 140 rows still have no issuer-specific original filing captured.
- The other rows with annual-report aggregate evidence still do **not** establish that the original MCA IEPF-2 or IEPF-4 filing receipt has been retrieved and verified.
- No investor-wise IEPF-4 attachments or personal shareholder data were accessed or copied.

## Next action

Continue issuer-by-issuer source retrieval for the 140 rows without original filing evidence. Use verified CIN to search MCA V3 VPD/GCC public documents and record filing title, date, SRN and access outcome. Keep annual-report aggregates distinct from original MCA receipts. Never infer “no filing” from a missing receipt or inaccessible PDF.
