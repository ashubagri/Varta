# Historical issuer identity research — batch 04

Date: 2026-12-24  
Repository: https://github.com/ashubagri/Varta  
Base: `main` at `69cff183e8f3f744c57cd1fd329d9d521db09d03`  
Branch: `research/vanishing-issuer-identity-batch-04-2026-12-24`

## Scope and result

Four historical SEBI vanishing-company leads were reviewed: VFS-0002 Aditya Alkaloids, VFS-0003 Advance Bio-Coal (India), VFS-0004 Alps Motor Finance and VFS-0005 Ami Ganga Infrastructure.

This batch adds primary historical evidence and, for Alps Motor Finance, a corroborated historical issuer/CIN/ISIN cross-check. It does not establish four current issuers or current RTAs. No annual report or original IEPF-2/IEPF-4 receipt was newly verified; the annual-report workqueue is unchanged.

## Findings

### VFS-0002 — ADITYA ALKALOIDS

- SEBI's September 1999 public notice records the exact historical notice name and Hyderabad address: https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
- SEBI's list of section 11B orders dated 17-Dec-1999 includes named promoters/directors in relation to Aditya Alkaloids: https://www.sebi.gov.in/sebi_data/docfiles/21174_t.html
- A similar-name MCA list entry for ADITHYA ALKALOIDS PVT. LTD. (CIN U24299TG1991PTC013010) is not treated as the same issuer. No primary bridge was found.
- Status remains Pending: no verified CIN/current issuer/security continuity/RTA/claim route.

### VFS-0003 — ADVANCE BIO-COAL (INDIA) LTD.

- SEBI's September 1999 public notice records the exact historical notice name and Vadodara address: https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
- SEBI's 2009 section 11B list records named promoters/directors in relation to the issuer: https://www.sebi.gov.in/sebi_data/docfiles/21174_t.html
- A secondary MCA-derived profile suggests CIN L10102GJ1994PLC023901, but this batch did not retrieve a primary issuer/security document that bridges that CIN to the historical notice lead. It is not promoted to verified identity. Secondary profile: https://www.zaubacorp.com/ADVANCE-BIO-COAL-INDIA-LIMITED-L10102GJ1994PLC023901
- Status remains Pending: no verified current issuer, ISIN continuity or RTA recipient.

### VFS-0004 — ALPS MOTOR FINANCE LTD.

- SEBI's September 1999 notice records the historical notice name/address: https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
- NSDL's May-2020 issuer directory records ALPS MOTOR FINANCE LIMITED and ISIN IN8729P01021: https://nsdl.co.in/downloadables/Issuer%20Details%20May%202020.pdf#page=177
- The Government CDM provisional listed-company list records CIN L65923DL1987PLC027305 and BSE as exchange: https://cdnbbs.s3waas.gov.in/s3e2ad76f2326fbc6b56a45a56c59fafdb/uploads/2023/06/2023061514.pdf#page=126
- A BSE-filed Regulation 7(3) certificate dated 04-Nov-2020 independently prints CIN L65923DL1987PLC027305, BSE scrip 538423 and symbol ALPSMOTOR: https://bsmedia.business-standard.com/_media/bs/data/announcements/bse/04112020/0332cb7e-2bf1-4457-8c78-62a91f9d8137.pdf#page=1
- Secondary profiles report compulsory delisting in Aug-2024, but the operative BSE delisting order was not retrieved. No current RTA appointment or successor security is established.
- Status is Partial, not Verified: issuer name/CIN/ISIN historical cross-check recorded; current RTA and operative delisting evidence remain open.

### VFS-0005 — AMI GANGA INFRASTRUCTURE LTD.

- SEBI's September 1999 notice records the exact historical notice name and Ahmedabad address: https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
- The 2003 Parliamentary Standing Committee on Finance report lists the exact issuer name, Gujarat and incorporation date 18-Feb-1995: https://eparlib.sansad.in/bitstream/123456789/64610/1/13_Finance_41.pdf#page=16
- SEBI's 2009 section 11B list also records named directors in relation to the issuer: https://www.sebi.gov.in/sebi_data/docfiles/21174_t.html
- These establish a historical issuer lead only. CIN, current legal status, ISIN/security continuity, current issuer and RTA remain unverified.
- Status remains Pending.

## Register treatment

Only the four corresponding rows in `issuer-rta-contact-directory.csv` were updated. No current RTA email, phone or postal destination was invented. No annual-report row was upgraded based on company-profile snippets or historical notices. No investor-level data was accessed.

## Remaining work

1. Obtain primary MCA company master / public-document records for VFS-0002, VFS-0003 and VFS-0005, subject to lawful public access and portal terms.
2. Retrieve the operative BSE compulsory-delisting order for VFS-0004 and establish current RTA/claim route from a current issuer or exchange primary source.
3. Search issuer-period annual reports and IEPF-2/IEPF-4 issuer-level filings only where the legal issuer identity is sufficiently established.
4. Continue in bounded batches; do not mark a company/year checked merely because a search returned no result.

## Validation boundary

A historical notice, committee list, secondary corporate profile or old ISIN directory entry is not proof of an individual's holding or entitlement. The four leads remain non-exhaustive research candidates. No merge, deployment or main-branch write was performed.
