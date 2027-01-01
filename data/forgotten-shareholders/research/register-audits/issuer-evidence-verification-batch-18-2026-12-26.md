# Issuer evidence verification — batch 18 (VFS-0086 to VFS-0090)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Five existing issuer records in VFS ID order. No new issuers/cohorts or features added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0086 — B C L TRANSPORT FINANCE LTD.** | **PARTIALLY VERIFIED — MCA name/registration only** | MCA Kolkata defaulting-company list records BCL Transport Finance Limited, registration no. 32553. The existing CSE scrip 29460 lead could not be matched to a CSE company record in this pass. The 2023 CSE notice serial 16 is B T W Industries Ltd., scrip 12031—not BCL Transport Finance. | CIN, scrip 29460, exchange status and current legal status remain unverified. Corrected the false notice attribution. |
| **VFS-0087 — B T W INDUSTRIES LTD.** | **CONFLICT — CSE listing-date discrepancy** | CSE current database lists scrip 012031 De-listed, listing date 04-Sep-1992. CSE's 2014 profile gives 06-Sep-1992. CSE's 23-Mar-2023 notice lists the issuer/scrip at serial 16. | Reconcile the two listing dates; obtain issuer-specific final exit/appeal and current legal status. |
| **VFS-0088 — BAGRI MINERALS AND CHEMICALS LTD.** | **PARTIALLY VERIFIED — separate CSE and Ahmedabad exchange records** | CSE database lists scrip 012056 De-listed, listing 30-Mar-1995; 2023 notice serial 17. SEBI's 18-Mar-2016 order independently says the company's shares were listed on Ahmedabad Stock Exchange and imposed a conditional market-access restraint until SCORES authentication and grievance redressal. | CIN history conflicts across secondary sources. Verify Ahmedabad security/exit and later SEBI compliance; do not merge CSE and Ahmedabad lines. |
| **VFS-0089 — BALAJI STEEL TUBES AND PIPES LTD.** | **PARTIALLY VERIFIED** | CSE database lists scrip 012089 De-listed, listing 17-Nov-1994; 2023 notice serial 18. MCA-hosted ROC Kanpur list dated 30-Aug-2018 records exact company name and CIN U01403UP1992PLC014751. | Current MCA status, any strike-off/restoration, ISIN, RTA and successor remain open. Secondary strike-off/former-name claims are not adopted. |
| **VFS-0090 — BARAR VANSPATI LTD.** | **PARTIALLY VERIFIED** | CSE database lists scrip 012090 De-listed, listing 17-Feb-1992; 2023 notice serial 19; CSE Z-category list records a historical address. | No CIN, ISIN, current MCA legal status, successor or RTA verified. |

## Source register — authority, date and limitations

1. **MCA — Kolkata Defaulting Companies list**, page 22. Records BCL Transport Finance Limited, registration number 32553. This is a historical defaulting-company record, not a certified current company master.  
   https://www.mca.gov.in/Ministry/Defaultingcomp/KOLKATA.pdf#page=22
2. **CSE — Company Database**, page 220. Records B T W Industries Ltd., scrip 012031, status De-listed, paid-up capital ₹342,750,000 and listing date 04-Sep-1992; Bagri Minerals and Chemicals Ltd., scrip 012056, status De-listed, paid-up capital ₹72,001,000 and listing date 30-Mar-1995; Balaji Steel Tubes and Pipes Ltd., scrip 012089, status De-listed, paid-up capital ₹64,083,100 and listing date 17-Nov-1994. CSE says database fields reflect latest data available to the Exchange and errors/omissions are regretted.  
   https://www.cse-india.com/listi/database/220
3. **CSE — Company Database**, page 240. Records Barar Vanspati Ltd., scrip 012090, status De-listed, paid-up capital ₹34,900,000 and listing date 17-Feb-1992.  
   https://www.cse-india.com/listi/database/240
4. **CSE — Listed-company profile**, page 220. Records B T W Industries Ltd., scrip 12031, initial listing date 06-Sep-1992. This differs from the current database date 04-Sep-1992.  
   https://www.cse-india.com/listi/company/220
5. **CSE — Notice CSE/LD/15801/2023**, 23-Mar-2023, page 1. Serial 16 is B T W Industries Ltd. (scrip 12031), serial 17 Bagri Minerals and Chemicals Ltd. (scrip 12056), serial 18 Balaji Steel Tubes and Pipes Ltd. (scrip 12089), and serial 19 Barar Vanspati Ltd. (scrip 12090). The notice is a delisting notice, not company dissolution or share extinguishment.  
   https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1
6. **SEBI — Order WTM/RKA/EFD/38/2016**, 18-Mar-2016, in respect of Bagri Minerals and Chemicals Limited. The order identifies the Mumbai registered office, states that shares were listed on Ahmedabad Stock Exchange and records a conditional restraint following failure to obtain SCORES authentication and redress three pending complaints. This is not a current restraint-status check.  
   https://www.sebi.gov.in/sebi_data/attachdocs/1458307507867.pdf
7. **MCA-hosted ROC Kanpur company list**, 30-Aug-2018, page 33. Records BALAJI STEEL TUBES AND PIPES LIMITED, CIN U01403UP1992PLC014751. This is a dated ROC list, not a current company master or strike-off order.  
   https://www.mca.gov.in/Ministry/pdf/ROCKanpurFinal_30082018.pdf#page=33
8. **CSE — Z-category list**, historical entry for Barar Vanspati Ltd., scrip 12090. The address is an exchange-published historical observation, not proof of legal identity/CIN.  
   https://www.cse-india.com/upload/download/List%20of%20Z%20Category%20Companies%20to%20be%20delisted%20from%20CSE.html

## Register corrections made

- **VFS-0086:** corrected the false CSE 2023 notice serial-16 attribution; serial 16 belongs to B T W Industries, not BCL Transport Finance. Kept scrip 29460 unverified.
- **VFS-0087:** added direct CSE current database and 2014 profile evidence; preserved the two-day listing-date discrepancy.
- **VFS-0088:** strengthened CSE/SEBI evidence and kept separate exchange lines and secondary CIN conflict explicit.
- **VFS-0089:** added direct CSE/2023 notice and MCA-hosted ROC Kanpur CIN evidence; did not adopt secondary strike-off status.
- **VFS-0090:** added direct CSE database and 2023 notice evidence; no CIN inferred.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 VARTA IDs are unique.
- Only VFS-0086 through VFS-0090 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 18 is not full issuer verification.** Continue VFS-0091 onward; obtain current MCA status, final exchange orders, CIN/ISIN crosswalks, RTA and IEPF evidence.
