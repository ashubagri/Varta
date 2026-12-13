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
