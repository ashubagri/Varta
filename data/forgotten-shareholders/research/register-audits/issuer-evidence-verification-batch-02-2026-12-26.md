# Issuer evidence verification — batch 02 (VFS-0006 to VFS-0010)

**Date:** 26 December 2026 (IST)  
**Baseline:** batch 01 branch based on main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`.  
**Scope:** Five existing issuer records, checked against primary source material. This is not a nationwide denominator.

## Verification standard

A primary source verifies only the fields it actually states. The 2010 MCA list is a government historical register of companies identified in the vanishing-company programme; it supplies name, address, incorporation date and issue size, not a present CIN, stock-exchange admission, ISIN, current legal status or shareholder entitlement.

## Results

| VARTA ID | Primary evidence verified | Still unresolved |
|---|---|---|
| VFS-0006 — AMIGO EXPORTS LTD. | MCA's 2010 List of Vanishing Companies records the exact name, Chennai address, incorporation date 17-Nov-1989 and issue size ₹3.30 crore. The MCA-hosted list and SEBI investor regional list are primary historical references. | CIN, exchange admission/delisting order, scrip, ISIN, current legal status and RTA not established. |
| VFS-0007 — ANKUSH FINSTOCK LTD. | MCA-hosted NBFC register records ANKUSH FINSTOCK LIMITED and CIN L65910GJ1993PLC019936. Issuer-originated BSE filing dated 15-Jul-2017 confirms the same CIN and BSE scrip 531519. | Evidence is historical. Current BSE status, any delisting/suspension, ISIN/depository lifecycle, current MCA status and current RTA require refreshed primary sources. |
| VFS-0008 — AQUA DEV INDIA LTD. | MCA's 2010 List of Vanishing Companies records exact name, Ongole address, incorporation date 31-May-1993 and issue size ₹8.30 crore. | CIN, historical exchange admission/security, ISIN, current legal status and RTA not established. |
| VFS-0009 — ARROW SECURITIES LTD. | SEBI's 14-Sep-1999 public notice lists the exact historical name and Ahmedabad address. | Notice-name only. No CIN, exchange admission, scrip, ISIN, current status or legal successor verified. Do not substitute similarly named modern businesses. |
| VFS-0010 — AVR SECURITIES LTD. | MCA's 2010 List of Vanishing Companies records the issuer name, Coimbatore address, incorporation date 14-Nov-1994 and issue size ₹2.47 crore. | CIN, historical exchange admission/security, ISIN, current legal status and RTA not established. |

## Register correction

- VFS-0007: moved the MCA-hosted primary register reference into `primary_source_urls`; kept the issuer-originated 2017 BSE filing in the separate source field because the retrieved copy is hosted on a third-party mirror; corrected the source assessment and provenance label.
- No CIN, scrip or status was inferred for VFS-0006, VFS-0008, VFS-0009 or VFS-0010 beyond what their primary sources state.

## Primary references

- MCA List of Vanishing Companies (4-Jun-2010): https://www.mca.gov.in/MCA21/dca/RegulatoryRep/pdf/Vanishing_Companies_4jun2010.pdf
- MCA-hosted NBFC Companies register: https://www.mca.gov.in/LLP/dca/RegulatoryRep/pdf/Nbfc_Companies.pdf#page=3
- SEBI 14-Sep-1999 public notice: https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
- SEBI investor regional list: https://investor.sebi.gov.in/pdf/Southern-Region.pdf
- Issuer-originated Ankush Finstock filing dated 15-Jul-2017 (third-party-hosted copy): https://bsmedia.business-standard.com/_media/bs/data/announcements/bse/15072017/a9fb9c30-b2f6-4ff3-b2ed-0f77a2bae264.pdf#page=1

## Acceptance

**Batch 02 is partially verified, not fully closed.** The primary-source fields are now corrected for VFS-0007. VFS-0006, 0008 and 0010 have verified historical MCA-list facts but no verified security bridge. VFS-0009 remains a SEBI notice-name lead only. Continue with VFS-0011 onward.
