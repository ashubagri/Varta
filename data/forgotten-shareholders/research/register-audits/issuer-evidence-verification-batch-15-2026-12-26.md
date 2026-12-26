# Issuer evidence verification — batch 15 (VFS-0071 to VFS-0075)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Five existing issuer records in VFS ID order. No new issuers/cohorts or features added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0071 — A C E LABORATORIES LTD.** | **PARTIALLY VERIFIED** | CSE's official 2014 SEBI-directed listed-company disclosure records scrip 11064, initial listing 21-Oct-1993, SUSPENDED/non-compliant status and CIN=NA. CSE notice dated 23-Mar-2023 includes scrip 11064 in 217 companies being delisted under Rule 21(2)(b). | Secondary CIN L74899DL1993PLC055868 and BSE scrip 531940 remain unverified. Obtain issuer-specific final exit order and any appeal/revocation. |
| **VFS-0072 — A R M POLYMERS LTD.** | **PARTIALLY VERIFIED** | CSE's 2014 disclosure records scrip 11077, initial listing 07-Aug-1994, SUSPENDED/non-compliant status and CIN=NA. CSE's 23-Mar-2023 notice includes scrip 11077 in the 217-company delisting notice. | CIN L24110GJ1994PLC023947 remains secondary-only. Final exit/appeal and any other exchange/ISIN history remain open. |
| **VFS-0073 — ABNER PHARMACEUTICALS LTD.** | **PARTIALLY VERIFIED** | CSE's 2014 disclosure records scrip 11160, initial listing 15-Jun-1994, SUSPENDED/non-compliant status and CIN=NA. CSE's 23-Mar-2023 notice includes scrip 11160 in the 217-company delisting notice. | CIN U51909DL1993PLC054770 remains secondary-only. Final exit/appeal and other exchange/ISIN history remain open. |
| **VFS-0074 — AIRCOMMAND AIRTECHNICS LTD.** | **PARTIALLY VERIFIED — SEBI outcome clarified** | CSE's 2014 disclosure records scrip 11086; current CSE database lists 011086 as De-listed; CSE's 2023 notice includes 11086. SEBI adjudication order dated 19-Nov-2019 records that all 17 SCORES complaints were disposed of and none remained pending at that order date; the show-cause notice was disposed of without penalty. The order explicitly distinguishes three complaints relating to Aircommand International Ltd. | Candidate BSE scrip 531699 and CIN U74899DL1993PLC055869 remain secondary-only. Current MCA status, ISIN and issuer-specific exit/appeal records remain open. |
| **VFS-0075 — ALEXCON EXTRUSIONS LTD.** | **PARTIALLY VERIFIED** | CSE's 2014 disclosure records scrip 11186, initial listing 27-Dec-1991 and SUSPENDED/non-compliant status. CSE's current database lists 011186 as De-listed; CSE's 23-Mar-2023 notice includes scrip 11186. | BSE scrip 522114 remains secondary-only; no CIN or ISIN verified. Current legal status and issuer-specific exit/appeal remain open. |

## Source register — authority, date and limitations

1. **CSE — Details of the listed companies**, disclosed in compliance with SEBI letter MRD/DSA/OW/3796/2014/1 dated 04-Feb-2014. Records A C E Laboratories Ltd. (11064), A R M Polymers Ltd. (11077), Abner Pharmaceuticals Ltd. (11160), Aircommand Airtechnics Ltd. (11086) and Alexcon Extrusions Ltd. (11186), including listing dates, 2014 trading status and in these entries CIN=NA. The page is a dated disclosure, not a current status register.  
   https://www.cse-india.com/listi/company
2. **CSE — Notice CSE/LD/15801/2023**, 23-Mar-2023. States 217 named companies are being delisted under Rule 21(2)(b) of the Securities Contracts (Regulation) Rules, 1957; specifically includes scrips 11064, 11077, 11160, 11086 and 11186. The notice does not itself establish company dissolution or extinguishment of shares.  
   https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf
3. **CSE — Company Database**, page 30. Lists AIRCOMMAND AIRTECHNICS LTD, scrip 011086, status De-listed, paid-up capital ₹15,25,64,000 and listing date 13-Aug-1993; and ALEXCON EXTRUSIONS LTD, scrip 011186, status De-listed, paid-up capital ₹7,29,51,000 and listing date 27-Dec-1991. CSE says its data reflects latest information available to the Exchange and errors/omissions are regretted.  
   https://www.cse-india.com/listi/database/30
4. **SEBI — Adjudication Order/AA/AR/2019-20/5568**, 19-Nov-2019, in respect of Aircommand Airtechnics Limited. The order records 17 complaints disposed of, none pending at the order date, and disposes of the show-cause notice without penalty. It also states that three complaints pertained to Aircommand International Ltd., not Aircommand Airtechnics Ltd.  
   https://www.sebi.gov.in/sebi_data/attachdocs/nov-2019/1574163109822.pdf

## Register corrections made

- **VFS-0071–0073:** added direct CSE scrip/listing/suspension evidence and the 23-Mar-2023 delisting notice; kept CIN candidates secondary-only.
- **VFS-0074:** added CSE scrip/delisting evidence and corrected the regulatory narrative using the final 2019 SEBI order; separated Aircommand International Ltd. complaints.
- **VFS-0075:** added CSE official scrip/listing/delisted status and 2023 notice; kept BSE scrip 522114 secondary-only.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 VARTA IDs are unique.
- Only VFS-0071 through VFS-0075 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 15 is not full issuer verification.** Continue VFS-0076 onward; resolve legal identity, current status, final exchange exit/appeal, CIN/ISIN, RTA and IEPF gaps.
