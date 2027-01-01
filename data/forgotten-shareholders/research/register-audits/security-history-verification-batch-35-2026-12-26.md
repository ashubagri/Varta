# Security-history verification batch 35 — 26-Dec-2026

## Scope
Bounded review of existing records SEC-0016–SEC-0020 only. No new rows, VARTA IDs, issuer cohorts or personal-holder data.

## Primary documents inspected
1. **CSE Notice CSE/LD/15801/2023, dated 23-Mar-2023, “Notice”** — official CSE PDF, page 1, table serials 1–6. It lists CSE scrips 11064 (A C E Laboratories), 11077 (A R M Polymers), 11160 (Abner Pharmaceuticals), 11086 (Aircommand Airtechnics), 11186 (Alexcon Extrusions) and 11095 (Anand Cotspin) among 217 companies being delisted under Rule 21(2)(b). It proves inclusion in that notice, not a separately stated company-specific implementation date.
   URL: https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1
2. **CSE Company Database**, current page observed 26-Dec-2026, Aircommand Airtechnics entry: scrip 011086, status De-listed, listing date 1993-08-13 and paid-up capital Rs.152,564,000. The page expressly cautions that its information is based on latest data available and may contain errors/omissions.
   URL: https://www.cse-india.com/listi/database/30
3. **DSE List of Suspended Companies as on 29-Oct-2012**, page 1: AIRCOMMAND AIRTECHNICS LTD, file 6406, suspension date 04-Mar-2002. This is a separate DSE identifier and does not prove security equivalence with CSE scrip 11086.
   URL: https://www.dseindia.org.in/suspended.pdf#page=1
4. **SEBI Adjudication Order Order/AA/AR/2019-20/5568**, dated 19-Nov-2019, pages 1–7, Aircommand Airtechnics Limited, matter of non-redressal of investor grievances. Pages 6–7 record 17 complaints dealt with, including duplicates and complaints outside SEBI's purview, and dispose the 2015 show-cause notice without penalty. This is a final adjudication outcome for that proceeding, not a current complaint-status statement or exchange-security crosswalk.
   URL: https://www.sebi.gov.in/sebi_data/attachdocs/nov-2019/1574163109822.pdf#page=6

## Record-level result
- **SEC-0016 A C E Laboratories:** CSE notice inclusion confirmed. Existing CSE profile/database listing-date and status discrepancies remain; no CIN, ISIN or individual effective delisting date inferred. No register-field change this batch.
- **SEC-0017 A R M Polymers:** CSE notice inclusion confirmed. Existing profile/database listing-date and status discrepancies remain. No register-field change this batch.
- **SEC-0018 Abner Pharmaceuticals / Genomics Biotech:** CSE notice inclusion confirmed. NSDL May-2001 document endpoint could not be opened in this run; the name/ISIN association remains a previously recorded lead, not newly re-verified here. No register-field change.
- **SEC-0019 Aircommand Airtechnics:** CSE database, CSE notice, DSE suspension list and final SEBI adjudication order inspected. Updated the record to state the precise scope of the 2019 adjudication: 17 complaints were dealt with, nine were outside SEBI's purview, three were attributed to Aircommand International rather than the noticee, two were duplicates, one concerned dividend declaration, and two had been disposed in 2012. SEBI disposed the SCN without penalty. No current grievance, CSE/DSE security equivalence, CIN, ISIN, RTA or holder entitlement is inferred.
- **SEC-0020 Alexcon Extrusions:** CSE notice inclusion and SEBI WTM order dated 31-May-2016 inspected. The order restrained market access/dealing until SCORES authentication and grievance resolution, effective immediately. It is a dated regulatory direction, not proof of current status or delisting. No register-field change.

## Validation
- Security-history register: 139 data rows, 14 columns, 139 unique record IDs.
- Changed record IDs: SEC-0019 only.
- Insertions: 0. Deletions: 0.
- No VFS IDs or issuer-verification rows changed.
- Existing BSL/Birla Corporation source correction preserved.

## Repository state and checks
- Main observed at start: bd012745047c529006a6ddcc92ec378c5cb03a49.
- PR #161 was Open, Draft, and mergeable at pre-write refresh.
- PR branch before batch: e0f3b9f8740aca0a74ae39ba5a17f0d0f3d3304d.
- Batch register commit: f4250402b6f01bc22492077595b19cb29da83f1e.
- Audit commit to follow on the same branch.
- Main is one commit ahead of the PR merge base; the intervening main commit adds shareholder guide pages and sitemap entries, not the security-history CSV. No rebase, force push, merge or direct main write was made.
- Exact-head workflow status must be checked for the final audit commit. No CI pass is claimed without that result.

## Remaining
Continue SEC-0021 onward in record-ID order. Keep all status and identifier conflicts explicit. Then process successor/name events, IEPF issuer filings, RTA evidence, annual-report coverage and remaining configured Finder registers. Do not publish a national denominator or coverage score until the configured registers are reconciled.
