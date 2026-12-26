# Issuer evidence verification — batch 14 (VFS-0066 to VFS-0070)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Five existing issuer records in VFS ID order. No new issuers/cohorts or features added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0066 — VIPUL SECURITIES LTD.** | **PARTIALLY VERIFIED** | SEBI's official regional vanishing-company list records incorporation 11-Aug-1994 and issue size ₹3.00 crore. SEBI's 1999 notice lists the issuer. SEBI's official ISIN directory lists INE598401011 / ACTIVE. | No CIN, exchange venue, current trading/legal status, RTA or IEPF verified. ACTIVE is not live trading. |
| **VFS-0067 — WALKER INDIA LTD.** | **PARTIALLY VERIFIED** | SEBI's 1999 notice lists the issuer. SEBI's official ISIN directory lists WALKER INDIA LIMITED / INE309401011 / ACTIVE. | No CIN, exchange venue, current trading/legal status, RTA or IEPF verified. ACTIVE is not live trading. |
| **VFS-0068 — WELCOME COIR INDUSTRIES LTD.** | **PARTIALLY VERIFIED** | SEBI's 1999 notice lists the issuer. SEBI's official ISIN directory lists WELCOME COIR INDUSTRIES LIMITED / INE437001014 / ACTIVE; an official SEBI circular annexure records the same ISIN with circular date 26-Dec-2001. | No CIN, original exchange venue, current trading/legal status, RTA or IEPF verified. |
| **VFS-0069 — WINFARM AGRO INDS LTD.** | **PARTIALLY VERIFIED** | SEBI's 1999 notice uses the abbreviated issuer name; SEBI's official ISIN directory lists WINFARM AGRO INDUSTRIES LTD / INE592001015 / ACTIVE. | Certified name continuity, CIN, exchange venue, current trading/legal status, RTA and IEPF remain open. ACTIVE is not live trading. |
| **VFS-0070 — ZED INVESTMENTS LTD.** | **PARTIALLY VERIFIED** | SEBI's official Northern Region list records incorporation 16-Nov-1993 and issue size ₹2.8 crore. SEBI's 1999 notice lists the issuer. MCA's CMC minutes dated 05-Jul-2005 record that an ROC Delhi FIR against Zed Investments Ltd. had not been registered by police despite efforts and was discussed with Delhi Police. | No CIN, scrip, ISIN, current legal status, RTA or IEPF verified. FIR coordination is not proof of a registered FIR, prosecution or conviction. |

## Source register — authority, date and limitations

1. **SEBI — Vanishing Companies, Public Notice**, 14-Sep-1999. Includes Vipul Securities Ltd., Walker India Ltd., Welcome Coir Industries Ltd., Winfarm Agro Industries Ltd. and Zed Investments Ltd. It establishes historical name inclusion only.  
   https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
2. **SEBI — Vanishing Companies: Western Region**, page 2. Records Vipul Securities Ltd., incorporation date 11-Aug-1994 and issue size ₹3.00 crore.  
   https://investor.sebi.gov.in/pdf/Western-region.pdf#page=2
3. **SEBI — ISIN directory, V**. Lists Vipul Securities Ltd. / INE598401011 / ACTIVE.  
   https://www.sebi.gov.in/isin/isin_v.html
4. **SEBI — ISIN directory, W**. Lists Walker India Limited / INE309401011 / ACTIVE, Welcome Coir Industries Limited / INE437001014 / ACTIVE and Winfarm Agro Industries Ltd / INE592001015 / ACTIVE. These are registry fields, not proof of live trading.  
   https://www.sebi.gov.in/isin/isin_w.html
5. **SEBI — Circular annexure**, page 165. Records Welcome Coir Industries Ltd. / INE818C01013 / circular date 26-Dec-2001. This is an additional historical ISIN record; the current SEBI directory lists INE437001014. Preserve both until depository/exchange lifecycle evidence resolves whether the identifiers are related.  
   https://www.sebi.gov.in/sebi_data/commondocs/chapter7anna_p.pdf#page=165
6. **SEBI — Vanishing Companies: Northern Region**, page 3. Records Zed Investments Ltd., incorporation date 16-Nov-1993 and issue size ₹2.8 crore.  
   https://investor.sebi.gov.in/pdf/Northern-Region.pdf#page=3
7. **MCA — Minutes of the 15th Coordination and Monitoring Committee meeting**, 05-Jul-2005, page 5. Records an FIR coordination issue involving Zed Investments Ltd.; it says the FIR had not been registered by police despite efforts and that the issue was raised with Delhi Police. This is an administrative meeting record, not a police/court disposition.  
   https://www.mca.gov.in/Ministry/vanish/minutes.pdf#page=5

## Register corrections made

- **VFS-0066:** added SEBI regional incorporation/issue-size context and official ISIN.
- **VFS-0067:** added official ISIN directory entry; kept CIN and venue open.
- **VFS-0068:** added official ISIN directory and 2001 circular entry; preserved the two different ISINs as separate evidence until lifecycle reconciliation.
- **VFS-0069:** added official ISIN directory entry and retained the abbreviated/full-name continuity question.
- **VFS-0070:** added SEBI regional cohort evidence and MCA CMC minutes with exact FIR-status limitations.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 VARTA IDs are unique.
- Only VFS-0066 through VFS-0070 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 14 is not full issuer verification.** Continue VFS-0071 onward; resolve legal identity, CIN, exchange/security lifecycle, current status, RTA and IEPF gaps.
