# Issuer evidence verification — batch 17 (VFS-0081 to VFS-0085)

**Checked:** 26 December 2026 (IST)  
**Baseline:** main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; work remains on the dedicated verification branch.  
**Scope:** Five existing issuer records in VFS ID order. No new issuers/cohorts or features added.

## Findings

| VARTA ID | Result | Evidence inspected | Remaining |
|---|---|---|---|
| **VFS-0081 — ASHOK FASHIONS LTD.** | **CONFLICT — CSE date/status and SEBI ISIN status** | CSE's 2014 disclosure records scrip 11044, CIN=NA, initial listing 19-Dec-1992 and SUSPENDED/non-compliant status. Current CSE database labels scrip 011044 De-listed, listing date 17-Dec-1992. SEBI ISIN directory lists INE010501018 / ACTIVE. | Reconcile the two CSE dates, the CSE/SEBI status fields and the secondary CIN/former-name candidate. |
| **VFS-0082 — ASIA PACIFIC FINANCIAL SERVICES LTD.** | **CONFLICT — CSE/SEBI status** | CSE's 2014 disclosure records scrip 11050, CIN=NA, SUSPENDED/non-compliant status; current CSE database labels 011050 De-listed, listing date 05-Aug-1994. DSE's 2013 register separately lists file no. 7452. SEBI ISIN directory lists INE011101016 / ACTIVE. | Reconcile exchange/depository status; no CIN verified. |
| **VFS-0083 — ATMA STEELS LTD.** | **CONFLICT — CSE/SEBI status** | CSE database lists scrip 011034 De-listed, listing date 29-Nov-1990. DSE's 2013 register lists file no. 6005. SEBI ISIN directory lists INE014801018 / ACTIVE. | Three secondary CIN candidates remain unresolved; no CIN promoted. |
| **VFS-0084 — AURANGABAD PAPER MILLS LTD.** | **CONFLICT — CSE/SEBI status** | CSE database lists scrip 011115 De-listed, listing date 23-Mar-1991. DSE's 2013 register lists file no. 6090. SEBI ISIN directory lists INE015401016 / ACTIVE. | CIN L21093MH1990PLC058705 remains a candidate pending certified MCA master/name history. |
| **VFS-0085 — B C L FINANCIAL SERVICES LTD.** | **PARTIALLY VERIFIED — RBI NBFC CoR cancellation** | RBI's official cancelled-CoR list dated 09-May-2025 (list as at 31-Dec-2024), entry 525/page 15, lists B C L Financial Services Ltd., Kolkata, at 1/1 Camac Street. SEBI's 1999 notice lists BCL Financial Services Ltd. | RBI CoR cancellation is not company dissolution or equity delisting. The CSE database page for scrip 011213 could not be directly retrieved in this pass; no fresh CSE status claim is made. |

## Source register — authority, date and limitations

1. **CSE — SEBI-directed listed-company disclosure**, 2014, page 160. Records Ashok Fashions Ltd. (scrip 11044, CIN=NA, initial listing 19-Dec-1992, SUSPENDED/non-compliant) and Asia Pacific Financial Services Ltd. (scrip 11050, CIN=NA, SUSPENDED/non-compliant; initial listing date blank). These are dated disclosure fields, not current exchange status.  
   https://www.cse-india.com/listi/company/160
2. **CSE — Company Database**, page 160. Records Ashok Fashions Ltd. scrip 011044 as De-listed, listing date 17-Dec-1992; Asia Pacific Financial Services Ltd. scrip 011050 as De-listed, listing date 05-Aug-1994; and Atma Steels Ltd. scrip 011034 as De-listed, listing date 29-Nov-1990. CSE states that the information reflects latest data available to the Exchange and errors/omissions are regretted.  
   https://www.cse-india.com/listi/database/160
3. **CSE — Company Database**, page 180. Existing register reference for Aurangabad Paper Mills Ltd. scrip 011115 / De-listed / listing date 23-Mar-1991. Direct page retrieval was not available in this pass; treat the URL as an existing evidence lead pending successful retrieval.  
   https://www.cse-india.com/listi/database/180
4. **DSE — List of Listed Companies as on 04-Jan-2013**, pages 4–5. Records Asia Pacific Financial Services Ltd. / file no. 7452, Atma Steels Ltd. / file no. 6005, and Aurangabad Paper Mills Ltd. / file no. 6090. This is a historical DSE company directory, not current trading status.  
   https://www.dseindia.org.in/list_of_companies.pdf#page=5
5. **SEBI — ISIN directory, A**. Lists Ashok Fashions Limited / INE010501018 / ACTIVE; Asia Pacific Financial Services Limited / INE011101016 / ACTIVE; Atma Steels Limited / INE014801018 / ACTIVE; Aurangabad Paper Mills Limited / INE015401016 / ACTIVE. These are registry fields, not proof of live trading.  
   https://www.sebi.gov.in/isin/isin_a.html
6. **RBI — List of NBFCs and ARCs whose CoR has been cancelled**, dated 09-May-2025, list as at 31-Dec-2024, entry 525/page 15. Lists B C L Financial Services Ltd., Kolkata, with address 1/1 Camac Street. This is an NBFC regulatory registration status, not a Companies Act dissolution or equity delisting record.  
   https://www.rbi.org.in/hindi1/Upload/content/PDFs/NBFCsandARCsCancelled26032024.PDF#page=15
7. **SEBI — Vanishing Companies, Public Notice**, 14-Sep-1999. Lists BCL Financial Services Ltd. as a historical notice-name.  
   https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html

## Register corrections made

- **VFS-0081:** recorded both CSE listing dates and the SEBI ISIN-directory status; retained all differences and quarantined secondary CIN/former-name data.
- **VFS-0082:** added the CSE disclosure, CSE database, DSE historical file number and SEBI ISIN; kept CIN unresolved.
- **VFS-0083:** added CSE, DSE and SEBI ISIN evidence; kept the three secondary CIN candidates separate.
- **VFS-0084:** added CSE, DSE and SEBI ISIN evidence; kept the CIN as a candidate pending direct MCA verification.
- **VFS-0085:** corrected the RBI evidence to the actual official 09-May-2025 cancelled-CoR PDF, as at 31-Dec-2024. The previously linked RBI URL was unrelated and has been replaced. CSE page retrieval remains blocked.

## Validation and acceptance

- Issuer register remains **136 data rows / 18 columns**.
- CSV parse validation: every row has 18 fields; all 136 VARTA IDs are unique.
- Only VFS-0081 through VFS-0085 were edited in this batch.
- No new issuer/cohort, no investor-wise PII, no holder entitlement inference, no main-branch write, no merge and no deployment.
- **Batch 17 is not full issuer verification.** Continue VFS-0086 onward; reconcile CSE/SEBI/NSDL/CDSL statuses, certify CIN/name histories, verify current legal status, RTA and IEPF evidence.
