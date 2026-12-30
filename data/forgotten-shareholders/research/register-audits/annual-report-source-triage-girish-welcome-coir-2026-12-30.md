# Annual-report source triage — Girish Hotels and Welcome Coir cohorts — 30-Dec-2026

**Repository:** `ashubagri/Varta`  
**Scope:** issuer-year coverage rows VFS-0023 and VFS-0068 (FY2021-22 through FY2025-26; ten issuer-period rows).  
**Purpose:** record source discovery and conflicting leads without upgrading unverified filing/status claims.

## VFS-0023 — GIRISH HOTELS RESORTS AND HEALTH FARM LTD.

### Primary source located
- MCA's official *List of Companies/LLPs registered during the year 1991* lists Girish Hotels Resorts and Health Farm Ltd., CIN `L55101GJ1991PLC015136`, registration date 04-Mar-1991 (PDF page 83 / table row 4353): https://www.mca.gov.in/Ministry/pdf/llpreg_1991.pdf#page=83
- The MCA document explicitly states that the registration list includes entities irrespective of current status. It establishes the registration identity/date shown in that list only; it does not establish present status, exchange listing, later filings or FY annual-report availability.

### Secondary discovery leads — not accepted as primary evidence
- ZaubaCorp's company profile reports last AGM 29-Sep-2018 and last balance sheet 31-Mar-2018: https://www.zaubacorp.com/GIRISH-HOTELS-RESORTS-AND-HEALTH-FARM-LTD-L55101GJ1991PLC015136
- The Company Check reports the same historical dates and identifies the same CIN: https://www.thecompanycheck.com/company/girish-hotels-resorts-and-health-farm-ltd/L55101GJ1991PLC015136
- A search for issuer-hosted or exchange-hosted annual-report PDFs for FY2021-22 through FY2025-26 did not locate a report in this pass. No source retrieved here proves that the company did not file those years.

### Disposition
- Keep all five FY2021-22–FY2025-26 annual_report_status values as **Not yet checked**. Do not mark them "not filed" from secondary profile pages or failed discovery.
- No annual-report document URL or filing date added.
- Next evidence required: MCA company master and filing-history records; primary BSE/stock-exchange annual-report or compliance archive; issuer/RTA confirmation. If portal access is restricted, record the precise access outcome and keep the row open.

## VFS-0068 — WELCOME COIR INDUSTRIES LTD.

### Primary source located
- An official MCA director-defaulter PDF contains the company name and CIN `U25111DL1989PLC038769` in a director association table (PDF page 99): https://www.mca.gov.in/LLP/dca/Defaulters_List/DIRLIST13_02400000_02700000.pdf#page=99
- This is a historical director-listing document. It does **not** establish current company status, current listing status, delisting, annual-report filing history or a successor security.

### Conflicting secondary discovery leads — not accepted as primary evidence
- ZaubaCorp reports "Strike Off", last AGM 01-Jul-2019 and last balance sheet 31-Mar-2019: https://www.zaubacorp.com/WELCOME-COIR-INDUSTRIES-LIMITED-U25111DL1989PLC038769
- InstaFinancials reports the same historical balance-sheet/AGM dates and strike-off status: https://www.instafinancials.com/company/welcome-coir-industries-limited-U25111DL1989PLC038769
- Moneycontrol's historical listing details page displays BSE code 531564 and ISIN `INE818C01013`, while the page also says the security is not currently listed/traded: https://www.moneycontrol.com/company-facts/welcomecoirindustries/listing/WCI01
- Moneycontrol's notices page says the stock is not traded on NSE/BSE and shows no announcements: https://www.moneycontrol.com/company-notices/welcomecoirindustries/notices/WCI01/
- No issuer-hosted or exchange-hosted annual-report PDF for FY2021-22 through FY2025-26 was located in this pass. These secondary pages are inconsistent as to historical versus current listing status and cannot establish a legal strike-off or operative exchange exit.

### Disposition
- Keep all five FY2021-22–FY2025-26 annual_report_status values as **Not yet checked**. Do not mark "not filed".
- No annual-report document URL or filing date added.
- Keep current legal status, historical BSE code/ISIN and any exit/delisting relationship separate. Do not use the displayed BSE code/ISIN as a verified security join.
- Next evidence required: certified MCA master/status and filing-history extracts; original BSE admission/suspension/delisting/exit records and historical security master; issuer/RTA or depository evidence for the ISIN lifecycle. If primary records cannot be retrieved, preserve the conflict and quarantine the mapping.

## Register update made

In `data/forgotten-shareholders/issuer-year-coverage.csv`, all ten affected issuer-period rows now carry:
- last_checked = `2026-12-30`;
- varta_reviewed_on = `2026-12-30`;
- a research_note describing the search scope, primary evidence located, secondary leads, limits and next required evidence.

The following fields were deliberately **not** promoted or populated: annual_report_status, document_url, filing_date, IEPF-2/IEPF-4 status, RTA status, CIN/ISIN canonical mapping and issuer legal status.

## Evidence rule

A search result or third-party company profile is a discovery lead, not a substitute for an issuer filing, certified MCA record, operative exchange notice or depository record. Failure to find a report in this bounded search is not proof of non-filing. These ten rows remain open and do not reduce the 331-row unchecked annual-report count by being labelled complete.
