# Issuer evidence verification — batch 28 (VFS-0132 to VFS-0137)

**Checked:** 26 December 2026 (IST)  
**Scope:** Final six existing rows in the 136-row issuer-verification register. No new rows, issuers or cohorts added.  
**Working branch:** `issuer-evidence-verification-batch-01-2026-12-26`; main remains unchanged.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0132 — PONNI SUGARS (ERODE) LIMITED** | **VERIFIED — issuer identity, exchange codes, RTA and FY2025-26 IEPF events** | FY2025-26 issuer-filed annual report confirms CIN `L15422TN1996PLC037200`, NSE `PONNIERODE`, BSE `532460`, and Cameo Corporate Services Ltd as RTA. It reports ₹1.83 lakh FY2017-18 dividend for 2,400 shareholders transferred on 04-Sep-2025; separately 6,652 shares for 114 holders transferred on 29-Sep-2025. | FY2018-19 dividend/shares were scheduled for August 2026; obtain post-deadline IEPF-4 and depository receipts before marking completion. |
| **VFS-0133 — ALLIED BLENDERS AND DISTILLERS LIMITED** | **PARTIALLY VERIFIED — BRSR and exchange filing confirm issuer/security identity** | NSE-filed FY2025-26 BRSR confirms legal name, CIN `L15511MH2008PLC187368`, and NSE/BSE listing. NSE integrated filing confirms BSE `544203`, NSE `ABDL`, ISIN `INE552Z01027`. | FY2025-26 annual-report PDF direct retrieval failed in this pass; no IEPF transfer/no-transfer conclusion or RTA assertion made from the inaccessible report. |
| **VFS-0134 — ACC LIMITED** | **PARTIALLY VERIFIED — current identity/security confirmed; former-name discrepancy preserved** | SEBI 2022 Letter of Offer confirms CIN `L26940MH1936PLC002515`, former name ACC Cements Limited, current name ACC Limited, BSE `500410`, NSE `ACC`, ISIN `INE012A01025`, and no trading suspension at that filing date. | A separately captured SEBI 2017 source uses “The Associated Cement Companies Limited” as former name. Certified ROC name-history is required to reconcile the difference. |
| **VFS-0135 — BIRLA CORPORATION LIMITED** | **CONFLICT — wrong issuer annual report removed from evidence chain** | The previously linked NSE PDF `AR_32219_BSL_2025_2026...` is actually **BSL Limited**, CIN `L24302RJ1970PLC002266`, NSE `BSL`, BSE `514045`; it is not Birla Corporation. Its ₹34,14,704.55 IEPF figure and share count must not be attributed to Birla Corporation. Birla Corporation's official annual-report page links its FY2025-26 PDF, but direct retrieval failed. Its official profile states it was incorporated as Birla Jute Manufacturing Company Limited in 1919 and renamed Birla Corporation Limited in 1998. | Retrieve and inspect the correct Birla Corporation annual report; verify CIN, security identifiers, RTA and IEPF data from the correct issuer/MCA/exchange sources. |
| **VFS-0136 — INFOSYS LIMITED** | **VERIFIED — issuer identity, KFin RTA and FY2025-26 IEPF flows** | FY2025-26 Integrated Annual Report confirms CIN `L85110KA1981PLC013115`, KFin Technologies Ltd as RTA, ₹6,12,63,126 dividend and 7,23,720 corresponding shares transferred to IEPF. It separately reports ₹3,39,64,248 dividend on shares already held by IEPF; share transfers of 82,811 (10-Oct-2025), 6,34,785 (09-Jan-2026) and 6,124 (20-Mar-2026); 1,20,193 shares reclaimed; and 14,35,117 shares held by IEPF at 31-Mar-2026. | Obtain IEPF-4 and depository confirmations for the transfer batches; preserve distinction between transfer quantity and year-end balance. |
| **VFS-0137 — BLUE DIAMOND SECURITIES AND FINANCE LTD** | **PARTIALLY VERIFIED — CSE/SEBI identifiers and RBI NBFC cancellation; legal status/certificate bridge open** | CSE record lists scrip `12083` and De-listed status; SEBI Annexure lists ISIN `INE454C01017`; FIU India government record previously inspected supplies candidate CIN `U67120WB1994PLC063672`. RBI's 14-May-2026 release lists same issuer/address, NBFC CoR `05.01913`, issued 30-Apr-1998 and cancelled by order 07-Apr-2026. | RBI NBFC CoR cancellation is not company dissolution or equity extinguishment. Obtain current MCA master, issuer-specific CSE exit order and depository/RTA proof of any old physical-certificate-to-ISIN link. |

## Primary-source register

1. **Ponni Sugars (Erode) Limited — FY2025-26 Annual Report**, issuer filing to NSE dated 27-May-2026. Cover letter identifies NSE `PONNIERODE` and BSE `532460`; printed page 2 identifies Cameo Corporate Services Ltd as RTA; printed page 60 / PDF page 62 details IEPF transfers.  
   https://nsearchives.nseindia.com/annual_reports/AR_29281_PONNIERODE_2025_2026_A_5972534_27052026120531.pdf#page=63

2. **Allied Blenders and Distillers Limited — FY2025-26 BRSR**, NSE filing dated 12-Jun-2026, page 2; and NSE integrated filing dated 14-May-2026. The annual-report PDF is indexed by NSE but its direct opening returned an internal retrieval error in this pass.  
   https://nsearchives.nseindia.com/corporate/ABDINDIA_12062026223756_SE_Intimation_-_BRSR_sd.pdf#page=3  
   https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_157810_14052026235716_iXBRL_WEB.html  
   https://nsearchives.nseindia.com/annual_reports/AR_29386_ABDL_2025_2026_A_12967305_12062026224123.pdf

3. **ACC Limited — SEBI Letter of Offer**, August 2022, PDF page 26. Confirms CIN, ACC Cements Limited as original name, current name, BSE/NSE identifiers and ISIN. The older SEBI 2017 former-name discrepancy remains unresolved.  
   https://www.sebi.gov.in/sebi_data/commondocs/aug-2022/ACC%20Limited_Letter%20of%20Offer_p.pdf#page=27

4. **Birla Corporation Limited — official FY2025-26 Annual Report landing page and linked PDF.** Direct PDF retrieval was blocked. **Incorrect prior NSE source**:  
   https://birlacorporation.com/annual-report.html  
   https://birlacorporation.com/investors/annual-reports/annual_reports_25_26.pdf  
   **Incorrect source identified and withdrawn from this issuer:**  
   https://nsearchives.nseindia.com/annual_reports/AR_32219_BSL_2025_2026_A_2896249_26102026120738.pdf  
   That PDF's own cover page identifies BSL Limited, CIN `L24302RJ1970PLC002266`, NSE symbol BSL and BSE scrip 514045. Its IEPF figures belong to BSL Limited, not Birla Corporation.

5. **Infosys Limited — Integrated Annual Report 2025-26**, issuer filing dated 29-May-2026. PDF pages 119–120 (printed pages 151–152) detail IEPF remittances, share-transfer dates/quantities, claims and year-end IEPF-held balance; PDF page 127 confirms CIN; PDF pages 121–122 identify KFin Technologies Limited as RTA.  
   https://nsearchives.nseindia.com/annual_reports/AR_29297_INFY_2025_2026_A_8985010_29052026200926.pdf#page=121

6. **Blue Diamond Securities & Finance Ltd — RBI Press Release**, 14-May-2026, table entry 42: same issuer/address, CoR number, issue date and cancellation-order date.  
   https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=62735  
   **Other retained primary leads:** CSE company database scrip 12083 / De-listed; SEBI Annexure page 58 for ISIN; FIU India government list for candidate CIN.  
   https://www.cse-india.com/listi/database/310  
   https://www.sebi.gov.in/sebi_data/commondocs/chapter7anna_p.pdf#page=58  
   https://fiuindia.gov.in/pdfs/downloads/NonCompliantNBFC28022026.pdf#page=67

## Corrections and controls

- Corrected VFS-0135's wrong issuer-source attribution. No BSL Limited IEPF amount, share count, CIN or exchange code is carried into Birla Corporation's record.
- Expanded VFS-0132 and VFS-0136 using issuer-filed annual reports; transfer flows, claims and balances are kept separate.
- VFS-0133 remains partial because the annual-report PDF was not inspectable; no unsupported IEPF conclusion is made.
- VFS-0134's conflicting former-name descriptions remain visible pending certified ROC evidence.
- VFS-0137's NBFC registration cancellation is not treated as company dissolution or share extinguishment.
- No shareholder names, folios, PAN, Aadhaar, bank/demat identifiers or restricted attachments were copied.
- CSV structure remains 136 data rows, 18 columns and 136 unique IDs. VFS-0105 remains absent from the identifier sequence; no row was invented or renumbered.

## Next stage

The issuer-verification register's 136 existing rows have now been reviewed across 28 batches. This is **not** completion of the wider VARTA verification programme. Continue with security-history, successor/name events, IEPF issuer filings, RTA evidence, annual-report coverage and the remaining configured Finder registers. Publish the National Coverage Scorecard only after those registers have been reconciled. Main remains unchanged; PR remains Draft pending review and exact-head checks.
