# Issuer evidence verification — batch 16 (VFS-0076 to VFS-0080)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Five existing issuer records in VFS ID order. No new issuers/cohorts or features added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0076 — ANAND COTSPIN LTD.** | **CONFLICT — CSE/ISIN status** | CSE official database lists scrip 011095, status De-listed, listing date 19-Aug-1994, paid-up capital ₹7 crore. SEBI official ISIN directory lists INE532301012 / ACTIVE for the same issuer name. | Reconcile CSE delisting/exit and SEBI/NSDL/CDSL ISIN lifecycle. No CIN verified. |
| **VFS-0077 — ANKIT YARNS LTD.** | **CONFLICT — CSE/ISIN status; separate recovery completion** | CSE database lists scrip 011096, De-listed, listing date 01-Apr-1994. SEBI ISIN directory lists INE002101017 / ACTIVE. SEBI notice dated 07-Dec-2026 confirms Recovery Certificate 4382/2021 was completed after payment of the regulatory recovery amount. | Recovery certificate completion is not proof that investor grievances were resolved or any shareholder claim was paid. Reconcile CSE/ISIN status and locate later SCORES compliance records. |
| **VFS-0078 — ARIHANT THERMOWARE LTD.** | **CONFLICT — CSE/ISIN status and unresolved SEBI restriction** | CSE database lists scrip 011274, De-listed, listing date 28-Sep-1994. SEBI ISIN directory lists INE006601012 / ACTIVE. SEBI order dated 26-Aug-2016 records 11 complaints pending as of 24-Aug-2016 and prohibits market access until grievances were resolved. | No later revocation/compliance order located. Reconcile CSE/ISIN status and verify current SCORES grievance position. |
| **VFS-0079 — ASEAN INDUSTRIAL STRUCTURES LTD.** | **CONFLICT — CSE/ISIN status** | CSE database lists scrip 011139, De-listed, listing date 08-Jul-1996, paid-up capital ₹23.317 crore. SEBI ISIN directory lists INE403501013 / ACTIVE. | Reconcile exchange and depository records; CIN L27109GJ1995PLC027819 remains secondary-only. |
| **VFS-0080 — ASHA AGRO INDUSTRIES LTD.** | **CONFLICT — CSE/ISIN status** | CSE database lists scrip 011107, De-listed, listing date 28-Sep-1993, paid-up capital ₹5.2467 crore. SEBI ISIN directory lists INE009401014 / ACTIVE. | Reconcile exchange and depository records; CIN L01119UP1992PLC014140 remains secondary-only. |

## Source register — authority, date and limitations

1. **CSE — Company Database**, page 100, Anand Cotspin Ltd. The database labels scrip 011095 De-listed, gives paid-up capital ₹70,000,000 and listing date 19-Aug-1994. CSE notes the database reflects the latest data available to the Exchange and errors/omissions are regretted.  
   https://www.cse-india.com/listi/database/100
2. **CSE — Company Database**, page 80, Ankit Yarns Ltd. The database labels scrip 011096 De-listed, gives paid-up capital ₹41,253,100 and listing date 01-Apr-1994.  
   https://www.cse-india.com/listi/database/80
3. **CSE — Company Database**, page 110, Arihant Thermoware Ltd. The database labels scrip 011274 De-listed, gives paid-up capital ₹91,587,000 and listing date 28-Sep-1994.  
   https://www.cse-india.com/listi/database/110
4. **CSE — Company Database**, page 170, ASEAN Industrial Structures Ltd. The database labels scrip 011139 De-listed, gives paid-up capital ₹233,170,000 and listing date 08-Jul-1996; Asha Agro Industries Ltd. is listed as scrip 011107, De-listed, paid-up capital ₹52,467,000, listing date 28-Sep-1993.  
   https://www.cse-india.com/listi/database/170
5. **SEBI — ISIN directory, A**. Lists Anand Cotspin Ltd. / INE532301012 / ACTIVE; Ankit Yarns Limited / INE002101017 / ACTIVE; Arihant Thermoware Limited / INE006601012 / ACTIVE; ASEAN Industrial Structures Limited / INE403501013 / ACTIVE; Asha Agro Industries Ltd. / INE009401014 / ACTIVE. These are SEBI directory fields, not confirmation of live trading.  
   https://www.sebi.gov.in/isin/isin_a.html
6. **SEBI — Completion of Recovery Certificate No. 4382 of 2021 against Ankit Yarns Limited**, dated 07-Dec-2026. States that the certificate was completed after payment of the amount due under the certificate, which related to non-payment of penalty imposed by the adjudicating officer's 06-Jul-2017 order in the matter of failure to obtain SCORES authentication and redress investor grievances. This is regulatory recovery, not a shareholder claim payment.  
   https://www.sebi.gov.in/sebi_data/attachdocs/dec-2026/1796638509964_1.pdf
7. **SEBI — Order in the matter of Arihant Thermoware Limited**, WTM/RKA/EFD/DRA II/119/2016, dated 26-Aug-2016. Records 11 complaints pending as of 24-Aug-2016 and prohibits market access until the company resolves pending investor grievances. No later revocation/compliance outcome is located in this pass.  
   https://www.sebi.gov.in/sebi_data/attachdocs/1472444029859.pdf

## Register corrections made

- **VFS-0076:** added direct CSE database status and SEBI ISIN directory entry; retained the conflict.
- **VFS-0077:** added CSE status, SEBI ISIN and 07-Dec-2026 recovery-certificate completion; explicitly separated regulatory recovery from shareholder claims and grievance resolution.
- **VFS-0078:** added CSE status, SEBI ISIN and the 2016 SEBI market-access restriction; no later compliance is assumed.
- **VFS-0079:** added direct CSE status and SEBI ISIN; quarantined secondary CIN.
- **VFS-0080:** added direct CSE status and SEBI ISIN; quarantined secondary CIN.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 VARTA IDs are unique.
- Only VFS-0076 through VFS-0080 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 16 is not full issuer verification.** Continue VFS-0081 onward; reconcile CSE/SEBI/NSDL/CDSL security status, obtain CIN and current legal status, and verify RTA/IEPF evidence.
