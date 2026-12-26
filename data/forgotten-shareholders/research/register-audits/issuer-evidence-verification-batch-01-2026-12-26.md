# Issuer evidence verification — batch 01 (VFS-0001 to VFS-0005)

**Date:** 26 December 2026 (IST)  
**Base:** `main` at `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`  
**Scope:** First five rows of `issuer-verification-register.csv`. This is a bounded evidence audit, not a national coverage claim.

## Verification standard

A source can verify only the proposition it actually states. SEBI's 14-Sep-1999 public notice identifies companies and addresses in a show-cause process; it is not a final adjudication, a current-status certificate, proof of a shareholding, or proof of a security identifier. A CIN, exchange scrip, ISIN, successor link and current RTA each require their own primary evidence.

## Results

| VARTA ID | Verified from primary evidence | Still unresolved / treatment |
|---|---|---|
| VFS-0001 — ACME SPINNERS LTD. | SEBI's 14-Sep-1999 notice lists the exact historical name and Bidar address. MCA-hosted company list search result records ACME SPINNERS LIMITED with CIN L01711KA1992PLC013218. | Secondary MCA-derived profiles report U-prefix CIN; retain L/U conflict until current MCA master and certified CIN history are obtained. No primary BSE admission, scrip or ISIN bridge verified. |
| VFS-0002 — ADITYA ALKALOIDS | SEBI's 1999 notice and 14-Aug-2001 director-debarment list independently identify the historical issuer name. | No primary CIN, BSE scrip, ISIN, delisting order or successor link verified. The similarly named private-company candidate is not joined to the historical issuer. |
| VFS-0003 — ADVANCE BIO-COAL (INDIA) LTD. | SEBI's 1999 notice and 2001 company-debarment list verify the historical issuer name and address. | Candidate CIN L10102GJ1994PLC023901 and BSE code 531271 remain secondary-only. Moneycontrol displays code 531271 but also states the company is not listed on BSE/NSE and provides no ISIN. The code is not accepted as proof of historical listing. |
| VFS-0004 — ALPS MOTOR FINANCE LTD. | NFRA's official CDM reconciliation confirms ALPS MOTOR FINANCE LIMITED, CIN L65923DL1987PLC027305, Active and BSE-listed at 31-Mar-2021. An issuer-originated filing dated 04-Nov-2020 confirms CIN and BSE scrip 538423. | A secondary index reports compulsory delisting effective 26-Aug-2024. Original BSE order not captured; current exchange status remains unverified. Current MCA status and ISIN lifecycle also need refresh. |
| VFS-0005 — AMI GANGA INFRASTRUCTURE LTD. | SEBI notice verifies historical name/address. NFRA's official 2019 CDM extract identifies AMIGANGA INFRASTRUCTURE LIMITED, CIN L45201GJ1995PLC026762, ACTV status and Ahmedabad/Vadodara exchange references at 31-Mar-2019. | Certified MCA name/spacing history and original Ahmedabad/Vadodara exchange admission/exit records are still needed. No BSE/NSE scrip, ISIN or successor is inferred. Current legal status is not refreshed. |

## Corrections made to the working register

1. VFS-0003 now explicitly quarantines the unverified CIN/scrip leads and records the contradiction in the secondary listing page.
2. VFS-0004 now carries the NFRA source in the primary-source field, distinguishes the issuer-originated BSE filing copy, and records the 2021 verified listing snapshot separately from the later unverified delisting lead.
3. VFS-0005 now states the dated NFRA 2019 status and exchange scope instead of leaving the historical status vague.

No source row was deleted, no holder-level information was added, and no candidate was upgraded to a verified security or entitlement.

## Primary references

- SEBI 14-Sep-1999 public notice: https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
- SEBI director-debarment list dated 14-Aug-2001: https://www.sebi.gov.in/pmd/debardirector.html
- SEBI company-debarment list dated 30-Apr-2001: https://www.sebi.gov.in/pmd/debarredco.html
- MCA-hosted ACME company list: https://www.mca.gov.in/LLP/dca/EES_Companies_List/CompanyListA_F.pdf#page=35
- NFRA listed-company CDM reconciliation (ALPS, p.126): https://cdnbbsr.s3waas.gov.in/s3e2ad76f2326fbc6b56a45a56c59fafdb/uploads/2023/06/2023061514.pdf#page=126
- NFRA 2019 CDM extract (AMI GANGA/AMIGANGA): https://cdnbbsr.s3waas.gov.in/s3e2ad76f2326fbc6b56a45a56c59fafdb/uploads/2023/02/2023021095.pdf#page=8
- Issuer-originated ALPS BSE filing (third-party-hosted copy): https://bsmedia.business-standard.com/_media/bs/data/announcements/bse/04112020/0332cb7e-2bf1-4457-8c78-62a91f9d8137.pdf#page=1
- Secondary conflicting Advance Bio-Coal listing page: https://www.moneycontrol.com/company-facts/advancebio-coal%28india%29ltd/listing/ABC04

## Acceptance

**Batch 01 is partially verified, not fully closed.** The historical SEBI notice-name observations are verified for all five. Legal identity/security/current status are verified only to the precise dated extent stated above. Remaining evidence gaps stay open. Continue with VFS-0006 onward using the same standard.
