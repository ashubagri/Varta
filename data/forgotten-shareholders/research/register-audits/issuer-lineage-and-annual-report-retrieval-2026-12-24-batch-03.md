# Issuer lineage, annual-report retrieval and RTA verification — batch 03

**Review date:** 2026-12-24  
**VARTA ID:** VFS-0018 — historical notice name: DHRUV MAKHAN (INDIA) LTD.  
**Base main SHA:** `28dd4cfd42024044f71437b6bbca292653bd181e`

## Finding: source-supported name and legal-identity chain

The available issuer/regulator documents support the following chain:

1. **Dhruv Makhan (India) Limited** — SEBI's 2003 open-offer letter identifies Dhruv Makhan (India) Limited as the target company and describes its incorporation and registered office: https://www.sebi.gov.in/takeover/druvlof.pdf
2. **Vaghani Techno-Build Limited** — SEBI's 2024 letter of offer states that the target was incorporated as Dhruv Makhan (India) Limited on 06-Oct-1994 and that its name was changed to Vaghani Techno-Build Limited by certificate dated 10-Oct-2006: https://www.sebi.gov.in/sebi_data/commondocs/aug-2024/Vaghani%20Techno-Build%20Limited_DLOO_p.pdf
3. **Emrock Corporation Limited** — the issuer-hosted FY2025-26 annual report identifies Emrock Corporation Limited as formerly Vaghani Techno-Build Limited and gives current CIN `L41001GJ1994PLC168513`: https://emrockgroup.com/wp-content/uploads/2026/09/32nd-Annual-Report.pdf

The FY2025-26 report further records that the registered office moved from Maharashtra to Gujarat, a fresh certificate was issued on 07-Oct-2025, and the CIN changed to `L41001GJ1994PLC168513`. It records the change of name to Emrock Corporation Limited by certificate dated 01-Dec-2025. This explains why the FY2024-25 report carries the earlier CIN `L41001MH1994PLC187866`; the two CINs are not silently merged or treated as simultaneous current identifiers.

## Annual reports retrieved

| Financial year | Document | Filing/letter date | Status |
|---|---|---|---|
| FY2024-25 | https://emrockgroup.com/wp-content/uploads/2026/04/Annual-Report_2025.pdf | 04-Sep-2025 BSE submission notice | Retrieved; detailed review pending |
| FY2025-26 | https://emrockgroup.com/wp-content/uploads/2026/09/32nd-Annual-Report.pdf | 05-Sep-2026 | Retrieved; detailed review pending |

The reports were checked for cover identity, financial year, report type, BSE scrip context and issuer/RTA details. This is source retrieval and document-identity validation, not a completed substantive review of every financial statement, corporate-governance disclosure or IEPF statement.

## Current issuer/RTA details from issuer-originated FY2025-26 report

- Current issuer: **Emrock Corporation Limited**
- CIN: `L41001GJ1994PLC168513`
- BSE scrip: `531676`
- Current RTA named: **Accurate Securities & Registry Private Limited**
- RTA postal address: B1105-1108, K P Epitome, Near Makarba Lake, Near Siddhi Vinayak Towers, Makarba, Ahmedabad – 380051, Gujarat.
- Issuer email shown in the FY2025-26 report: `emrockltd@gmail.com`.
- The FY2024-25 issuer annual report additionally publishes RTA email `info@accuratesecurities.com` and telephone `+91-79-48000319`. These contact details are from the prior-year report and should be reconfirmed before physical dispatch.

The FY2025-26 report's Board/issuer section names Accurate as RTA; its shareholder instructions also explicitly identify Accurate as the RTA. The FY2024-25 report provides the RTA's postal address, telephone and email. This is stronger than an unrelated third-party directory listing.

## Register changes

- Updated VFS-0018 in `issuer-rta-contact-directory.csv` with current issuer, current CIN, RTA name and address, and dated source URLs. The RTA email/phone are preserved with an explicit prior-year source-vintage caveat.
- Updated only FY2024-25 and FY2025-26 VFS-0018 rows in `issuer-year-coverage.csv` with the retrieved report URLs, dates and retrieval status.
- Kept FY2021-22, FY2022-23 and FY2023-24 report rows open.
- Kept IEPF-2, IEPF-4 and unclaimed-suspense notice statuses open. Annual reports do not substitute for original issuer-specific MCA filing receipts.
- Do not infer any investor's holding, folio, share quantity or entitlement from this corporate identity chain.

## Source limitations and next work

1. Confirm current RTA email and telephone immediately before dispatch using the issuer's latest investor page or a current issuer-originated filing.
2. Review the full FY2024-25 and FY2025-26 reports for unclaimed dividend, suspense-account and IEPF disclosures; this batch did not verify the original IEPF-2/IEPF-4 receipts.
3. Search earlier FY2021-22 to FY2023-24 annual reports using issuer/exchange archives and record only the exact year-specific document.
4. Obtain primary MCA name-history/master-data documents if available to corroborate the regulator/issuer-reported CIN migration independently.

**Outcome:** Two annual-report documents retrieved for one successor issuer; one historic name chain and current RTA name/address supported by primary SEBI and issuer-originated documents. Detailed report review and IEPF filing-receipt verification remain incomplete.
