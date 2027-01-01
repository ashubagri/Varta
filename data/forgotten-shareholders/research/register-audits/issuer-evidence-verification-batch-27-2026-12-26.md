# Issuer evidence verification — batch 27 (VFS-0127 to VFS-0131)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Five existing current-issuer records. No new issuer rows or cohorts added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0127 — AKSHAR SPINTEX LIMITED** | **VERIFIED — current identity/RTA and no FY2025-26 IEPF transfer** | FY2025-26 annual report confirms CIN L17291GJ2013PLC075677, BSE 541303, NSE AKSHAR and Bigshare RTA. ₹36,333.59 FY2023-24 dividend remained unclaimed; IEPF-2 filed; no shares/dividend required transfer during FY2025-26. | Obtain IEPF-2 filing receipt and current MCA/depository master. |
| **VFS-0128 — THE SANDESH LIMITED** | **VERIFIED — current identity/RTA and FY2025-26 IEPF transfer** | Annual report confirms CIN L22121GJ1943PLC000183, MCS RTA, ₹1,54,285 FY2017-18 dividend and 6,194 shares transferred to IEPF. Separately, 3,150 shares from the unclaimed suspense account were transferred; 300 shares released to one claimant. | Obtain separate IEPF-4 and depository receipts for the two distinct cohorts. |
| **VFS-0129 — COHANCE LIFESCIENCES LIMITED** | **VERIFIED — current name/CIN/security and IEPF transfer** | Annual report and MGT-7 confirm current name (formerly Suven Pharmaceuticals), CIN L24299MH2018PLC422236, NSE COHANCE, BSE 543064, ISIN INE03QK01018, KFin RTA. FY2025-26 transfer: ₹6,19,168 dividend and 72,367 shares. | Obtain IEPF-4 receipt and depository corporate-action confirmation. |
| **VFS-0130 — MAHINDRA & MAHINDRA FINANCIAL SERVICES LIMITED** | **VERIFIED — current identity/RTA and detailed IEPF transfer data** | Annual report confirms CIN L65921MH1991PLC059642, BSE 532720, NSE M&MFIN, KFin RTA. FY2026: 5,921 shares transferred; 1,07,629 held by IEPF at 31-Mar-2026; 3,475 claimed. FY2017-18 dividend ₹12,43,340 transferred 04-Sep-2025; ₹5,89,099.50 remitted 24-Jul-2025. | FY2018-19 ₹10,75,412 was scheduled for transfer 23-Aug–21-Sep-2026; post-deadline completion receipt not located. |
| **VFS-0131 — APOLLO HOSPITALS ENTERPRISE LIMITED** | **VERIFIED — current identity/RTA and FY2025-26 IEPF transfer** | Annual report confirms CIN L85110TN1979PLC008035, BSE 508869, NSE APOLLOHOSP and Integrated Registry Management Services as RTA. FY2017-18: ₹2.61 million dividend and 38,137 shares transferred to IEPF. | FY2018-19 transfer due date 26-Oct-2026 has passed; post-deadline IEPF-4/depository receipt not located. |

## Source register — issuer-originated annual reports and returns

1. **Akshar Spintex Limited — FY2025-26 annual report**, page 61. Confirms legal name/CIN, BSE/NSE codes, Bigshare Services Private Limited as RTA, ₹36,333.59 unclaimed FY2023-24 dividend, IEPF-2 filing and no transfer required during FY2025-26.  
   https://nsearchives.nseindia.com/annual_reports/AR_32267_AKSHAR_2025_2026_U_8680774_04122026141108.pdf#page=61
2. **The Sandesh Limited — FY2025-26 annual report**, page 75. Confirms CIN and RTA; reports ₹1,54,285 and 6,194 shares transferred for FY2017-18. The same report separately reports 19 holders / 3,150 shares transferred from the unclaimed suspense account after one holder received 300 shares; this is a distinct table/cohort.  
   https://nsearchives.nseindia.com/annual_reports/AR_32231_SANDESH_2025_2026_A_6493975_27102026192359.pdf#page=75
3. **Cohance Lifesciences Limited — FY2025-26 annual report**, page 151. Confirms current/previous name, CIN, NSE/BSE identifiers, ISIN and ₹6,19,168 / 72,367-share IEPF transfer.  
   https://nsearchives.nseindia.com/annual_reports/AR_30685_COHANCE_2025_2026_A_19070825_26082026195427.pdf#page=151
4. **Cohance Lifesciences Limited — FY2025-26 Form MGT-7**, issuer-filed annual return. Confirms current legal name/CIN and KFin Technologies Limited as RTA.  
   https://www.cohance.com/wp-content/uploads/2026/08/Annual-Return_2026.pdf#page=1
5. **Mahindra & Mahindra Financial Services Limited — FY2025-26 Integrated Annual Report**, page 180. Confirms CIN, BSE/NSE codes, RTA and detailed IEPF transfer/holding/claim data.  
   https://nsearchives.nseindia.com/annual_reports/AR_29455_M%26MFIN_2025_2026_A_14497256_25062026233609.pdf#page=180
6. **Apollo Hospitals Enterprise Limited — FY2025-26 annual report**, page 158. Confirms CIN, BSE/NSE identifiers, RTA, FY2017-18 transfer of ₹2.61 million and 38,137 shares, and the FY2018-19 due date of 26-Oct-2026.  
   https://www.apollohospitals.com/sites/default/files/2026-08/annual-report_2025-26_0.pdf#page=158

## Register corrections made

- **VFS-0127:** recorded that no FY2025-26 transfer was required; retained ₹36,333.59 as unclaimed dividend, not as an IEPF transfer.
- **VFS-0128:** separated the 6,194-share FY2017-18 IEPF transfer from the distinct 3,150-share suspense-account transfer; no double-counting.
- **VFS-0129:** updated former/current name chain, CIN, BSE/NSE/ISIN, RTA and FY2025-26 IEPF amount/shares.
- **VFS-0130:** added annual-report counts, amounts and dates; kept the FY2018-19 transfer as scheduled, not completed.
- **VFS-0131:** added annual-report identity/RTA and FY2017-18 transfer; kept FY2018-19 post-deadline completion open.

## Privacy and validation

- No individual shareholder names, folios, PANs, bank details or other claimant PII were copied into the public register.
- Issuer register remains **136 data rows / 18 columns**; every row has 18 fields and all present VARTA IDs are unique.
- Only VFS-0127 through VFS-0131 were edited in this batch.
- No new issuer/cohort, no main-branch write, no merge and no deployment.
- **Batch 27 is not full issuer verification.** Continue VFS-0132 onward; obtain IEPF-4/depository receipts for scheduled or reported transfers and verify current MCA/RTA data.
