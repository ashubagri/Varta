# Issuer evidence verification — batch 19 (VFS-0091 to VFS-0095)

**Checked:** 26 December 2026 (IST)  
**Main baseline:** `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**Working branch:** `issuer-evidence-verification-batch-01-2026-12-26`  
**Scope:** Five existing issuer records in VFS ID order. No new issuer/cohort or feature.

## Findings

| VARTA ID | Result and evidence | Remaining |
|---|---|---|
| **VFS-0091 — BASERA CEMENTS LTD.** | **PARTIALLY VERIFIED.** CSE database page 250, lines 427–438: exact name, scrip 012077, listing 23-May-1995, De-listed. CSE Notice CSE/LD/15801/2023 (23-Mar-2023), page 1 serial 20, includes scrip 12077 in the Rule 21(2)(b) delisting notice. SEBI ISIN_B line 98 lists BASERA CEMENTS LIMITED, fully-paid equity INE022901016 ACTIVE. | MCA 1991 register URL could not be retrieved; candidate CIN U26943RJ1991PLC005838 and liquidation status remain secondary-only. SEBI ACTIVE is not live trading or a CSE certificate crosswalk. Need current MCA master, original CSE exit/appeal, depository/RTA and IEPF evidence. |
| **VFS-0092 — BEMCO JACKS AND ALLIED PRODUCTS LTD.** | **PARTIALLY VERIFIED.** CSE database page 250, lines 652–663: exact name, scrip 012153, listing 13-Nov-1986, De-listed. CSE 2023 notice page 1 serial 21 includes scrip 12153. | MCA Karnataka list could not be retrieved. Registration number 3600 is not independently confirmed here and is not a CIN. Candidate CIN U29222KA1979PLC003600, BSE code 522055 and alleged BSE delisting remain secondary-only. Need MCA master, BSE primary admission/delisting, ISIN/depository/RTA crosswalk. |
| **VFS-0093 — BEST BOARDS LTD.** | **PARTIALLY VERIFIED — separate exchange observations.** CSE database page 290, lines 126–138: scrip 012158, listing 26-Feb-1988, De-listed. CSE 2023 notice page 1 serial 22 includes 12158. DSE official Delisted Companies list, PDF page 16, row 763: BEST BOARDS LTD, code 5743, delisted 12-Jul-2004. SEBI ISIN_B line 132 lists BEST BOARD LIMITED (singular), INE025001012 ACTIVE. | Do not merge the SEBI near-name. CIN/current legal status and CSE/DSE/ISIN continuity unresolved; obtain MCA name history and official exchange/depository/RTA crosswalk. |
| **VFS-0094 — BHARATPUR NUTRITIONAL PRODUCTS LTD.** | **PARTIALLY VERIFIED — historical CIN verified.** CSE database page 290, lines 352–363: scrip 014025, listing 26-Feb-1997, De-listed. CSE 2023 notice page 1 serial 23 includes 14025. MCA official List of Companies/LLPs registered up to 1980, page 166, row 5506, records exact name, historical CIN L15499RJ1937PLC001636 and registration date 21-Apr-1937. | Secondary current directories report U15499RJ1937PLC001636 and Active/unlisted. No current MCA master or certified CIN/class/name-conversion record retrieved. Preserve historical L-prefix; do not infer later conversion or current status. |
| **VFS-0095 — BHUTTA PRINTING AND ALLIED INDUSTRIES LTD.** | **PARTIALLY VERIFIED — exchange and ISIN-directory observations.** CSE database page 290, lines 607–618: scrip 012081, listing 06-May-1994, De-listed. CSE 2023 notice page 1 serial 24 includes 12081. SEBI ISIN_B line 214 lists BHUTTA PRINTING & ALLIED INDUSTRIES LIMITED, fully-paid equity INE030801018 ACTIVE. | MCA 1992 register inaccessible. Candidate CIN L22219MH1992PLC064968 and Under Liquidation status remain secondary-only. SEBI directory does not map INE030801018 to CSE 012081. Need primary MCA/NCLT, original CSE exit, depository/RTA and IEPF evidence. |

## Primary source register and limits

1. **CSE Company Database**, current HTML observations accessed 26-Dec-2026: page 250 (Basera, Bemco); page 290 (Best Boards, Bharatpur, Bhutta). CSE states data reflects the latest information available to the Exchange and errors/omissions are regretted. These are not issuer-specific original delisting orders.  
   https://www.cse-india.com/listi/database/250  
   https://www.cse-india.com/listi/database/290

2. **CSE Notice CSE/LD/15801/2023**, dated 23-Mar-2023, page 1, serials 20–24. It states 217 companies are being delisted under Rule 21(2)(b) of the Securities Contracts (Regulation) Rules, 1957. Entries: Basera 12077, Bemco 12153, Best Boards 12158, Bharatpur 14025, Bhutta 12081. This is a cohort notice, not by itself an issuer-specific effective exit order, dissolution, share extinguishment or investor payment.  
   https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1

3. **SEBI ISIN directory, alphabetical B**, accessed 26-Dec-2026: line 98 Basera/INE022901016 ACTIVE; line 132 Best Board Limited/INE025001012 ACTIVE; line 214 Bhutta Printing & Allied Industries Limited/INE030801018 ACTIVE. Directory status is not exchange trading, CSE scrip mapping or certificate continuity.  
   https://www.sebi.gov.in/isin/isin_b.html

4. **Delhi Stock Exchange, Delisted Companies with Delhi Stock Exchange**, PDF page 16, row 763: BEST BOARDS LTD, file/code 5743, delisted 12-Jul-2004. This is a separate DSE event, not a CSE or ISIN crosswalk.  
   https://www.dseindia.org.in/delisting.pdf

5. **MCA, List of Companies/LLPs registered up to 1980**, page 166, row 5506: BHARATPUR NUTRITIONAL PRODUCTS LIMITED, historical CIN L15499RJ1937PLC001636, registration 21-Apr-1937. This supports incorporation-era identity only, not current status or later CIN conversion.  
   https://www.mca.gov.in/Ministry/pdf/llpreg_1980.pdf#page=166

6. **MCA 1991 incorporation register**, **MCA Karnataka defaulting-company list**, and **MCA 1992 incorporation register** could not be retrieved through the available source route; URLs remain leads only and their contents are not treated as inspected:
   https://www.mca.gov.in/Ministry/pdf/llpreg_1991.pdf#page=68  
   https://www.mca.gov.in/Ministry/Defaultingcomp/KARNATAKA.pdf#page=19  
   https://www.mca.gov.in/Ministry/pdf/llpreg_1992.pdf#page=26

## Register treatment and validation

- VFS-0091–0095 remain PARTIALLY VERIFIED; no row is promoted to VERIFIED.
- MCA registration number is not a CIN; near-name SEBI issuer records are not merged.
- Preserve Bharatpur's historical L-prefix CIN and secondary U-prefix conflict.
- No issuer-level IEPF-2/IEPF-4 receipt, RTA mandate, annual report or restricted investor-wise attachment was verified. This is PENDING SOURCE, not “no filing”.
- No investor-wise PII, PAN, folio, certificate, bank/demat identifier or restricted attachment is reproduced.
- Register remains 136 data rows / 18 columns / 136 unique VARTA IDs. Only VFS-0091–0095 changed.
- No main write, merge, deployment, deletion, history rewrite or entitlement inference.
- Continue VFS-0096–0100 after refreshing main, PR and branch heads.
