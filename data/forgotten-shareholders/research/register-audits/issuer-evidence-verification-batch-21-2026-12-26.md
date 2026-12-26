# Issuer evidence verification — batch 21 (VFS-0101 to VFS-0104)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Four existing issuer records. VFS-0105 is absent from the register and was not fabricated or added. A later full-file re-scan confirmed VFS-0096 is present at the tail of the CSV and it is audited separately in batch 22.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0101 — CAUVERY SOFTWARE ENGINEERING SYSTEM LTD.** | **PARTIALLY VERIFIED** | CSE database lists scrip 013076, De-listed, listing 08-Sep-1993; CSE 23-Mar-2023 notice lists scrip 13076 at serial 31. | No CIN, ISIN, current MCA status, final exit/appeal, RTA or IEPF verified. |
| **VFS-0102 — CAWNPORE SUGAR WORKS LTD.** | **PARTIALLY VERIFIED — legal identity corroborated** | MCA's official registration list records CAWNPORE SUGAR WORKS LIMITED, CIN U15421UP1894PLC000019, registered 03-Apr-1894; MCA ROC Kanpur 2018 list repeats the exact CIN/name. CSE 2014 profile records scrip 13020, SUSPENDED/non-compliant, UPSE listing and 28-Feb-1997 date; current CSE database says De-listed and 26-Feb-1997; 2023 notice serial 32. | Reconcile the two CSE dates and current legal status. NCLT JHV Distilleries matter is not treated as a Cawnpore winding-up order. |
| **VFS-0103 — CHAIN IMPEX LTD.** | **PARTIALLY VERIFIED** | CSE database lists scrip 013059, De-listed, listing 05-Feb-1994; CSE 2023 notice serial 33. CSE 2014 profile gives CIN=NA and missing/zero listing date. | No CIN, ISIN, current legal status, RTA or IEPF verified. |
| **VFS-0104 — CHINAR EXPORTS LTD.** | **CONFLICT — CSE listing-date discrepancy** | CSE 2014 profile records scrip 13179, CIN=NA, SUSPENDED/non-compliant, listing 18-Jun-1994. Current CSE database records scrip 013179, De-listed, listing 16-Jun-1994. CSE 2023 notice serial 34 and Z-category list also reference the scrip. | Reconcile the two dates; no CIN/ISIN/current legal status verified. |

## Source register — authority, date and limitations

1. **CSE — Company Database**, page 370. Records CAUVERY SOFTWARE ENGINEERING SYSTEM LTD, scrip 013076, De-listed, paid-up capital ₹85,660,000, listing 08-Sep-1993; CAWNPORE SUGAR WORKS LTD, scrip 013020, De-listed, paid-up capital ₹3,600,000, listing 26-Feb-1997; CHAIN IMPEX LTD, scrip 013059, De-listed, paid-up capital ₹36,996,000, listing 05-Feb-1994.  
   https://www.cse-india.com/listi/database/370
2. **CSE — Listed-company disclosure**, page 420. Records CHINAR EXPORTS LTD, scrip 13179, CIN=NA, initial listing 18-Jun-1994, SUSPENDED/non-compliant status and registered office.  
   https://www.cse-india.com/listi/company/420
3. **CSE — Company Database**, page 420. Records CHINAR EXPORTS LTD, scrip 013179, De-listed, paid-up capital ₹99,800,000 and listing date 16-Jun-1994.  
   https://www.cse-india.com/listi/database/420
4. **CSE — Notice CSE/LD/15801/2023**, 23-Mar-2023, page 1. Serial 31: Cauvery Software Engineering System Ltd. / 13076; serial 32: Cawnpore Sugar Works Ltd. / 13020; serial 33: Chain Impex Ltd. / 13059; serial 34: Chinar Exports Ltd. / 13179. The notice is a CSE delisting notice, not company dissolution or share extinguishment.  
   https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1
5. **MCA — List of Companies/LLPs registered up to 1980**, page 3, entry 82. Records CAWNPORE SUGAR WORKS LIMITED, CIN U15421UP1894PLC000019, registration 03-Apr-1894.  
   https://www.mca.gov.in/Ministry/pdf/llpreg_1980.pdf#page=3
6. **MCA-hosted ROC Kanpur company list**, 30-Aug-2018, page 36, entry 2313. Repeats CAWNPORE SUGAR WORKS LIMITED, CIN U15421UP1894PLC000019. It is a dated ROC list, not a current master.  
   https://www.mca.gov.in/Ministry/pdf/ROCKanpurFinal_30082018.pdf#page=36
7. **NCLT order in CP(IB) No. 182 of 2019**, 2022, cited in the existing record in connection with JHV Distilleries. This proceeding is not treated as a winding-up order against Cawnpore Sugar Works Ltd.; no Cawnpore-specific order was located in this pass.  
   https://nclt.gov.in/sites/default/files/2022-08/CP%28IB%29%20No.%20182%20of%202019.pdf

## Register corrections made

- **VFS-0101:** added direct CSE scrip/listing/De-listed and 2023 notice evidence.
- **VFS-0102:** verified exact MCA CIN/name/date; added CSE/UPSE history and preserved the two-day listing-date difference; prevented a JHV Distilleries order from being attributed to Cawnpore.
- **VFS-0103:** added CSE database/2023 notice and retained CIN=NA/missing-date scope from the 2014 profile.
- **VFS-0104:** recorded the two CSE listing dates and current De-listed label; kept CIN=NA and no ISIN inference.

## Register ID-integrity exception

The register contains 136 data rows and 136 unique IDs, but the observed ID set is not contiguous: VFS-0105 is absent, while VFS-0137 is present. VFS-0096 is present in the current full-file snapshot and is audited in batch 22. No missing row was fabricated and no ID was renumbered. VFS-0137 remains a separate existing record to review after the 001–136 sequence.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 present VARTA IDs are unique.
- Only VFS-0101 through VFS-0104 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 21 is not full issuer verification.** Continue VFS-0106 onward; reconcile missing IDs, verify current legal status, final exchange orders, CIN/ISIN, RTA and IEPF.
