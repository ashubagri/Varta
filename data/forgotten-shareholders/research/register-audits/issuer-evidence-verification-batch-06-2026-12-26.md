# Issuer evidence verification — batch 06 (VFS-0026 to VFS-0030)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Five existing issuer records in VFS ID order. No new issuers/cohorts or features added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0026 — GROWTH AGRO INDUSTRIES LTD.** | **PARTIALLY VERIFIED — notice-name only** | SEBI's 14-Sep-1999 vanishing-companies notice lists the exact historical issuer name. SEBI's official list of companies against which section 11B orders had been passed as at 30-Apr-2009 also lists the issuer name. A separate director-order index has company-name references. | No CIN, issuer security, scrip, ISIN, current legal status, RTA or issuer-level IEPF evidence verified. Director-order index is not treated as a company-level adjudication. |
| **VFS-0027 — HI-TECH WINDING SYSTEMS LTD.** | **PARTIALLY VERIFIED** | Available issuer-originated filing copy dated 07-Aug-2025 identifies Gujarat Winding Systems Limited as formerly Hi-Tech Winding Systems Limited, gives CIN L22122GJ1988PLC010503 and BSE scrip 541627. A separately hosted BSE name-change notice copy reports an effective date of 20-Feb-2025. | Copies are not direct official BSE-domain retrievals in this pass. Original BSE corporate-action notice/security master, MCA certified name history, ISIN continuity, depository corporate action, RTA and IEPF status remain to be verified. |
| **VFS-0028 — HITESH TEXTILE MILLS LTD.** | **PARTIALLY VERIFIED** | MCA's 1994 registration list records HITESH TEXTILE MILLS LIMITED, CIN L17100MH1994PLC076502, registered 09-Feb-1994. SEBI Adjudication Order AKD/AO-1-40/2018-19 dated 28-Nov-2018 independently names Hitesh Textile Mills Ltd. and records a matching Mumbai registered-office address. The order reports BSE status as Compulsory Delisted and says BSE confirmed by email dated 27-Sep-2018 that the relevant companies were delisted. | Historical identity/status evidence is supported. Candidate BSE scrip 531284 and any ISIN remain unverified; no current MCA status or later legal event is established. |
| **VFS-0029 — ICHALKARANJI SOYA LTD.** | **PARTIALLY VERIFIED** | MCA's 1991 registration list records ICHALKARANJI SOYA LIMITED, CIN U15142MH1991PLC061259, registered 16-Apr-1991. SEBI's official ISIN directory lists the exact issuer name with fully paid equity ISIN INE436001015 and status ACTIVE. SEBI's 14-Sep-1999 notice independently lists the historical issuer name. | The ISIN directory status does not prove exchange admission or live trading. Current MCA legal status, exchange admission/status, depository lifecycle, RTA and IEPF remain open. |
| **VFS-0030 — ICP SPECURITIES LTD.** | **CONFLICT — primary spelling variants** | SEBI's 14-Sep-1999 public notice spells the notice-name “ICP SPECURITIES LTD.” SEBI's official director-order index and a separate SEBI annexure to the vanishing-companies order use “ICP SECURITIES LTD.” | Preserve both exact strings. The apparent spelling correction is not proof of legal name continuity. No CIN, scrip, ISIN, current legal status or RTA verified; no silent correction or entity merge. |

## Source register — authority, date and limitations

1. **SEBI — Vanishing Companies, Public Notice**, 14-Sep-1999. Includes Growth Agro Industries Ltd., Hi-Tech Winding Systems Ltd., Hitesh Textile Mills Ltd., Ichalkaranji Soya Ltd. and the exact misspelling “ICP SPECURITIES LTD.” A notice-name is not a final adjudication or a complete legal/security crosswalk.  
   https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
2. **SEBI — List of Companies Against Which Orders Have Been Passed u/s 11B**, as at 30-Apr-2009. Includes Growth Agro Industries Ltd. and related historical name references. The list's scope is not expanded beyond what it states.  
   https://www.sebi.gov.in/pmd/debarredco1.html
3. **SEBI — Director-order index**, entries associated with Growth Agro Industries Ltd. and ICP Securities Ltd. This is an index of director-related entries, not a substitute for the underlying orders or proof of company-level adjudication. No director personal details are reproduced.  
   https://www.sebi.gov.in/pmd/debardirector1.html
4. **Issuer-originated BSE filing copy**, 07-Aug-2025, Gujarat Winding Systems Limited, and separately hosted copy of a BSE name-change notice. These identify the former name, CIN, scrip and reported effective date, but direct official BSE-domain records were not retrieved in this pass.  
   https://bsmedia.business-standard.com/_media/bs/data/announcements/bse/07082025/d77e507e-f3ad-414a-b324-1645d7cca277.pdf  
   https://www.steelcitynettrade.com/Circulars/Change%20in%20Name%20of%20the%20Company-HITECH%20WINDING.pdf
5. **MCA — List of Companies/LLPs registered during 1994**, page 62, entry for Hitesh Textile Mills Limited. Supports exact legal name/CIN/date, not exchange scrip or ISIN.  
   https://www.mca.gov.in/Ministry/pdf/llpreg_1994.pdf#page=62
6. **SEBI — Adjudication Order AKD/AO-1-40/2018-19**, 28-Nov-2018, pages 2, 7 and 12. Supports Hitesh Textile Mills Ltd. name/address and the order's historical BSE compulsory-delisted status statement. Does not establish current legal status, scrip 531284 or ISIN.  
   https://www.sebi.gov.in/sebi_data/attachdocs/nov-2018/1543398761768.pdf#page=12
7. **MCA — List of Companies/LLPs registered during 1991**, page 145. Supports Ichalkaranji Soya Limited legal name/CIN/registration date.  
   https://www.mca.gov.in/Ministry/pdf/llpreg_1991.pdf#page=145
8. **SEBI — ISIN directory, I**. Lists Ichalkaranji Soya Limited / INE436001015 / ACTIVE. The ACTIVE field is an ISIN directory status and does not by itself prove current trading.  
   https://www.sebi.gov.in/isin/isin_i.html
9. **SEBI — Annexure B to vanishing-companies order**, entry ICP SECURITIES LTD. This differs from the 1999 public notice's exact spelling “ICP SPECURITIES LTD.” and is not itself a certified MCA name-history record.  
   https://www.sebi.gov.in/sebi_data/commondocs/99291anxB_h.html

## Register corrections made

- **VFS-0026:** added SEBI 2009 section 11B company-list and director-order index as scoped name references; kept legal identity/security unresolved.
- **VFS-0027:** documented the 2025 issuer-originated filing and third-party-hosted exchange notice copies, while explicitly retaining the direct-BSE retrieval and ISIN-continuity tasks.
- **VFS-0028:** added the SEBI adjudication order's dated compulsory-delisting status and MCA legal identity; kept BSE scrip 531284 unverified.
- **VFS-0029:** recorded the MCA CIN and SEBI ISIN directory entry; did not equate ACTIVE ISIN with active trading.
- **VFS-0030:** recorded the exact official spelling conflict; no silent normalisation or merge.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 VARTA IDs are unique.
- Only VFS-0026 through VFS-0030 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 06 is not full issuer verification.** Continue with VFS-0031 onward; preserve the unresolved security, current-status, RTA and IEPF gaps.
