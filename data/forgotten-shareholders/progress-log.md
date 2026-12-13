# VARTA Forgotten Shareholders — progress log

## 13 December 2026 — repository audit and work queue reconciliation

### Core research register audit
Live default-branch CSVs were fetched directly from `ashubagri/Varta` and row-counted on this date.

| Register | Live rows | Verified/completed in this audit | Remaining / limitation |
|---|---:|---:|---|
| Annual-report issuer-period coverage | 350 | 10 marked as reviewed | 340 not yet reviewed |
| IEPF issuer filing index | 140 | 0 issuer-specific original IEPF-2/IEPF-4 filing records captured | 140 checks remain unverified; 70 IEPF-2 + 70 IEPF-4 |
| Issuer identity register | 70 | 70 issuer records present and retained for reconciliation | Presence of a row is not identity verification; CIN/ISIN/exchange/security continuity still requires issuer-specific primary evidence |

Annual-report review count is based only on rows whose `annual_report_status` begins `Reviewed`; merely located documents are not counted as reviewed. IEPF filing status is not treated as “not filed” when the record is simply absent. Restricted investor-wise IEPF data is not to be copied into VARTA.

### Research completed in this run
- Re-fetched and reconciled the three live CSV registers; no register rows were changed because this run did not complete new issuer-period source verification.
- Confirmed the current work queue remains 350 annual-report periods, with 10 reviewed and 340 pending.
- Confirmed 140 issuer/form checks remain in the IEPF index (70 IEPF-2, 70 IEPF-4); no issuer-specific original filing record is captured in this register snapshot.
- Confirmed 70 issuer identity records exist. A register entry is not proof that the legal entity, ISIN, exchange listing, delisting, or security continuity has been fully reconciled.
- Checked the repository's commercial workstream directory: customer-discovery guide, prospect research list, outreach drafts, pilot description and ACME internal methodology sample exist. Their existence is not evidence of interviews, enquiries, paid pilot acceptance or revenue.

### Commercial workstream
- Qualified prospects researched in the existing prospect list: 25 directory/research leads (not qualified demand and not interviews).
- Outreach drafts: prepared, not sent.
- Genuine professional interviews evidenced in repository: 0 of 5 target.
- Investor interviews evidenced: 0 of 5 target.
- Enquiries, accepted paid pilots, paying customers and revenue: 0.
- No outreach, forms, account registrations or paid activity was initiated. IEPFA claim filing and ordinary government/self-help information remain free.

### Product and release gates
The expanded VARTA value proposition was previously committed to the public forgotten-shareholders page and platform roadmap. This audit did not establish a new end-to-end functional test of the integrated Old Shares Problem Solver. No deployment or GitLab mirror success is claimed in this entry.

### Blockers and next priority
1. Complete the 340 outstanding annual-report period reviews with primary issuer reports and exact page/section evidence.
2. Verify the 140 IEPF-2/IEPF-4 issuer/form checks from permitted issuer-level/public evidence; distinguish restricted access, unavailable public records and confirmed filing evidence.
3. Reconcile all 70 issuer identities against MCA legal identity/name history, SEBI/depository ISIN evidence and BSE/NSE historical security records; obtain primary delisting/suspension orders where applicable.
4. Continue the free, privacy-first problem-solver only with source-backed route rules and browser-local inputs; do not collect investor identifiers or certificate images.
5. Begin commercial validation only through real interviews; the existing 25-name list is a research lead list, not demand.

### Files changed
- `data/forgotten-shareholders/progress-log.md` (this entry)

### Commit and workflow
- Commit: recorded in the GitHub commit history for this file.
- CI/Pages deployment: not checked in this run.
- GitLab mirror: not checked in this run.

## 13 December 2026 — ACME issuer-period triage and CIN conflict surfaced

### Live register reconciliation
The default-branch registers were re-fetched after the previous commit; counts below are calculated from the current CSV rows, not copied from an earlier snapshot.

| Register | Live rows | Verified/reviewed | Outstanding |
|---|---:|---:|---:|
| Annual-report issuer-period coverage | 350 | 10 actual annual reports reviewed | 340 not reviewed (335 not yet checked; 5 access-restricted / MCA login or paid public-document retrieval required) |
| IEPF issuer/form workqueue | 140 | 0 issuer-specific original MCA IEPF-2/IEPF-4 filing-history records verified in this queue | 140 unverified (70 IEPF-2 + 70 IEPF-4) |
| Issuer identity register | 70 | 70 rows present; no aggregate claim of 70 verified identities | 70 require reconciliation to primary CIN/ISIN/exchange/security evidence |

The five access-restricted annual-report rows are ACME SPINNERS LTD. FY2021-22 through FY2025-26. No actual annual report was retrieved or reviewed for those periods; the five rows are not counted among the 10 reviewed. The company appears in official MCA company-name and Karnataka defaulters lists, and a Lok Sabha committee report records the exact issuer name and 04-Jun-1992 incorporation date. No exchange-hosted annual-report route was established. MCA public-document access is the next lawful route; absence of a free report is not evidence that the report was not filed.

### Core research completed
- Completed issuer-specific source triage for VFS-0001 ACME SPINNERS LTD. across its five pending financial-year rows. The five rows now explicitly record the public-document access limitation and source trail; they remain unreviewed.
- Identified a material CIN-prefix conflict: the MCA-hosted company-name PDF prints L01711KA1992PLC013218, while secondary MCA-derived profiles report U01711KA1992PLC013218. The L/U prefix is material to listing status. Neither version has been selected as correct; no historic exchange/security link is inferred. Current MCA master data and certified historical CIN/name evidence are required.
- Added the MCA and parliamentary source evidence to the issuer identity evidence register and updated VFS-0001's identity status to conflicting pending primary reconciliation.
- No IEPF-2/IEPF-4 filing status was changed: CAT-3 access restrictions and absence of public original filing evidence do not establish “not filed.”
- No annual report was counted as newly reviewed in this run.

### Commercial workstream
- No new customer interview, enquiry, accepted paid pilot, customer payment or revenue evidence was recorded. Verified interviews: 0/5 investors and 0/5 CA/CS/legal professionals; paid pilots: 0; revenue: ₹0.
- No outreach was sent, no accounts registered and no costs incurred. Public directory leads and sample reports are not treated as demand.

### Files changed
- `data/forgotten-shareholders/issuer-year-coverage.csv` — five ACME rows annotated as access-limited, not reviewed.
- `data/forgotten-shareholders/issuer-verification-register.csv` — VFS-0001 CIN conflict and next verification action recorded.
- `data/forgotten-shareholders/issuer-identity-evidence.csv` — official company-name/company-number and Lok Sabha evidence added with limitations.
- `data/forgotten-shareholders/progress-log.md` — this dated audit entry.

### Blockers and release status
- MCA public-document access/login/payment is required to retrieve the unlisted issuer's underlying annual-report filings; no access was attempted or bypassed.
- Current primary MCA master-data extract and certified historical CIN/name record for ACME are not in the public evidence bundle; the L/U conflict remains unresolved.
- No new workflow/deployment result is asserted in this entry. Pages deployment and GitLab mirror must be checked against the final commit before release is described as deployed.
- No product feature, research queue, customer validation, sale or revenue is complete merely because a record or workflow exists.

### Commit references for this run
- Annual-report coverage annotation commit: `4abccf60f01106ddb8718028b27bcd3c311bbd54`.
- VFS-0001 identity conflict annotation commit: `de6ee4ee54e059be0ed9d6c39b9a47a6489b4462`.
- Primary-source identity evidence commit: `80232df8b9707fc2fb7d2087bb0beabbc20bdff1`.
- This progress-log update is committed separately after those three data commits.

## 13 December 2026 — multi-source expansion: ACE Laboratories / CSE scrip 11064

- Added issuer lead `VFS-0071` outside the original 70-company starter cohort, supported by CSE's official listed-company disclosure page, current CSE company database and the CSE 23-Mar-2023 Rule 21(2)(b) notice.
- CSE profile page reports initial listing 21-Oct-1993 and trading status SUSPENDED. Current CSE database reports listing 19-Oct-1993 and status De-listed. The 2023 notice includes exact issuer name and scrip 11064 at serial 1. These are preserved as separate observations; no effective individual delisting date is inferred.
- Added `HLE-0005` and `SEC-0016`. CIN is not supplied by CSE (profile says NA); legal identity, other-exchange continuity, ISIN, current legal status, RTA and successor remain unresolved.
- Validation performed before commit: identifiers were checked against current register maxima (VFS-0070, HLE-0004, SEC-0015); new identifiers are sequential and unique. Full CSV structural validation and post-commit re-fetch are required before treating this change as complete.
- Annual-report queue remains 350 periods / original 70 issuers; this expansion is not counted as a report review.
- Primary sources: https://www.cse-india.com/listi/company (scrip 11064); https://www.cse-india.com/listi/database (scrip 011064); https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 (serial 1).
