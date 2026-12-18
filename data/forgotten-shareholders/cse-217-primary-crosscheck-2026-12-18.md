# CSE 217 cohort — primary exchange cross-check batch (18 December 2026)

## Scope and method

Cross-checked the first four names in the Calcutta Stock Exchange (CSE) notice CSE/LD/15801/2023 dated 23 March 2023 against the CSE's currently indexed company database and, where exposed, the CSE company-detail page. Retrieval date: 18 December 2026. This is an exchange-record reconciliation batch, not a legal-issuer identity or successor-security conclusion.

Primary sources:
- CSE notice, dated 23-Mar-2023, “Notice” listing 217 companies being delisted under Rule 21(2)(b) of the Securities Contracts (Regulation) Rules, 1957: https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf (first page; serials 1–4).
- CSE company database, live indexed records: https://www.cse-india.com/listi/database
- CSE company detail endpoint, where the legacy record is exposed: https://www.cse-india.com/listi/company

## Evidence records

| CSE notice serial | Notice name | Scrip as printed in notice | Current CSE database record | Listing date in database | Classification |
|---:|---|---:|---|---|---|
| 1 | A C E LABORATORIES LTD | 11064 | 011064; De-listed | 1993-10-19 | Conflicting: CSE database says De-listed, while the separate CSE company-detail record surfaced in search says trading SUSPENDED. Preserve both source observations; obtain the operative order/status history before resolving. |
| 2 | A R M POLYMERS LTD | 11077 | Not re-confirmed in this batch | 1994-08-07 in the existing queue's earlier CSE record | Partial: 2023 notice entry and earlier CSE detail observation exist; current database page not independently re-confirmed in this run. Do not promote to fully verified current status. |
| 3 | ABNER PHARMACEUTICALS LTD | 11160 | 011160; De-listed | 1987-05-02 | Consistent exchange-level observations: included in 2023 delisting notice and current CSE database status De-listed. |
| 4 | AIRCOMMAND AIRTECHNICS LTD | 11086 | 011086; De-listed | 1993-08-13 | Consistent exchange-level observations: included in 2023 delisting notice and current CSE database status De-listed. |

## Interpretation controls

1. The notice wording says the listed companies “are being delisted” by following Rule 21(2)(b); the notice itself is evidence of an exchange delisting action/notice, not proof of a shareholder payout, dissolution, winding up, successor, or claim entitlement.
2. CSE database status is an exchange-maintained current index observation. It is not a substitute for the operative order and effective date where those are needed.
3. The A C E LABORATORIES LTD discrepancy is deliberately retained as **conflicting**. Do not collapse “Suspended” into “De-listed”; do not infer which page is stale without a dated order or CSE clarification.
4. No CIN, ISIN, BSE/NSE identifier, security class, corporate action, successor entity, RTA, or investor claim route was established for these four records by the sources used in this batch. Those fields remain unresolved.
5. No investor-level information was collected or copied.

## Provenance and quality

- Notice title/date/reference: CSE “Notice”, 23-Mar-2023, CSE/LD/15801/2023, page 1, serials 1–4.
- Database title: CSE Company Database; live indexed entries for ABNER PHARMACEUTICALS LTD and AIRCOMMAND AIRTECHNICS LTD surfaced on 18-Dec-2026. The database states that its information is based on the latest data available with the Exchange and that errors/omissions are regretted.
- Conflicting ACE detail: CSE company-detail record for scrip 11064 reports “Status of Trading (Active/Suspended): SUSPENDED”; the database index for the same name/code reports “De-listed”.
- Retrieval date: 18-Dec-2026.
- Hashes: not recorded; web search results did not expose downloadable response bytes suitable for a reproducible content hash.
- Record count: 4 notice entries; 2 current database entries confirmed as De-listed; 1 cross-source conflict; 1 current database re-check incomplete.
- Validation: manually checked notice serial/name/code against the indexed CSE entries; retained differing code formatting (11064 vs 011064 etc.) as source representations; no identity merge performed.

## Next actions

- Obtain CSE's operative Rule 21(2)(b) delisting order/effective-date record for each issuer, especially ACE.
- Resolve exact CIN/name history through MCA company master and name-change evidence.
- Resolve equity security identifiers and cross-exchange listings through original BSE/NSE/depository/issuer evidence.
- Verify any successor only against scheme, exchange, depository, issuer or RTA primary records.
- Keep all four issuer claim routes unresolved until the responsible company/IEPF/RTA route is evidenced.
