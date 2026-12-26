# Issuer evidence verification — batch 12 (VFS-0056 to VFS-0060)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Five existing issuer records in VFS ID order. No new issuers/cohorts or features added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0056 — SHYAM PRINTS & PUBLISHERS LTD.** | **PARTIALLY VERIFIED — notice-name only** | SEBI's 14-Sep-1999 vanishing-companies public notice lists the exact issuer name. | No CIN, scrip, ISIN, exchange admission, current legal status, RTA or IEPF evidence verified. |
| **VFS-0057 — SURYADEEP SALT REFINERY & CHEMICAL WORKS LTD.** | **PARTIALLY VERIFIED — regulatory name/order index** | SEBI's 1999 notice lists the issuer; SEBI's official 2000 debarred-company index also lists the exact name with order date 17-Dec-1999. | Underlying order, subsequent appeal/stay/compliance, CIN, exchange/security, current legal status, RTA and IEPF remain open. |
| **VFS-0058 — SPIL FINANCE LTD.** | **PARTIALLY VERIFIED — notice-name only** | SEBI's 14-Sep-1999 public notice lists the exact issuer name. | No CIN, scrip, ISIN, exchange admission, current legal status, RTA or IEPF evidence verified. |
| **VFS-0059 — STAR ELECTRONICS LTD.** | **PARTIALLY VERIFIED — notice-name and director-index references** | SEBI's 1999 notice lists the issuer; SEBI's official director-order index contains associated director-related entries. | No CIN, scrip, ISIN, exchange admission, current legal status, RTA or IEPF verified. Director index is not a company-level adjudication. |
| **VFS-0060 — STAR EXIM LTD.** | **PARTIALLY VERIFIED** | SEBI's 1999 notice and director-order index list the historical issuer name. SEBI's official ISIN directory lists STAR EXIM LIMITED / INE363401014 / ACTIVE. | No CIN or original exchange venue verified; ACTIVE is not proof of live trading. Current legal status, RTA and IEPF remain open. |

## Source register — authority, date and limitations

1. **SEBI — Vanishing Companies, Public Notice**, 14-Sep-1999. Includes Shyam Prints & Publishers Ltd., SuryaDeep Salt Refinery & Chemical Works Ltd., SPIL Finance Ltd., Star Electronics Ltd. and Star Exim Ltd. The notice establishes historical name inclusion only.  
   https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
2. **SEBI — Debarred Company Index**, entries for SuryaDeep Salt Refinery & Chemical Works Ltd., order date 17-Dec-1999. This is an index entry, not a substitute for the full underlying order or subsequent appeal/stay record.  
   https://www.sebi.gov.in/pmd/debarredco.html
3. **SEBI — Director-order index**, entries associated with Star Electronics Ltd. and Star Exim Ltd. These are director-related references, not proof of company-level adjudication or legal entity/security identity. No personal details are reproduced.  
   https://www.sebi.gov.in/pmd/debardirector1.html
4. **SEBI — ISIN directory, S**. Lists STAR EXIM LIMITED / INE363401014 / ACTIVE. This registry status does not prove live trading or identify the original exchange venue.  
   https://www.sebi.gov.in/isin/isin_s.html

## Register corrections made

- **VFS-0056:** retained exact SEBI notice-name and made the remaining legal/security work explicit.
- **VFS-0057:** added the official SEBI debarred-company index entry with its dated scope; underlying order remains pending.
- **VFS-0058:** retained name-only status and explicit primary-source gaps.
- **VFS-0059:** added SEBI director-order index as a scoped name reference only.
- **VFS-0060:** added the official SEBI ISIN directory entry; kept CIN, exchange venue and live status open.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 VARTA IDs are unique.
- Only VFS-0056 through VFS-0060 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 12 is not full issuer verification.** Continue VFS-0061 onward; resolve underlying orders, legal identity, exchange/security lifecycle, current status, RTA and IEPF gaps.
