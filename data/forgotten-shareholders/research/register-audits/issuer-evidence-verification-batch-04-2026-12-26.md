# Issuer evidence verification — batch 04 (VFS-0016 to VFS-0020)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; all edits remain on the dedicated verification branch.  
**Scope:** Five existing issuer records, in VFS ID order. No new issuers/cohorts were added.

## Verification approach

The source is matched to the exact proposition and date. Exchange cohort tables do not prove a scrip or an admission date. An ISIN registry status is not a company's legal status or trading status. An RBI cancellation of an NBFC Certificate of Registration is not a Companies Act strike-off or dissolution. A draft letter of offer is an issuer/offer disclosure at its own date, not a current-day exchange refresh.

## Findings by record

| VARTA ID | Status | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0016 — CAREWELL HYGIENE PRODUCTS LTD.** | **PARTIALLY VERIFIED** | MCA's official *List of Companies/LLPs registered during 1987*, page 179, entry 11097, records CAREWELL HYGIENE PRODUCTS LIMITED, CIN L17301CH1987PLC007627, registered 26-Aug-1987. Lok Sabha Unstarred Question 6442, answer 08-May-2000, Annexure A, groups CAREWELL HYGIENE PRODUCTS LTD. under Ludhiana Stock Exchange and records prosecution for non-filing of balance sheets/annual returns and section 209A action. SEBI's 14-Sep-1999 public notice lists the exact notice-name and Chandigarh address. | No original Ludhiana exchange admission/exit order, scrip, ISIN, current MCA master, legal status or current RTA verified. The exchange heading is historical cohort evidence only. |
| **VFS-0017 — DIGITAL LEASING & FINANCE LTD.** | **PARTIALLY VERIFIED** | SEBI's 14-Sep-1999 public notice records exact historical name and Andheri (East) address. Lok Sabha Unstarred Question 6442, answer 08-May-2000, Annexure A, groups the issuer under Bombay Stock Exchange and records prosecution for non-filing of annual returns/balance sheets and section 209A action. A separate SEBI BPL final order mentions Digital Leasing & Finance Ltd. as a broker/member in transactions; this is broker evidence, not proof of the company's own equity listing. | No CIN, certified name history, issuer scrip, ISIN, current status or RTA established. Obtain original BSE admission/security and exit records before assigning an issuer listing. |
| **VFS-0018 — DHRUV MAKHAN (INDIA) LTD.** | **PARTIALLY VERIFIED** | SEBI-filed *Draft Letter of Offer — Vaghani Techno-Build Limited* (August 2024), section VI, printed pages 16–17, says the target was incorporated on 06-Oct-1994 as Dhruv Makhan (India) Limited and changed name to Vaghani Techno-Build Limited by ROC certificate dated 10-Oct-2006. It gives CIN L74999MH1994PLC187866, BSE scrip 531676/symbol VAGHANI, ISIN INE554H01021, and reports BSE-only listing/GSM Stage 4 as of the DLoF. It also says the shares were initially listed on BSE and Ahmedabad Stock Exchange and Ahmedabad listing ended due to de-recognition effective 07-Jun-2007 (reference ASEL/2007/484). | Strong name/scrip/ISIN continuity disclosure, but the underlying ROC certificates and registered-office/CIN history have not been independently obtained. BSE status after the 2024 DLoF has not been refreshed. |
| **VFS-0019 — EFCON SECURITIES LTD.** | **PARTIALLY VERIFIED** | MCA's official 1994 registration list, page 108, entry 5681, records EFCON SECURITIES LIMITED, CIN L67120GJ1994PLC021494, registered 07-Mar-1994. MCA's NBFC register row 724 repeats the name/CIN and Vadodara office. CSE's company database lists EFCON SECURITIES LTD., scrip 015029, listing date 06-Jul-1995, status “Under Liquidation”. SEBI's ISIN index lists INE544701019 with ISIN status ACTIVE. Lok Sabha DCA answer 08-May-2000 groups EFCON under Vadodara Stock Exchange and reports a winding order dated 24-Nov-1998. | The winding-up order itself and any later court disposition were not retrieved. The direct CIN-to-CSE/ISIN issuer master crosswalk remains to be obtained. SEBI's “ACTIVE” is an ISIN registry status, not evidence of active trading or a solvent company. |
| **VFS-0020 — ESSKAY TELECOM** | **PARTIALLY VERIFIED** | RBI's NBFC register snapshot as at 31-Dec-2024, published 09-May-2025, page 54, row 2855, identifies “Esskay Telecom Ltd (Name as per MCA - ETL Infrastructure Finance Limited)”, CIN U32204WB1993PLC060443 and Kolkata address. RBI press release dated 10-Jun-2026, row 11, confirms ETL Infrastructure Finance Limited (formerly Esskay Telecom Ltd), CoR B-05.06745 issued 13-Mar-2008 and cancellation order dated 05-May-2026. SEBI's official ISIN annexure index result records Esskay Telecom Ltd, ISIN INE913C01012, circular date 26-Dec-2001. Lok Sabha DCA answer 08-May-2000 groups ESSKAY TELECOM under Calcutta Stock Exchange. | RBI CoR cancellation is not company dissolution/strike-off. The SEBI ISIN annexure PDF retrieval failed, so only its official indexed entry is recorded pending alternate retrieval. BSE code 531478 is secondary-only and sources conflict about BSE listing; no issuer-level BSE admission/exit record or current RTA verified. |

## Register corrections made

- **VFS-0016:** recorded the MCA legal name/CIN and Ludhiana Stock Exchange cohort reference; no scrip/ISIN inferred.
- **VFS-0017:** recorded the SEBI notice-name and 2000 BSE cohort association; explicitly separated broker-member evidence from issuer listing evidence.
- **VFS-0018:** corrected the target entity to Vaghani Techno-Build Limited, added the CIN, BSE scrip/symbol and ISIN, and documented the 2006 name change and 2007 Ahmedabad exchange exit as disclosed in the 2024 SEBI DLoF. The 2024 date limit remains explicit.
- **VFS-0019:** added the MCA CIN, CSE scrip/listing observation and SEBI ISIN. Distinguished active ISIN status from company/legal/trading status and retained the reported liquidation history pending court-order retrieval.
- **VFS-0020:** corrected the current-name/CIN mapping to ETL Infrastructure Finance Limited, recorded the RBI CoR cancellation order, and added the SEBI historical ISIN. BSE 531478 remains secondary-only.

## Source register — exact source, authority, date, scope and limits

1. **MCA — “List of Companies/LLPs registered during the year 1987”**, page 179, entry 11097. Official historical registration list; supports Carewell name/CIN/incorporation date, not exchange listing or current status. Retrieved/indexed 26-Dec-2026.  
   https://www.mca.gov.in/Ministry/pdf/llpreg_1987.pdf#page=179
2. **Lok Sabha — Unstarred Question 6442, “Disappeared Companies”**, answer 08-May-2000, Annexure A. Relevant rows: Carewell under Ludhiana Stock Exchange; Digital Leasing & Finance under Bombay Stock Exchange; EFCON under Vadodara Stock Exchange with a reported winding-order date; Esskay Telecom under Calcutta Stock Exchange. The answer is a government report of action/cohort grouping, not the original exchange admission or court order. Inspected 26-Dec-2026.  
   https://eparlib.sansad.in/bitstream/123456789/759554/1/lsd_13_03_08-05-2000.pdf#page=84
3. **SEBI — “Vanishing Companies - Public Notice”**, 14-Sep-1999. Relevant entries list Carewell and Digital Leasing & Finance with historical addresses. A notice-name is not a final adjudication or legal-entity/security crosswalk. Inspected 26-Dec-2026.  
   https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
4. **SEBI — BPL final order, “Funds Mobilised and Total Assets - Private, Public & UTI”**, 2002. Mentions Digital Leasing & Finance Ltd. as a broker/member in a transaction. This does not prove the firm itself was a listed issuer. Inspected 26-Dec-2026.  
   https://www.sebi.gov.in/satorders/bplfinal.html
5. **SEBI — “Draft Letter of Offer — Vaghani Techno-Build Limited”**, August 2024, section VI, printed pages 16–17. The disclosure says its target-company background was sourced from issuer/public information. Supports Dhruv Makhan-to-Vaghani name history, CIN, BSE scrip/ISIN, BSE-only status as of the DLoF and Ahmedabad exchange de-recognition/delisting date. It does not independently replace the ROC certificates or provide a Dec-2026 exchange refresh. Inspected 26-Dec-2026.  
   https://www.sebi.gov.in/sebi_data/commondocs/aug-2024/Vaghani%20Techno-Build%20Limited_DLOO_p.pdf#page=17
6. **MCA — “List of Companies/LLPs registered during the year 1994”**, page 108, entry 5681; and **MCA — NBFC Companies register**, row 724. Support EFCON legal name/CIN/incorporation/registered office; neither alone proves its exchange scrip or current legal status. Retrieved/inspected 26-Dec-2026.  
   https://www.mca.gov.in/Ministry/pdf/llpreg_1994.pdf#page=108  
   https://www.mca.gov.in/LLP/dca/RegulatoryRep/pdf/Nbfc_Companies_6nov2008.pdf#page=15
7. **CSE — Company Database**, EFCON SECURITIES LTD. record: scrip 015029, listing 06-Jul-1995, status “Under Liquidation”. The CSE page states it reflects latest data available with the exchange but also disclaims errors/omissions; no original court order is supplied. Retrieved 26-Dec-2026.  
   https://www.cse-india.com/listi/database/600
8. **SEBI — ISIN_E issuer index**, EFCON SECURITIES LTD. entry: INE544701019, status ACTIVE. This is an ISIN registry status, not proof of live trading or legal solvency. Inspected 26-Dec-2026.  
   https://www.sebi.gov.in/isin/isin_e.html
9. **RBI — “List of NBFCs registered with the RBI (as on December 31, 2024)”**, published 09-May-2025, page 54, row 2855. Supports Esskay Telecom / ETL Infrastructure Finance name relationship, CIN and address as reported to RBI/MCA. Does not prove exchange listing or current corporate status. Inspected 26-Dec-2026.  
   https://www.rbi.org.in/hindi1/Upload/content/PDFs/NBFCsandARCs26032024.PDF#page=54
10. **RBI — “RBI cancels Certificate of Registration of 135 NBFCs”**, press release 10-Jun-2026, row 11. Records ETL Infrastructure Finance Limited (formerly Esskay Telecom Ltd), CoR B-05.06745 and cancellation order dated 05-May-2026. CoR cancellation is not a Companies Act strike-off/dissolution. Inspected 26-Dec-2026.  
    https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=62906
11. **SEBI — Annexure A ISIN index**, page 72, entry 1382, records Esskay Telecom Ltd / INE913C01012 / circular date 26-Dec-2001. Search indexing exposed the entry, but opening the PDF returned an internal error on 26-Dec-2026; mark the underlying document **ACCESS BLOCKED** until alternate official retrieval.  
    https://www.sebi.gov.in/sebi_data/commondocs/AnnexureA20052014_p.pdf#page=72

## Retrieval blockers

- MCA's 1987 registration PDF direct open returned an internal error, but the official MCA search index exposed the exact page/entry 11097. The source is recorded as official indexed evidence; obtain a direct PDF copy if a durable local audit copy is needed.
- SEBI's Annexure A ISIN PDF for Esskay Telecom returned an internal error; its official indexed result exposes entry 1382, but the PDF itself remains blocked.
- No original EFCON winding-up order or subsequent court disposition was retrieved.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- All rows must continue to parse to 18 fields; VARTA IDs remain unique.
- Only VFS-0016 through VFS-0020 were changed in this batch.
- No new issuer/cohort records, no features, no research-protection work and no investor-wise PII were added.
- **Batch 04 is partially verified, not closed.** VFS-0016/17 still lack legal/security bridges; VFS-0018 needs ROC originals and current refresh; VFS-0019 needs court order and exact issuer/security crosswalk; VFS-0020 needs current MCA and exchange/RTA evidence. Continue with VFS-0021 onward.
