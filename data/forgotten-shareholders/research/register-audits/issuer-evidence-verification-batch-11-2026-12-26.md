# Issuer evidence verification — batch 11 (VFS-0051 to VFS-0055)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Five existing issuer records in VFS ID order. No new issuers/cohorts or features added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0051 — SEEMA INDUSTRIES LTD.** | **PARTIALLY VERIFIED** | SEBI's 1999 notice lists SEEMA INDUSTRIES LTD. SEBI's official ISIN directory lists SEEMA INDUSTRIES LIMITED / INE288301018 / ACTIVE. | No CIN, exchange venue, current trading/legal status, RTA or IEPF evidence verified. ACTIVE is not proof of live trading. |
| **VFS-0052 — SHIVAM APPARELS EXPORTS LTD.** | **PARTIALLY VERIFIED — notice-name only** | SEBI's 1999 notice lists the issuer name; SEBI's official director-order index contains associated director-related references. | No CIN, scrip, ISIN, current legal status, RTA or IEPF evidence verified. Director-order index is not a company-level adjudication. |
| **VFS-0053 — SHREE SURGOVIND TRADELINK LTD.** | **PARTIALLY VERIFIED — strong issuer/security evidence** | MCA official registration compilation records CIN L51901GJ1995PLC027958, incorporation 26-Oct-1995. SEBI's 2012 open-offer document identifies BSE and Ahmedabad Stock Exchange listing, ISIN INE117K01013 and CDSL/NSDL demat arrangements; it said shares were not suspended at that date but reported no trading since June 2012. SEBI's 2014 adjudication order and 2026 recovery-release/completion orders are issuer-related proceedings. | Refresh current exchange status, MCA status, depository lifecycle, RTA and issuer-level IEPF. 2012 status is not current; 2026 recovery proceedings do not establish holder entitlement. |
| **VFS-0054 — SHREEJI DYE-CHEM LTD.** | **PARTIALLY VERIFIED — notice-name only** | SEBI's 1999 notice and official director-order index corroborate historical name references. | No CIN, scrip, ISIN, current legal status, RTA or IEPF evidence verified. No company-level adjudication inferred. |
| **VFS-0055 — SHUBHAM GRANITES LTD.** | **PARTIALLY VERIFIED — legal/security candidate** | MCA's official company-linked director/defaulter register associates SHUBHAM GRANITES LIMITED with CIN L14100GJ1992PLC018260. SEBI's official ISIN directory lists SHUBHAM GRANITES LIMITED / INE433401010 / ACTIVE. SEBI's 1999 notice lists SHUBHAM GRANITES LTD. | MCA source is director-associated, not a certified current company master; original exchange admission and current trading status remain open. ACTIVE is not proof of live trading. |

## Source register — authority, date and limitations

1. **SEBI — Vanishing Companies, Public Notice**, 14-Sep-1999. Includes Seema Industries Ltd., Shivam Apparels Exports Ltd., Shree Surgovind Tradelink Ltd., Shreeji Dye-Chem Ltd. and Shubham Granites Ltd. The notice establishes historical name inclusion only.  
   https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
2. **SEBI — ISIN directory, S**. Lists Seema Industries Limited / INE288301018 / ACTIVE and Shubham Granites Limited / INE433401010 / ACTIVE. These are registry fields, not proof of live trading.  
   https://www.sebi.gov.in/isin/isin_s.html
3. **SEBI — Director-order index**, associated entries for Shivam Apparels Exports Ltd. and Shreeji Dye-Chem Ltd. The index is not a substitute for the underlying orders or a company-level adjudication; personal details are not reproduced.  
   https://www.sebi.gov.in/pmd/debardirector.html
4. **MCA — official registration compilation**, page 64, row 2409. Records SHREE SURGOVIND TRADELINK LIMITED, CIN L51901GJ1995PLC027958, registration 26-Oct-1995.  
   https://www.mca.gov.in/bin/dms/getdocument?mds=BcuSCd0nD3i8Z8peFTNNmQ%253D%253D&type=download#page=64
5. **SEBI — Shree Surgovind Tradelink Limited Open Offer Document**, 2012, page 1. States incorporation date, BSE/ASE listing, ISIN INE117K01013, CDSL/NSDL demat arrangements and dated non-suspension/trading observations. This is a historical document, not a current status check.  
   https://www.sebi.gov.in/sebi_data/commondocs/surdps_p.pdf#page=1
6. **SEBI — Adjudication Order in the matter of Shree Surgovind Tradelink Ltd.**, 27-Jun-2014. Confirms an issuer-specific regulatory proceeding.  
   https://www.sebi.gov.in/sebi_data/attachdocs/1404201178633.pdf#page=2
7. **SEBI — Recovery Certificate 4707 of 2022, completion and release orders**, 31-Jul-2026, in a matter concerning Shree Surgovind Tradelink Limited. These are recovery-proceeding documents concerning a named person and are not treated as proof of any claimant's entitlement or current exchange status.  
   https://www.sebi.gov.in/enforcement/recovery-proceedings/jul-2026/sebi-order-for-compliance-completion-order-for-recovery-certificate-no-4707-of-2022-against-ms-kokilaben-patel-in-the-matter-of-shree-surgovind-tradelink-limited-_103268.html  
   https://www.sebi.gov.in/enforcement/recovery-proceedings/jul-2026/sebi-order-for-compliance-release-order-for-recovery-certificate-no-4707-of-2022-against-ms-kokilaben-patel-in-the-matter-of-shree-surgovind-tradelink-limited-_103276.html
8. **MCA — company-linked director/defaulter register**, page 146. Associates SHUBHAM GRANITES LIMITED with CIN L14100GJ1992PLC018260. This is not a certified current company master.  
   https://www.mca.gov.in/LLP/dca/EES_Companies_List/DIRLIST4_00500000_00750000.pdf#page=146

## Register corrections made

- **VFS-0051:** added the SEBI official ISIN directory entry; kept CIN and exchange venue open.
- **VFS-0052:** added SEBI director-order index as a scoped name reference only.
- **VFS-0053:** added MCA CIN, SEBI's dated exchange/ISIN evidence and 2014/2026 issuer-related proceedings; kept current status open.
- **VFS-0054:** added SEBI director-order index as a scoped name reference only.
- **VFS-0055:** added MCA official company-linked CIN evidence and SEBI ISIN directory entry; retained current status and exchange venue gaps.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 VARTA IDs are unique.
- Only VFS-0051 through VFS-0055 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 11 is not full issuer verification.** Continue VFS-0056 onward; resolve current legal status, exchange/security lifecycle, RTA and IEPF gaps.
