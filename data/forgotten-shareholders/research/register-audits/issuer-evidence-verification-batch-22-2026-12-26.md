# Issuer evidence verification — batch 22 (VFS-0096 and VFS-0106)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Two existing records found in the tail of the non-ID-sorted CSV. No new issuer rows were added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0096 — BHUVAN TRIPURA INDUSTRIES LTD.** | **CONFLICT — CSE/SEBI status and identifier crosswalk** | CSE database lists scrip 012053, De-listed, listing 20-Jan-1995; CSE 23-Mar-2023 notice serial 25. SEBI's ISIN directory lists INE030901016 / ACTIVE and previous ISIN INE604B01027. SEBI's 2001 demat circular lists the company for compulsory demat; a separate 2001 settlement annexure row 1054 has a blank ISIN. | Reconcile CSE scrip 012053 to the ISIN lifecycle; CIN L91110GJ1993PLC020268 remains secondary-only. |
| **VFS-0106 — CILSON ORGANICS LTD.** | **PARTIALLY VERIFIED — legal identity corroborated; exchange status dated** | MCA's official 1988 registration list records CILSON ORGANICS LIMITED, CIN U15130BR1988PLC002834, incorporated 20-Jan-1988. CSE's 2014 profile records scrip 13326, listing 02-Mar-1997, SUSPENDED/non-compliant and CIN=NA. CSE's 23-Mar-2023 notice lists scrip 13326 at serial 36 in its group delisting notice. | No issuer-specific effective delisting order, current CSE status, current MCA master, ISIN/depository, RTA or IEPF verified. |

## Source register — authority, date and limitations

1. **CSE — Company Database**, page 310, Bhuvan Tripura Industries Ltd. Records scrip 012053, status De-listed, paid-up capital ₹150,000,000 and listing date 20-Jan-1995. CSE notes that the information reflects the latest data available to the Exchange and errors/omissions are regretted.  
   https://www.cse-india.com/listi/database/310
2. **CSE — Notice CSE/LD/15801/2023**, 23-Mar-2023, page 1, serial 25. Lists Bhuvan Tripura Industries Ltd., scrip 12053, among 217 companies being delisted under Rule 21(2)(b). This is a delisting notice, not proof of dissolution or share extinguishment.  
   https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1
3. **SEBI — ISIN directory, B**. Lists Bhuvan Tripura Industries Limited / current ISIN INE030901016 / ACTIVE and previous ISIN INE604B01027. This is a registry field, not proof of live trading or a direct CSE scrip crosswalk.  
   https://www.sebi.gov.in/isin/isin_b.html
4. **SEBI — Circular CIR/05/2001**, compulsory trading in dematerialised form from 26-Mar-2001. Includes Bhuvan Tripura Industries Ltd. at serial 281. The circular list supports demat eligibility but does not itself state the ISIN.  
   https://www.sebi.gov.in/cis/circulars/2001/CIR05FITTC2001A.html
5. **SEBI — Annexure 5, TFT to NRS settlement list**, row 1054/page 34, Bhuvan Tripura Industries Ltd., circular date 26-Dec-2001. The ISIN field is blank in this row; it is not a usable ISIN mapping.  
   https://www.sebi.gov.in/sebi_data/commondocs/ann5mast_p.pdf#page=34
6. **MCA — List of Companies/LLPs registered during 1988**, page 16, entry 907. Records CILSON ORGANICS LIMITED, CIN U15130BR1988PLC002834, registration date 20-Jan-1988.  
   https://www.mca.gov.in/Ministry/pdf/llpreg_1988.pdf#page=16
7. **CSE — SEBI-directed listed-company disclosure**, page 420, lines 351–361. Records CILSON ORGANICS LTD, scrip 13326, CIN=NA, initial listing 02-Mar-1997, SUSPENDED/non-compliant, paid-up capital ₹160,192,000 and Patna registered-office address.  
   https://www.cse-india.com/listi/company/420
8. **CSE — Notice CSE/LD/15801/2023**, 23-Mar-2023, page 2, serial 36. Lists Cilson Organics Ltd., scrip 13326, among 217 companies being delisted under Rule 21(2)(b). The notice does not state an issuer-specific effective exit date.  
   https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2

## Register corrections made

- **VFS-0096:** added the SEBI current/previous ISIN pair and 2001 demat eligibility record; corrected the earlier “blank ISIN” interpretation by distinguishing the current ISIN directory from the separate settlement annexure row whose ISIN field is blank. The CSE-to-ISIN bridge remains unresolved.
- **VFS-0106:** added MCA historical CIN evidence and CSE's dated suspended/non-compliant profile plus 2023 group delisting notice; did not infer a current delisted or dissolved legal status.

## Register ID-integrity exception

The current full-file scan shows 136 data rows and 136 unique IDs, with VFS-0105 absent and VFS-0137 present. VFS-0096 is present at the tail of the physical CSV and is audited in this batch. No row was fabricated and no ID was renumbered. The CSV's physical row order is not a reliable proxy for VFS ID order.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 present VARTA IDs are unique.
- Only VFS-0096 and VFS-0106 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 22 is not full issuer verification.** Continue VFS-0107 onward; reconcile VFS-0105 and review VFS-0137 separately after the 001–136 sequence.
