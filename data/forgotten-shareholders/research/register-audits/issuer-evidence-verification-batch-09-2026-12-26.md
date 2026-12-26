# Issuer evidence verification — batch 09 (VFS-0041 to VFS-0045)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Five existing issuer records in VFS ID order. No new issuers/cohorts or features added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0041 — NAISARGIK AGRITECH (INDIA) LTD.** | **CONFLICT — ISIN** | MCA historical Plantation Companies register supports CIN L01119GJ1994PLC023336; SEBI's 14-Sep-1999 notice lists the exact issuer name. Existing BSE notice reference 20231121-33 supports compulsory delisting of BSE scrip 531365 effective 23-Nov-2023. SEBI ISIN directory lists INE425001018, while secondary market data reports INE360M01015. | Preserve the ISIN conflict. Obtain complete BSE delisting/exit documents and NSDL/CDSL original ISIN lifecycle; current liquidation/dissolution status remains open. |
| **VFS-0042 — NATURO PEST LTD.** | **PARTIALLY VERIFIED** | MCA official registration compilation records NATURO-PEST LIMITED, CIN L24231GJ1992PLC018431, registered 15-Oct-1992. MCA Ahmedabad director-associated register also links that CIN/name. SEBI's 1999 notice lists NATURO PEST LTD. | Strong legal-name/CIN candidate, but certified current master/name-history and exact notice-issuer crosswalk remain to be closed. No scrip, ISIN, current status, RTA or IEPF verified. |
| **VFS-0043 — NAVAKKARAJ SPINNERS LTD.** | **CONFLICT — spelling** | SEBI's 1999 notice spells NAVAKKARAJ SPINNERS LTD.; SEBI's official 2009 section 11B company list spells NAVAKKARAI SPINNERS LTD. | Secondary CIN U17111TZ1995PLC005750 is not promoted. Preserve both primary spellings until certified MCA name/CIN history proves continuity. |
| **VFS-0044 — PAPPILON EXPORTS LTD.** | **PARTIALLY VERIFIED** | MCA's official EES director/company list associates PAPPILON EXPORTS LIMITED with CIN U29262TZ1989PLC002479. SEBI's 1999 notice lists PAPPILON EXPORTS LTD.; SEBI's director-order index has an associated company-name entry. | MCA director-associated list is not a certified incorporation/current master. No scrip, ISIN, current legal status, RTA or IEPF verified. |
| **VFS-0045 — PASHUPATI CABLES LTD.** | **PARTIALLY VERIFIED — legal identity candidate** | MCA's official 1994 registration list, entry 4866/page 93, records PASHUPATI CABLES LTD., CIN U31300MH1994PLC076819, registration 25-Feb-1994. SEBI's 1999 notice independently lists PASHUPATI CABLES LTD. | No primary exchange admission, scrip, ISIN or current status record retrieved. The U-prefix CIN and SEBI notice inclusion are not enough to infer whether this exact entity had an exchange-listed security. |

## Source register — authority, date and limitations

1. **MCA — Plantation Companies register**, entry for Naisargik Agritech (India) Ltd. Supports the CIN candidate.  
   https://www.mca.gov.in/MCA21/dca/RegulatoryRep/pdf/Plantation_Companies.pdf
2. **BSE — Notice 20231121-33**, as recorded in the register. Supports compulsory delisting of Naisargik Agritech India Ltd., scrip 531365, effective 23-Nov-2023. Obtain the complete operative notice and exit/fair-value notice before finalizing the event.
   https://www.bseindia.com/markets/MarketInfo/DispNewNoticesCirculars?page=20231121-33
3. **SEBI — ISIN directory, N**. Lists Naisargik Agritech (India) Ltd. / INE425001018. The secondary candidate INE360M01015 is not promoted; depository lifecycle reconciliation remains required.  
   https://www.sebi.gov.in/isin/isin_n.html
4. **MCA — official company registration compilation**, page 50, entry 1888. Records NATURO-PEST LIMITED, CIN L24231GJ1992PLC018431, registration 15-Oct-1992.  
   https://www.mca.gov.in/bin/dms/getdocument?mds=BcuSCd0nD3i8Z8peFTNNmQ%253D%253D&type=download#page=50
5. **MCA — Ahmedabad disqualified-director register**, page 3. Associates the same Naturo-Pest CIN/name with director entries. This is an official company-linked record, not a current company master. Personal details are not copied.  
   https://www.mca.gov.in/Ministry/pdf/DisqualifiedDirectorsAhmedabadSearchable12092017.pdf#page=3
6. **SEBI — Vanishing Companies, Public Notice**, 14-Sep-1999. Includes Naisargik Agritech (India) Ltd., Naturo Pest Ltd., Navakkaraj Spinners Ltd., Pappilon Exports Ltd. and Pashupati Cables Ltd. The exact strings are preserved.  
   https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
7. **SEBI — List of Companies Against Which Orders Have Been Passed u/s 11B**, as at 30-Apr-2009. Uses NAVAKKARAI SPINNERS LTD., differing from the 1999 notice's NAVAKKARAJ spelling.  
   https://www.sebi.gov.in/pmd/debarredco1.html
8. **MCA — EES companies list**, page 154. Associates PAPPILON EXPORTS LIMITED with CIN U29262TZ1989PLC002479 in a director/company record. This is not a certified incorporation certificate or current master.  
   https://www.mca.gov.in/LLP/dca/EES_Companies_List/DIRLIST6_01050000_01300000.pdf#page=154
9. **MCA — List of Companies/LLPs registered during 1994**, page 93, entry 4866. Records PASHUPATI CABLES LTD., CIN U31300MH1994PLC076819, registration date 25-Feb-1994.  
   https://www.mca.gov.in/Ministry/pdf/llpreg_1994.pdf#page=93

## Register corrections made

- **VFS-0041:** recorded MCA/BSE/SEBI evidence and preserved the competing ISINs; no liquidation/dissolution inference.
- **VFS-0042:** replaced the secondary directory as the principal CIN lead with MCA official registration and director-associated records.
- **VFS-0043:** preserved both exact SEBI spellings and quarantined the secondary CIN candidate.
- **VFS-0044:** added the MCA official director-associated CIN/name record with its limited scope.
- **VFS-0045:** added the exact MCA legal name/CIN/date and retained the unresolved exchange-security question.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 VARTA IDs are unique.
- Only VFS-0041 through VFS-0045 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 09 is not full issuer verification.** Continue with VFS-0046 onward; resolve current legal status, exchange/security lifecycle, RTA and IEPF gaps.
