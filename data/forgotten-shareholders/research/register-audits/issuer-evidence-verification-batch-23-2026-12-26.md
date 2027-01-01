# Issuer evidence verification — batch 23 (VFS-0107 to VFS-0111)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Five existing issuer records in VFS ID order. No new issuer rows or cohorts added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0107 — CODURAS EXPORTS LTD.** | **CONFLICT — CSE/SEBI status** | CSE database lists scrip 013096, De-listed, listing 18-Jan-1996; CSE 2023 notice serial 37. SEBI ISIN directory lists CODURAS EXPORTS LIMITED / INE051701014 / ACTIVE. | Reconcile CSE exit with NSDL/CDSL and obtain CIN/name history. |
| **VFS-0108 — CRYSTAL CREDIT CORPORATION LTD.** | **PARTIALLY VERIFIED — historical winding-up evidence** | CSE database lists scrip 013086, De-listed, listing 15-Jun-1995; CSE 2023 notice serial 38. A historical NSDL publication lead records ISIN INE003D01011. Delhi High Court's 2011 cause list references a Report of Official Liquidator dated 23-Aug-2011; a secondary reproduction of a 2005 judgment states winding-up orders were passed 20-Nov-2002. | Retrieve original winding-up order and current Official Liquidator status; verify historic ISIN lifecycle and final dissolution. |
| **VFS-0109 — DAMANIA CAPITAL MARKETS LTD.** | **CONFLICT — CSE/SEBI status** | CSE database lists scrip 014033, De-listed, listing 06-Mar-1995; CSE 2023 notice serial 39. DSE's 2013 directory records file no. 8082. MCA Pune list records registration no. 41482. SEBI ISIN directory lists INE059801014 / ACTIVE, previous ISIN INE337B01016. | Obtain CIN from certified MCA master and reconcile exchange/depository status. |
| **VFS-0110 — DEWAN STEELS LTD.** | **CONFLICT — CSE/SEBI status** | CSE database lists scrip 014044, De-listed, listing 17-Nov-1994; CSE 2023 notice serial 40. SEBI ISIN directory lists DEWAN STEEL LIMITED / INE064301018 / ACTIVE. | CIN U27104DL1983PLC016108 remains a candidate pending certified MCA confirmation; reconcile ISIN status and CSE exit. |
| **VFS-0111 — DHAR INDUSTRIES LTD.** | **CONFLICT — CSE/SEBI status** | CSE database lists scrip 014129, De-listed, listing 17-Nov-1994; CSE 2023 notice serial 41. SEBI ISIN directory lists DHAR INDUSTRIES LIMITED / INE065301017 / ACTIVE. | BSE scrip 530005 and CIN remain secondary-only; reconcile exchange/depository status. |

## Source register — authority, date and limitations

1. **CSE — Company Database**, page 440. Records CODURAS EXPORTS LTD, scrip 013096, De-listed, paid-up capital ₹88,500,000 and listing date 18-Jan-1996.  
   https://www.cse-india.com/listi/database/440
2. **CSE — Company Database**, page 480. Records CRYSTAL CREDIT CORPORATION LTD, scrip 013086, De-listed, paid-up capital ₹71,005,400 and listing date 15-Jun-1995.  
   https://www.cse-india.com/listi/database/480
3. **CSE — Company Database**, page 460. Records DAMANIA CAPITAL MARKETS LTD, scrip 014033, De-listed, paid-up capital ₹190,000,000 and listing date 06-Mar-1995.  
   https://www.cse-india.com/listi/database/460
4. **CSE — Company Database**, page 520. Records DEWAN STEELS LTD, scrip 014044, De-listed, paid-up capital ₹138,952,000 and listing date 17-Nov-1994.  
   https://www.cse-india.com/listi/database/520
5. **CSE — Company Database**, page 500. Records DHAR INDUSTRIES LTD, scrip 014129, De-listed, paid-up capital ₹95,007,000 and listing date 17-Nov-1994.  
   https://www.cse-india.com/listi/database/500
6. **CSE — Notice CSE/LD/15801/2023**, 23-Mar-2023, page 1, serials 37–41. Lists Coduras Exports Ltd. / 13096, Crystal Credit Corporation Ltd. / 13086, Damania Capital Markets Ltd. / 14033, Dewan Steels Ltd. / 14044 and Dhar Industries Ltd. / 14129 among 217 companies being delisted under Rule 21(2)(b). This is a CSE delisting notice, not proof of company dissolution or share extinguishment.  
   https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1
7. **SEBI — ISIN directory, C**. Lists CODURAS EXPORTS LIMITED / INE051701014 / ACTIVE. It does not list Crystal Credit Corporation by exact name in the C directory page checked; this absence is not proof that no historical ISIN existed.  
   https://www.sebi.gov.in/isin/isin_c.html
8. **SEBI — ISIN directory, D**. Lists DAMANIA CAPITAL MARKETS LIMITED / INE059801014 / ACTIVE / previous ISIN INE337B01016; DEWAN STEEL LIMITED / INE064301018 / ACTIVE; and DHAR INDUSTRIES LIMITED / INE065301017 / ACTIVE. These registry fields do not prove live trading.  
   https://www.sebi.gov.in/isin/isin_d.html
9. **MCA — Pune Defaulting Companies list**, page 23, entry 1462. Records DAMANIA CAPITAL MARKETS LIMITED, registration number 41482. This is not a CIN or current company master.  
   https://www.mca.gov.in/Ministry/Defaultingcomp/PUNE.pdf#page=23
10. **DSE — List of Listed Companies as on 04-Jan-2013**. Existing source lead records Damania Capital Markets Ltd., file no. 8082. This is a historical directory, not current trading status.  
    https://www.dseindia.org.in/list_of_companies.pdf
11. **Delhi High Court — 2011 cause-list reference** for Crystal Credit Corporation Ltd., listing a Report of Official Liquidator dated 23-Aug-2011. This is a procedural cause-list reference, not the underlying winding-up order or final dissolution certificate.  
    https://delhihighcourt.nic.in/cause-list
12. **Secondary reproduction of Delhi High Court judgment**, RBI v. Crystal Credit Corporation Ltd., dated 06-May-2005. The reproduced text states winding-up orders were passed on 20-Nov-2002. The original certified order and case docket must be obtained before treating the exact operative terms as final.  
    https://www.casemine.com/judgement/in/56090a73e4b01497111777a9
13. **NSDL — historical issuer publication**. Existing source lead records Crystal Credit Corporation Ltd. / INE003D01011 in a 2003 publication. It is a historical lead, not a current active ISIN confirmation.  
    https://nsdl.co.in/downloadables/issuerlist.pdf

## Register corrections made

- **VFS-0107:** added SEBI current ISIN entry and preserved the CSE De-listed / SEBI ACTIVE conflict.
- **VFS-0108:** added CSE/2023 delisting evidence and scoped historical winding-up/Official Liquidator references; did not assert current dissolution.
- **VFS-0109:** added SEBI current/previous ISIN pair and MCA registration number 41482; did not mislabel the registration number as a CIN.
- **VFS-0110:** added SEBI ISIN directory entry and preserved the CSE status conflict; kept the CIN candidate unverified.
- **VFS-0111:** added SEBI ISIN directory entry and preserved the CSE status conflict; kept BSE scrip/CIN secondary-only.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 present VARTA IDs are unique.
- Only VFS-0107 through VFS-0111 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 23 is not full issuer verification.** Continue VFS-0112 onward; reconcile exchange/depository status, obtain certified CIN/name history, current legal status, RTA and IEPF evidence.
