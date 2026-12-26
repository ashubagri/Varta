# Issuer evidence verification — batch 19 (VFS-0091 to VFS-0095)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Five existing issuer records in VFS ID order. No new issuers/cohorts or features added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0091 — BASERA CEMENTS LTD.** | **PARTIALLY VERIFIED** | CSE official database lists scrip 012077, De-listed, paid-up capital ₹64,806,000, listing 23-May-1995. | CIN L26941WB1995PLC073435 remains secondary-only; no ISIN/current legal status/RTA verified. |
| **VFS-0092 — BEMCO JACKS & TOOLS LTD.** | **CONFLICT — exact-name mismatch** | CSE official database lists BEMCO JACKS AND ALLIED PRODUCTS LTD, scrip 012153, De-listed, listing 13-Nov-1986. The exact name differs from BEMCO JACKS & TOOLS LTD. | No primary MCA name-change/successor evidence links the two. Do not assign CSE scrip 012153 or the secondary CIN to the exact issuer until continuity is certified. |
| **VFS-0093 — BEST BOARDS LTD.** | **PARTIALLY VERIFIED** | CSE database lists scrip 012158, De-listed, listing 26-Feb-1988. DSE official delisting register records file no. 5743, effective 12-Jul-2004. | These are separate exchange records; no CIN/ISIN/current legal status verified. |
| **VFS-0094 — BHARATPUR NUTRITIONAL PRODUCTS LTD.** | **PARTIALLY VERIFIED** | CSE database lists scrip 014025, De-listed, listing 26-Feb-1997. DSE's 2013 listed-company register separately records file no. 3517. | DSE listing is a historical directory entry; no DSE delisting date or CIN/ISIN/current legal status verified. |
| **VFS-0095 — BHUTTA PRINTING AND ALLIED INDUSTRIES LTD.** | **PARTIALLY VERIFIED** | CSE database lists scrip 012081, De-listed, listing 06-May-1994. | Existing DSE file no. 6115 and CIN U99999MH1994PLC080036 leads were not corroborated in direct primary records this pass. |

## Source register — authority, date and limitations

1. **CSE — Company Database**, page 250. Records BASERA CEMENTS LTD, scrip 012077, De-listed, paid-up capital ₹64,806,000 and listing date 23-May-1995; BEMCO JACKS AND ALLIED PRODUCTS LTD, scrip 012153, De-listed, paid-up capital ₹5,000,000 and listing date 13-Nov-1986. The Bemco record is not the exact name BEMCO JACKS & TOOLS LTD.  
   https://www.cse-india.com/listi/database/250
2. **CSE — Company Database**, page 290. Records BEST BOARDS LTD, scrip 012158, De-listed, paid-up capital ₹44,900,000 and listing date 26-Feb-1988; BHARATPUR NUTRITIONAL PRODUCTS LTD, scrip 014025, De-listed, paid-up capital ₹15,000,000 and listing date 26-Feb-1997; BHUTTA PRINTING AND ALLIED INDUSTRIES LTD, scrip 012081, De-listed, paid-up capital ₹47,600,000 and listing date 06-May-1994. CSE notes the data reflects latest information available to the Exchange and errors/omissions are regretted.  
   https://www.cse-india.com/listi/database/290
3. **DSE — Delisted Companies register**, page 16, entry 763. Records BEST BOARDS LTD, file no. 5743, delisting effective 12-Jul-2004. This is a DSE event, not a CSE delisting date.  
   https://www.dseindia.org.in/delisting.pdf#page=16
4. **DSE — List of Listed Companies as on 04-Jan-2013**, page 7, entry 342. Records BHARATPUR NUTRITIONAL PRODUCTS LTD, file no. 3517. This is a historical directory entry, not a delisting order.  
   https://www.dseindia.org.in/list_of_companies.pdf#page=7
5. **DSE — List of Listed Companies as on 04-Jan-2013** and **DSE Delisted Companies register**. Direct exact-name searches did not locate BHUTTA PRINTING AND ALLIED INDUSTRIES LTD. in either register; the existing DSE file no. 6115 lead remains unverified.  
   https://www.dseindia.org.in/list_of_companies.pdf  
   https://www.dseindia.org.in/delisting.pdf

## Register corrections made

- **VFS-0091:** added CSE official scrip/listing/De-listed fields; kept CIN secondary-only.
- **VFS-0092:** separated BEMCO JACKS AND ALLIED PRODUCTS LTD from BEMCO JACKS & TOOLS LTD; no unsupported entity merge.
- **VFS-0093:** added CSE status and DSE's exact 12-Jul-2004 delisting event, keeping exchange lines separate.
- **VFS-0094:** added CSE status and DSE historical file number; no DSE delisting date inferred.
- **VFS-0095:** added CSE status and explicitly quarantined uncorroborated DSE/CIN leads.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 VARTA IDs are unique.
- Only VFS-0091 through VFS-0095 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 19 is not full issuer verification.** Continue VFS-0096 onward; resolve exact-name continuity, current legal status, final exchange orders, CIN/ISIN, RTA and IEPF.
