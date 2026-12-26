# Issuer evidence verification — batch 24 (VFS-0112 to VFS-0116)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Five existing issuer records in VFS ID order. No new issuer rows or cohorts added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0112 — DIARUZA EXPORTS LTD.** | **PARTIALLY VERIFIED** | CSE's 23-Mar-2023 notice lists scrip 14036 at serial 42; CSE's Z-category list records code 14036 and a Mumbai address. | Current CSE database status and final exit order not retrieved; CIN candidate U51900MH1988PLC049295 remains secondary-only. |
| **VFS-0113 — DYNACHEM PHARMACEUTICALS EXPORTS LTD.** | **CONFLICT — CSE/SEBI ISIN status** | CSE's 2023 notice lists scrip 14131 at serial 43. SEBI ISIN directory lists INE070801019 / ACTIVE. SEBI's 17-Oct-2019 adjudication order records 11 pending SCORES complaints, DSE exit on 23-Jan-2017, BSE Dissemination Board status, MCA 'unlisted' status at that time and a ₹1,00,000 penalty under Section 15C. | Current grievance/recovery status and current exchange/depository position remain open. |
| **VFS-0114 — EGGRO PAPER MOULDS LTD.** | **PARTIALLY VERIFIED — legal identity corroborated** | MCA's official 1984 registration list records CIN U21012UP1984PLC006664, registered 07-Aug-1984. CSE database lists scrip 015030, De-listed, listing 04-Jul-1995; CSE notice serial 44. | Current MCA legal status, any strike-off/restoration, ISIN, RTA and IEPF remain open. |
| **VFS-0115 — EIDER INFOTECH LTD.** | **CONFLICT — CSE/SEBI status** | MCA's official 1990 list confirms CIN L72200CH1990PLC010436. CSE database lists scrip 015205, De-listed, listing 26-Feb-1997; CSE notice serial 45. SEBI ISIN directory lists INE412301017 / ACTIVE, previous ISIN INE210B01015, and former name Eider Telecom Limited. | Reconcile CSE exit and ISIN lifecycle. The secondary U-prefix CIN variant is not supported by the MCA registration list. |
| **VFS-0116 — ELEGANT PHARMACEUTICALS LTD.** | **CONFLICT — CSE/SEBI status** | CSE database lists scrip 015210, De-listed, listing 28-May-1993; CSE notice serial 46. SEBI ISIN directory lists INE545401015 / ACTIVE. SEBI adjudication/recovery proceedings identify exact issuer name and CIN L24239MH1990PLC057214 in investor-grievance proceedings. | Reconcile CSE exit and ISIN lifecycle; confirm latest SCORES/recovery status. Recovery proceedings are not proof of shareholder claims paid. |

## Source register — authority, date and limitations

1. **CSE — Notice CSE/LD/15801/2023**, 23-Mar-2023, page 2, serials 42–46. Lists Diaruza Exports Ltd. / 14036, Dynachem Pharmaceuticals Exports Ltd. / 14131, Eggro Paper Moulds Ltd. / 15030, Eider Infotech Ltd. / 15205 and Elegant Pharmaceuticals Ltd. / 15210 among 217 companies being delisted under Rule 21(2)(b). The notice is an exchange delisting notice, not proof of company dissolution or share extinguishment.  
   https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2
2. **CSE — Z-category list**, entry for Diaruza Exports Ltd., code 14036 and historical Mumbai address. This is an exchange-published address observation, not a CIN crosswalk.  
   https://www.cse-india.com/upload/download/List%20of%20Z%20Category%20Companies%20to%20be%20delisted%20from%20CSE.html
3. **SEBI — ISIN directory, D**. Lists Dynachem Pharmaceuticals (Exports) Limited / INE070801019 / ACTIVE.  
   https://www.sebi.gov.in/isin/isin_d.html
4. **SEBI — Adjudication Order ORDER/SS/SK/2019-20/4989**, 17-Oct-2019, Dynachem Pharmaceuticals (Exports) Ltd. Records 11 SCORES complaints pending, DSE listing/exit chronology (DSE exit order dated 23-Jan-2017), BSE Dissemination Board status, MCA 'unlisted' status at that time and ₹1,00,000 penalty under Section 15C. It is a dated order and not a current grievance-status check.  
   https://www.sebi.gov.in/sebi_data/attachdocs/oct-2019/1571308163272.pdf
5. **SEBI — DTR recovery list**, March 2023, page 8, entry 382. Records Recovery Certificate 4174 against Dynachem Pharmaceuticals (Exports) Limited for non-redressal of investor grievances on SCORES. This is a recovery-list entry, not proof of recovery completion or grievance resolution.  
   https://www.sebi.gov.in/sebi_data/commondocs/mar-2023/Annexure%20B%20-%20List%20of%20DTR%20matters%20to%20be%20published_p.pdf#page=8
6. **CSE — Company Database**, page 590. Records EGGRO PAPER MOULDS LTD / scrip 015030 / De-listed / listing 04-Jul-1995; EIDER INFOTECH LTD / scrip 015205 / De-listed / listing 26-Feb-1997; ELEGANT PHARMACEUTICALS LTD / scrip 015210 / De-listed / listing 28-May-1993.  
   https://www.cse-india.com/listi/database/590
7. **MCA — List of Companies/LLPs registered during 1984**, page 123, entry 7735. Records EGGRO PAPER MOULDS LTD, CIN U21012UP1984PLC006664, registration 07-Aug-1984.  
   https://www.mca.gov.in/Ministry/pdf/llpreg_1984.pdf#page=123
8. **MCA — List of Companies/LLPs registered during 1990**, page 155, entry 9139. Records EIDER INFOTECH LIMITED, CIN L72200CH1990PLC010436, registration 06-Apr-1990.  
   https://www.mca.gov.in/Ministry/pdf/llpreg_1990.pdf#page=155
9. **SEBI — ISIN directory, E**. Lists EIDER INFOTECH LTD (formerly EIDER TELECOM LIMITED) / INE412301017 / ACTIVE / previous ISIN INE210B01015, and ELEGANT PHARMACEUTICALS LTD / INE545401015 / ACTIVE.  
   https://www.sebi.gov.in/isin/isin_e.html
10. **SEBI — Adjudication Order**, 10-Jan-2018, Elegant Pharmaceuticals Ltd.  
    https://www.sebi.gov.in/enforcement/orders/jan-2018/adjudication-order-in-respect-of-m-s-elegant-pharmaceuticals-ltd_37349.html
11. **SEBI — Recovery Certificate 4383 of 2021**, including General Remittance Order dated 22-Dec-2022, against Elegant Pharmaceuticals Ltd., CIN L24239MH1990PLC057214, for failure to redress investor grievances and file an action-taken report. A remittance/recovery order is not proof that investor complaints were resolved or shareholder claims paid.  
    https://www.sebi.gov.in/enforcement/recovery-proceedings/dec-2022/general-remittance-order-dated-22-12-2022-under-recovery-certificate-no-4383-of-2021-against-elegant-pharmaceuticals-ltd-cin-l24239mh1990plc057214-in-the-matter-of-failure-to-redress-investor-gri-_66487.html

## Register corrections made

- **VFS-0112:** corrected the CSE 2023 notice serial to 42; retained CIN and current CSE status as unresolved.
- **VFS-0113:** corrected the CSE 2023 notice serial to 43; added current SEBI ISIN and the full dated 2019 adjudication scope, including the ₹1 lakh penalty and prior DSE exit.
- **VFS-0114:** added the exact MCA legal name/CIN/registration date and CSE database status.
- **VFS-0115:** added official MCA CIN and SEBI current/previous ISIN/old-name evidence; rejected the unsupported U-prefix variant.
- **VFS-0116:** added SEBI ISIN and exact company CIN from SEBI recovery proceedings; distinguished regulatory recovery from investor claim settlement.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 present VARTA IDs are unique.
- Only VFS-0112 through VFS-0116 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 24 is not full issuer verification.** Continue VFS-0117 onward; reconcile CSE/SEBI/NSDL/CDSL status, current legal status, RTA and IEPF evidence.
