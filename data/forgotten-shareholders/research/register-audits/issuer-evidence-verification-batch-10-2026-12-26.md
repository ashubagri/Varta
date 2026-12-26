# Issuer evidence verification — batch 10 (VFS-0046 to VFS-0050)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Five existing issuer records in VFS ID order. No new issuers/cohorts or features added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0046 — PATLIPUTRA CREDIT & SECURITIES LTD.** | **CONFLICT — CIN variant** | MCA's official 1994 registration list, entry 165/page 4, records PATLIPUTRA CREDIT AND SECURITIES LIMITED, CIN U74899DL1994GOI056760, registration 01-Apr-1994. SEBI's 1999 notice and director-order index list the issuer name; a Lok Sabha DCA record also names it. | An earlier secondary L-prefix CIN claim conflicts with the official MCA registration record. Preserve the MCA value and resolve any later conversion through certified MCA history. No exchange scrip/ISIN verified. |
| **VFS-0047 — PREMIER AQUA FARMS LTD.** | **PARTIALLY VERIFIED** | SEBI's official ISIN directory lists PREMIER AQUA FARMS LIMITED / INE246301019 / ACTIVE. SEBI's 1999 notice and director-order index provide historical name references. | No CIN, exchange venue, current trading/legal status, RTA or IEPF evidence verified. ACTIVE is not proof of live trading. |
| **VFS-0048 — RAJGARH INVESTMENTS LTD.** | **PARTIALLY VERIFIED** | MCA's official 1987 registration list, entry 9371/page 151, records RAJGARH INVESTMENTS LIMITED, CIN L74992DL1987PLC028618, registration 15-Jul-1987. SEBI's 1999 notice independently lists the issuer name. | Secondary U-prefix CIN claims conflict with the official historical L-prefix registration record. Obtain certified current CIN/name history and exchange/security lifecycle; no ISIN verified. |
| **VFS-0049 — REALTIME FINLEASE LTD.** | **PARTIALLY VERIFIED** | SEBI's official Western Region vanishing-company list records REALTIME FINLEASE LTD., incorporation 29-Jul-1991 and issue size ₹3.75 crore. SEBI's 1999 notice also lists the company. MCA's official EES director/company list associates REALTIME FINLEASE LIMITED with CIN L65990MH1991PLC062703. | MCA record is director-associated rather than a certified current company master. No exchange scrip, ISIN, current legal status, RTA or IEPF evidence verified. |
| **VFS-0050 — READY FOODS LTD.** | **PARTIALLY VERIFIED** | SEBI's 1999 notice lists READY FOODS LTD. SEBI's official ISIN directory lists READY FOODS LIMITED / INE265801014 / ACTIVE. | No CIN, exchange venue, current trading/legal status, RTA or IEPF evidence verified. ACTIVE is not proof of live trading. |

## Source register — authority, date and limitations

1. **MCA — List of Companies/LLPs registered during 1994**, page 4, entry 165. Records PATLIPUTRA CREDIT AND SECURITIES LIMITED, CIN U74899DL1994GOI056760, registration 01-Apr-1994.  
   https://www.mca.gov.in/Ministry/pdf/llpreg_1994.pdf#page=4
2. **SEBI — Vanishing Companies, Public Notice**, 14-Sep-1999. Includes Patliputra Credit & Securities Ltd., Rajgarh Investments Ltd., Realtime Finlease Ltd. and Ready Foods Ltd. The notice is historical name evidence, not a complete legal/security crosswalk.  
   https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
3. **SEBI — Director-order index**, entries associated with Patliputra Credit & Securities Ltd. and Premier Aqua Farms Limited. This index is not a substitute for the underlying orders and does not establish company-level adjudication or exchange admission. No personal details are reproduced.  
   https://www.sebi.gov.in/pmd/debardirector1.html
4. **Lok Sabha — DCA answer**, 08-May-2000, page 86. Includes Patliputra Credit & Securities Ltd. in the government response context. It does not establish CIN or security identity.  
   https://eparlib.sansad.in/bitstream/123456789/759554/1/lsd_13_03_08-05-2000.pdf#page=86
5. **SEBI — ISIN directory, P**. Lists Premier Aqua Farms Limited / INE246301019 / ACTIVE. This is a registry field, not a live trading confirmation.  
   https://www.sebi.gov.in/isin/isin_p.html
6. **MCA — List of Companies/LLPs registered during 1987**, page 151, entry 9371. Records Rajgarh Investments Limited, CIN L74992DL1987PLC028618, registration 15-Jul-1987.  
   https://www.mca.gov.in/Ministry/pdf/llpreg_1987.pdf#page=151
7. **SEBI — Vanishing Companies: Western Region**, page 1. Records Realtime Finlease Ltd., incorporation date 29-Jul-1991 and issue size ₹3.75 crore. This is official cohort evidence, not a current exchange status record.  
   https://investor.sebi.gov.in/pdf/Western-region.pdf#page=1
8. **MCA — EES companies list**, page 188. Associates Realtime Finlease Limited with CIN L65990MH1991PLC062703 in a director/company record. This is not a certified current company master.  
   https://www.mca.gov.in/LLP/dca/EES_Companies_List/DIRLIST9_01750000_01900000.pdf#page=188
9. **SEBI — ISIN directory, R**. Lists Ready Foods Limited / INE265801014 / ACTIVE. This does not establish CIN or live trading.  
   https://www.sebi.gov.in/isin/isin_r.html

## Register corrections made

- **VFS-0046:** replaced the unverified secondary L-prefix candidate with the exact MCA historical U-prefix CIN and preserved the conflict.
- **VFS-0047:** added SEBI's official ISIN directory entry and kept CIN/exchange venue open.
- **VFS-0048:** replaced the secondary U-prefix candidate with the official MCA historical L-prefix CIN and retained the possible conversion question.
- **VFS-0049:** added SEBI's regional incorporation/issue-size evidence and MCA's director-associated CIN evidence.
- **VFS-0050:** added the SEBI official ISIN directory entry and kept CIN/exchange venue open.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 VARTA IDs are unique.
- Only VFS-0046 through VFS-0050 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 10 is not full issuer verification.** Continue with VFS-0051 onward; resolve current legal status, exchange/security lifecycle, RTA and IEPF gaps.
