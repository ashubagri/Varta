# Issuer evidence verification — batch 05 (VFS-0021 to VFS-0025)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; all edits remain on the dedicated verification branch.  
**Scope:** Five existing issuer records in VFS ID order. No new issuers/cohorts or features were added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0021 — FRONT LINE FINANCIAL SERVICES LTD.** | **PARTIALLY VERIFIED** | MCA-hosted NBFC Companies register, row 99/page 3, records FRONTLINE FINANCIAL SERVICES LIMITED, CIN L65910GJ1991PLC016289, incorporation 19-Sep-1991. SEBI's official list of companies against which section 11B orders had been passed as at 30-Apr-2009 separately lists FRONTLINE FINANCIAL SERVICES LTD. | Supports legal-name/CIN candidate and regulatory name reference only. No CIN-to-notice legal continuity certificate, issuer scrip, exchange admission/exit, ISIN, current legal status, RTA or issuer-level IEPF evidence verified. |
| **VFS-0022 — GAZI SECURITIES LTD.** | **CONFLICT** | SEBI's 14-Sep-1999 vanishing-companies notice lists GAZI SECURITIES LTD. as a historical issuer candidate. SEBI's 2004 broker-registration cancellation press release and 2005 public notice separately identify Gazi Securities Limited, broker registration INB230691431, NSE, cancellation effective 28-Aug-2004. | The broker-registration record proves a broker capacity, not that the broker and the historical issuer are the same legal entity or that the company had an equity listing. Obtain MCA CIN/name history, original broker registration/member records, issuer prospectus and exchange/depository records. Do not merge the issuer and broker capacities. |
| **VFS-0023 — GIRISH HOTELS RESORTS AND HEALTH FARM LTD.** | **PARTIALLY VERIFIED** | MCA's official 1991 company-registration list, entry 4353/page 83, records exact legal name, CIN L55101GJ1991PLC015136 and registration date 04-Mar-1991. A separate MCA-hosted compilation repeats the name/CIN/date. SEBI's 14-Sep-1999 notice independently lists the historical issuer name. | Legal identity candidate is corroborated. No exchange admission/exit, scrip, ISIN, current MCA status, RTA, issuer-level IEPF filing or holder entitlement verified. |
| **VFS-0024 — GLOBAL BLOOMS (INDIA) LTD.** | **CONFLICT — crosswalk unresolved** | SEBI's 14-Sep-1999 notice lists GLOBAL BLOOMS (INDIA) LTD. MCA's 2010 vanishing-company list records GLOBAL BLOOMS INDIA LTD, incorporation 30-Dec-1994 and issue size ₹2.10 crore. MCA's Coimbatore defaulting-company list records GLOBAL BLOOMS (INDIA) LIMITED at registration number 5659. SEBI's official ISIN directory lists GLOBAL BLOOMS (INDIA) LIMITED / INE402601012 / ACTIVE. Separately, CSE's official database lists GLOBAL BLOOMS I LTD, scrip 017095, listing date 26-Feb-1997, paid-up capital ₹34,416,000 and status Suspended. | The shorter CSE name, address and absent primary CIN-to-scrip/ISIN issuer mapping mean the records must remain separate pending certified MCA name/CIN history, CSE issuer master/admission and NSDL/CDSL mapping. The SEBI ACTIVE field is an ISIN registry status, not proof of live trading. CSE proposed-delisting cohort records are not a final delisting order. |
| **VFS-0025 — GOGA FOODS LTD.** | **PARTIALLY VERIFIED — notice-name only** | SEBI's 14-Sep-1999 vanishing-companies notice lists GOGA FOODS LTD. SEBI's official list of companies against which section 11B orders had been passed as at 30-Apr-2009 also lists GOGA FOODS LTD.; a separate SEBI director-order index includes the company name in director-related order entries. | These are historical regulatory name references, not a CIN, issuer exchange admission, ISIN, current legal status or final company-level adjudication. No director personal data copied. Obtain MCA master/name history, original prospectus, exchange admission/exit and depository records. |

## Source register — authority, date and limitations

1. **MCA — NBFC Companies register**, page 3, row 99. Records Frontline Financial Services Limited, CIN L65910GJ1991PLC016289 and incorporation 19-Sep-1991. This does not prove exchange listing or holder entitlement.  
   https://www.mca.gov.in/LLP/dca/RegulatoryRep/pdf/Nbfc_Companies.pdf#page=3
2. **SEBI — List of Companies Against Which Orders Have Been Passed u/s 11B**, as at 30-Apr-2009. Lists Frontline Financial Services Ltd., Global Blooms (India) Ltd. and Goga Foods Ltd. A company appearing in this index is not, by that fact alone, proof of a specific exchange security or current legal status.  
   https://www.sebi.gov.in/pmd/debarredco1.html
3. **SEBI — Registration of various stock brokers cancelled**, September 2004; and **Cancellation of Registration of Brokers — Public Notice**, August 2005. Identify Gazi Securities Ltd. as NSE broker, registration INB230691431, with cancellation effective 28-Aug-2004. Broker status is distinct from issuer listing.  
   https://www.sebi.gov.in/media/press-releases/sep-2004/registration-of-various-stock-brokers-cancelled_15922.html  
   https://www.sebi.gov.in/media/public-notices/aug-2005/cancellation-of-registration-of-brokers-public-notice_15582.html
4. **MCA — List of Companies/LLPs registered during 1991**, page 83, entry 4353; and MCA-hosted registration compilation, page 68. Record Girish Hotels Resorts and Health Farm Ltd., CIN L55101GJ1991PLC015136, registration 04-Mar-1991.  
   https://www.mca.gov.in/Ministry/pdf/llpreg_1991.pdf#page=83  
   https://www.mca.gov.in/bin/dms/getdocument?mds=BcuSCd0nD3i8Z8peFTNNmQ%253D%253D&type=download#page=68
5. **SEBI — Vanishing Companies, Public Notice**, 14-Sep-1999. Relevant entries include Gazi Securities Ltd., Girish Hotels Resorts and Health Farm Ltd., Global Blooms (India) Ltd. and Goga Foods Ltd. The notice documents historical notice-name inclusion and its stated regulatory context; it is not a final adjudication or an issuer/security crosswalk.  
   https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
6. **MCA — List of Vanishing Companies**, 04-Jun-2010, page 12, entry 92. Records Global Blooms India Ltd., incorporation 30-Dec-1994 and issue size ₹2.10 crore. It does not itself establish CIN or CSE scrip.  
   https://www.mca.gov.in/MCA21/dca/RegulatoryRep/pdf/Vanishing_Companies_4jun2010.pdf#page=12
7. **MCA — List of Defaulting Companies in Coimbatore**, page 49, row 2675. Records Global Blooms (India) Limited at registration number 5659. This list is not a certified CIN/name-history extract.  
   https://www.mca.gov.in/Ministry/Defaultingcomp/COIMBATORE.pdf#page=49
8. **SEBI — ISIN directory, G**, entry GLOBAL BLOOMS (INDIA) LIMITED / INE402601012 / ACTIVE. This is an ISIN directory field, not evidence of live trading or identity with CSE scrip 017095.  
   https://www.sebi.gov.in/isin/isin_g.html
9. **CSE — Company Database**, GLOBAL BLOOMS I LTD, scrip 017095, listing date 26-Feb-1997, status Suspended, paid-up capital ₹34,416,000. CSE states its database reflects latest data available to the exchange and disclaims errors/omissions; it does not link this record to the MCA CIN or SEBI ISIN above.  
   https://www.cse-india.com/listi/database/750
10. **CSE — Z-category proposed-delisting list** and **Notice to promoters/directors of non-compliant listed companies**, 20-Dec-2023. These support a proposed-delisting/non-compliance process, not a final issuer-specific operative delisting order/effective date.  
    https://www.cse-india.com/upload/download/List%20of%20Z%20Category%20Companies%20to%20be%20delisted%20from%20CSE.html  
    https://www.cse-india.com/upload/upload/Notice%20to%20the%20Promoter%28s%29_Director%28s%29%20of%20the%20Non-compliant%20Listed%20Company%20Dt%2020122023.pdf#page=2
11. **SEBI — Director-order index**, entries associated with Goga Foods Ltd. This is not treated as proof of company-level adjudication; director identities/details are intentionally excluded from this public research note.  
    https://www.sebi.gov.in/sebi_data/docfiles/21174_t.html

## Register corrections made

- **VFS-0021:** strengthened the MCA CIN/legal-name evidence and added the official SEBI 2009 name reference; kept exchange/security/current-status gaps open.
- **VFS-0022:** added the separate NSE broker-registration cancellation record and classified the issuer/broker crosswalk as a conflict; no legal entity merge or issuer scrip inference.
- **VFS-0023:** recorded the exact MCA legal name/CIN/date and SEBI notice-name corroboration; no security identifiers inferred.
- **VFS-0024:** recorded MCA, SEBI and CSE primary evidence while explicitly quarantining the CSE scrip from the notice issuer until a primary legal/security crosswalk is found.
- **VFS-0025:** added SEBI's section 11B company-list and director-order index as scoped name references only; no personal data copied and no company-level finding inferred.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 VARTA IDs are unique.
- Only VFS-0021 through VFS-0025 were edited in this batch.
- No new issuers/cohorts, no investor-wise PII, no entitlement claims, no feature work, no main-branch writes, no merge and no deployment.
- **Batch 05 is not full issuer verification.** Legal identity, exchange/security history, current status, RTA and IEPF evidence remain open where listed above. Continue with VFS-0026 onward.
