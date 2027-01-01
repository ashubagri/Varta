# Issuer evidence verification — batch 07 (VFS-0031 to VFS-0035)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Five existing issuer records in VFS ID order. No new issuers/cohorts or features added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0031 — INTEGRATED AMUSEMENT LTD.** | **PARTIALLY VERIFIED — notice-name only** | SEBI's 14-Sep-1999 vanishing-companies public notice and its official list of companies against which section 11B orders had been passed as at 30-Apr-2009 both list INTEGRATED AMUSEMENT LTD. | No CIN, issuer exchange admission, scrip, ISIN, current legal status, RTA or issuer-level IEPF evidence established. |
| **VFS-0032 — INTERACTIVE FINANCIAL SERVICES LTD.** | **CONFLICT — ISIN discrepancy** | Issuer's official Information Memorandum gives CIN L65910GJ1994PLC023393 and ISIN INE064T01018. Issuer's 2025 filing identifies BSE scrip 539692 / ISIN INE064T01018. Issuer's 2026 Letter of Offer reports BSE listing date 03-Mar-2016, script ID IFINSER, code 539692 and ISIN INE064T01018. SEBI's official ISIN directory separately lists the exact issuer name with ISIN INE395601011 and status ACTIVE. | Both primary records retained. Obtain BSE security master and SEBI/NSDL/CDSL allotment, replacement, cancellation and corporate-action history for both ISINs. Do not infer continuity or discard either identifier. |
| **VFS-0033 — KALYANI FINANCE LTD.** | **PARTIALLY VERIFIED** | DSE's official listed-company register dated 04-Jan-2013 includes KALYANI FINANCE LTD., code 9138. A separate DSE suspended-company list is linked in the existing register but its issuer-specific chronology/order has not been independently inspected here. | No CIN, ISIN, suspension effective date, operative delisting order, current status, RTA or IEPF evidence verified. |
| **VFS-0034 — KAMAKSHI HOUSING FINANCE LTD.** | **PARTIALLY VERIFIED — notice-name only** | SEBI's 14-Sep-1999 vanishing-companies public notice lists KAMAKSHI HOUSING FINANCE LTD. SEBI's official director-order index has associated company-name references. | No CIN or security identity established. Director-order index is not treated as company-level adjudication; no personal data copied. |
| **VFS-0035 — KESAR GREENFIELD INTERNATIONAL LTD.** | **PARTIALLY VERIFIED** | MCA's official 1982 registration list, entry 3161/page 47, records KESAR GREENFIELD INTERNATIONAL LIMITED, CIN L15131GJ1982PLC005509, registered 18-Apr-1982. | Reported compulsory BSE delisting effective 11-Oct-2004 remains secondary-only. No primary BSE order, scrip, ISIN, current MCA status, RTA or issuer-level IEPF evidence captured. |

## Source register — authority, date and limitations

1. **SEBI — Vanishing Companies, Public Notice**, 14-Sep-1999. Includes Integrated Amusement Ltd., Kamakshi Housing Finance Ltd. and other historical notice-name entries. It is not a final adjudication or a CIN/security crosswalk.  
   https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
2. **SEBI — List of Companies Against Which Orders Have Been Passed u/s 11B**, as at 30-Apr-2009. Includes Integrated Amusement Ltd. This is a scoped regulatory list, not an exchange admission/security register.  
   https://www.sebi.gov.in/pmd/debarredco1.html
3. **SEBI — Director-order index**, Kamakshi Housing Finance Ltd. associated entries. These are director-related index entries, not a substitute for the underlying company-level order or a CIN/security match.  
   https://www.sebi.gov.in/pmd/debardirector.html
4. **Interactive Financial Services Limited — Information Memorandum**, issuer-hosted. Identifies the company as incorporated 24-Oct-1994, gives CIN L65910GJ1994PLC023393 and ISIN INE064T01018; describes historical Ahmedabad listing and proposed BSE listing.  
   https://ifinservices.in/pdf/B3-Information-Memorandum.pdf
5. **Interactive Financial Services Limited — issuer filing dated 13-May-2025**, issuer-hosted. Identifies BSE scrip 539692 and ISIN INE064T01018.  
   https://ifinservices.in/pdf/Notices/2024-2025/BM-Notice-29-05-2025.pdf
6. **Interactive Financial Services Limited — Letter of Offer**, October 2026, page 38. Reports BSE listing date 03-Mar-2016, script ID IFINSER, security code 539692 and ISIN INE064T01018. It is an issuer offer document, not a live trading-status confirmation.  
   https://www.ifinservices.in/wp-content/uploads/2026/10/FINAL-LOF-236.pdf#page=38
7. **SEBI — ISIN directory, I**. Lists INTERACTIVE FINANCIAL SERVICES LIMITED with INE395601011 / ACTIVE. This conflicts with the issuer's INE064T01018 disclosures; no reconciliation is assumed.  
   https://www.sebi.gov.in/isin/isin_i.html
8. **Delhi Stock Exchange — listed-company register**, dated 04-Jan-2013, page 25; and DSE suspended-company list. The listed register includes Kalyani Finance Ltd., code 9138. The suspended list requires row-level inspection and operative circular retrieval before assigning a suspension date.  
   https://www.dseindia.org.in/list_of_companies.pdf#page=25  
   https://www.dseindia.org.in/suspended.pdf
9. **MCA — List of Companies/LLPs registered during 1982**, page 47, entry 3161. Records Kesar Greenfield International Limited, CIN L15131GJ1982PLC005509, registration date 18-Apr-1982. It does not prove any exchange listing or delisting.  
   https://www.mca.gov.in/Ministry/pdf/llpreg_1982.pdf#page=47

## Register corrections made

- **VFS-0031:** added the official SEBI section 11B company-list corroboration; kept legal identity/security unresolved.
- **VFS-0032:** recorded issuer official BSE/CIN/ISIN disclosures and the conflicting SEBI ISIN-directory entry; neither ISIN was overwritten.
- **VFS-0033:** retained the DSE code 9138 as an exchange code, not a CIN/ISIN; suspension/delisting chronology remains pending.
- **VFS-0034:** added SEBI director-order index as a scoped name reference only.
- **VFS-0035:** strengthened MCA legal name/CIN evidence; retained the reported BSE delisting date as secondary-only.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 VARTA IDs are unique.
- Only VFS-0031 through VFS-0035 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 07 is not full issuer verification.** Continue with VFS-0036 onward; resolve the ISIN conflict, legal identity, exchange status, RTA and IEPF gaps.
