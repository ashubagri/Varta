# Issuer evidence verification — batch 25 (VFS-0117 to VFS-0121)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Five existing issuer records in VFS ID order. No new issuer rows or cohorts added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0117 — ELITE APPLIANCES LTD.** | **PARTIALLY VERIFIED** | CSE database lists scrip 015052, De-listed, listing 26-Feb-1997; CSE 2023 notice serial 47. | No CIN/ISIN/current legal status/RTA/IEPF verified. |
| **VFS-0118 — EPIC ENZYMES PHARMACEUTICAL AND INDUSTRIAL CHEMICAL LTD.** | **PARTIALLY VERIFIED** | CSE database lists scrip 015058, De-listed, listing 26-Feb-1997; CSE 2023 notice serial 48. | No CIN/ISIN/current legal status/RTA/IEPF verified. |
| **VFS-0119 — G P INDUSTRIES LTD.** | **CONFLICT — hard ISIN issuer mismatch** | CSE database lists scrip 017073, De-listed, listing 30-Mar-1994; CSE 2023 notice serial 49. SEBI directory lists INE088101014 / ACTIVE under G.P. Industries Limited, but NSDL's June-2019 publication lists that same ISIN against HONNAVAR PORT PRIVATE LIMITED. | Do not assign this ISIN to G.P. Industries or any CSE scrip until SEBI/NSDL/CDSL resolve the conflicting issuer mapping. |
| **VFS-0120 — GANESH FOUNDRY AND CASTINGS LTD.** | **PARTIALLY VERIFIED — BSE identity supported** | CSE database lists scrip 017075, De-listed, listing 26-Feb-1997; CSE 2023 notice serial 50. Issuer-originated BSE filing dated 30-May-2018 confirms BSE scrip 513448 and CIN L27106BR1988PLC003002. | Original BSE compulsory-delisting order/effective date, CIN L/U history and ISIN remain open. |
| **VFS-0121 — GEMINI AGRITECH LTD.** | **CONFLICT — CSE date/status** | CSE database lists scrip 017178, De-listed, listing 26-Feb-1997. CSE's 2014 profile records listing 28-Feb-1997, SUSPENDED/non-compliant and CIN=NA. CSE 2023 notice serial 51. | Reconcile the two listing dates and retrieve final exit/appeal; no CIN/ISIN verified. |

## Source register — authority, date and limitations

1. **CSE — Company Database**, page 610. Records ELITE APPLIANCES LTD, scrip 015052, De-listed, paid-up capital ₹30,356,000 and listing date 26-Feb-1997.  
   https://www.cse-india.com/listi/database/610
2. **CSE — Company Database**, page 630. Records EPIC ENZYMES PHARMACEUTICAL AND INDUSTRIAL CHEMICAL LTD, scrip 015058, De-listed, paid-up capital ₹85,878,990 and listing date 26-Feb-1997.  
   https://www.cse-india.com/listi/database/630
3. **CSE — Company Database**, page 690. Records G P INDUSTRIES LTD, scrip 017073, De-listed, paid-up capital ₹73,090,000 and listing date 30-Mar-1994.  
   https://www.cse-india.com/listi/database/690
4. **CSE — Company Database**, page 710. Records GANESH FOUNDRY AND CASTINGS LTD, scrip 017075, De-listed, paid-up capital ₹44,020,000 and listing date 26-Feb-1997; GEMINI AGRITECH LTD, scrip 017178, De-listed, paid-up capital ₹48,745,000 and listing date 26-Feb-1997.  
   https://www.cse-india.com/listi/database/710
5. **CSE — Listed-company disclosure**, page 720. Records GEMINI AGRITECH LTD, scrip 17178, CIN=NA, initial listing 28-Feb-1997, SUSPENDED/non-compliant, paid-up capital ₹48,745,000.  
   https://www.cse-india.com/listi/company/720
6. **CSE — Notice CSE/LD/15801/2023**, 23-Mar-2023, page 2, serials 47–51. Lists Elite Appliances Ltd. / 15052, Epic Enzymes Pharmaceutical and Industrial Chemical Ltd. / 15058, G.P. Industries Ltd. / 17073, Ganesh Foundry and Castings Ltd. / 17075 and Gemini Agritech Ltd. / 17178 among 217 companies being delisted under Rule 21(2)(b). The notice is a CSE delisting notice, not company dissolution or share extinguishment.  
   https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2
7. **SEBI — ISIN directory, G**. Lists G.P. Industries Limited / INE088101014 / ACTIVE.  
   https://www.sebi.gov.in/isin/isin_g.html
8. **NSDL — NSDL Update, June 2019**, page 5. Lists HONNAVAR PORT PRIVATE LIMITED against ISIN INE088101014. This conflicts with the SEBI ISIN directory's G.P. Industries mapping and must be resolved by NSDL/SEBI before any assignment.  
   https://nsdl.co.in/downloadables/NSDL-Updates/NSDL%20Update%20-%20June%2019.pdf#page=5
9. **Issuer-originated BSE filing**, 30-May-2018, Ganesh Foundry & Castings Limited. Submitted to BSE and signed by the company; identifies BSE scrip 513448 and CIN L27106BR1988PLC003002. This confirms those identifiers as stated in the filing on that date, not the later BSE compulsory-delisting date.  
   https://bsmedia.business-standard.com/_media/bs/data/announcements/bse/30052018/fb8e115a-5f95-46e4-b105-978bcadb9e6e.pdf
10. **SEBI — ISIN directory, D**. Lists DHAR? (not relevant to this batch). No SEBI ISIN mapping is adopted for Elite, Epic or Gemini in this pass.

## Register corrections made

- **VFS-0117–0118:** added direct CSE database and 2023 notice evidence; no CIN/ISIN inferred.
- **VFS-0119:** added the SEBI/NSDL conflicting issuer assignment for INE088101014; marked as a hard conflict and prohibited automatic crosswalk.
- **VFS-0120:** added issuer-originated BSE filing confirming scrip 513448 and CIN L27106BR1988PLC003002; kept BSE 2022 delisting date and later U-prefix as unresolved.
- **VFS-0121:** preserved the CSE profile/database two-day listing-date discrepancy and dated suspension/delisting observations.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 present VARTA IDs are unique.
- Only VFS-0117 through VFS-0121 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 25 is not full issuer verification.** Continue VFS-0122 onward; reconcile hard ISIN conflicts, obtain final exchange orders, current legal status, RTA and IEPF evidence.
