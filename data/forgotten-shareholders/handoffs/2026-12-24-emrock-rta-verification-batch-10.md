# VARTA handoff — Emrock RTA verification batch 10

**Date:** 2026-12-24  
**Repository:** https://github.com/ashubagri/Varta  
**Main baseline:** `69cff183e8f3f744c57cd1fd329d9d521db09d03`  
**Draft PR:** https://github.com/ashubagri/Varta/pull/142  
**Branch:** `research/emrock-reviewed-coverage-rows-2026-12-24`  
**Latest commit at handoff creation:** `a454b0a881a181316db600f9896e582a8b849cd2`

## Completed in this batch

- Verified Emrock Corporation Limited's FY2025-26 issuer-published RTA disclosure from its 32nd Annual Report dated 05-Sep-2026.
- Updated VFS-0018 in `issuer-rta-contact-directory.csv` with CIN, RTA, contact details, primary URLs and report-period limitations.
- Added RTA-0007 to `issuer-rta-evidence.csv`.
- Added the source-linked audit note: `research/register-audits/emrock-rta-verification-batch-10-2026-12-24.md`.

## Reconciled counts on the PR branch

- Annual-report rows: 352 total; 329 still unchecked; 334 without document URLs.
- Issuer/RTA directory: 71 rows; 3 verified; 67 pending; 1 conflict.
- Detailed issuer/RTA evidence: 7 rows.

These figures match the user's stated backlog. They are branch counts, not main counts. Main remains unchanged.

## Sources

- Issuer identity/CIN, report p.4: https://emrockgroup.com/wp-content/uploads/2026/09/32nd-Annual-Report.pdf#page=4
- RTA and contact route, report p.9: https://emrockgroup.com/wp-content/uploads/2026/09/32nd-Annual-Report.pdf#page=9
- Annual-report index: https://emrockgroup.com/annual-reports/

## Open limitations

- The report-period RTA disclosure does not establish appointment start/end dates or guarantee no later change; reconfirm before dispatch.
- Original MCA IEPF-2/IEPF-4 filing receipts remain unverified.
- 329 annual-report rows remain unchecked; 334 still lack document URLs.
- 67 issuer/RTA records remain pending; 1 remains a conflict.
- No investor personal data captured.

## Next execution

1. Re-fetch main, PR #142, current branch head, changed files and exact-head workflows.
2. Continue source-backed annual-report/RTA verification in manageable batches, with identity/CIN gate first.
3. Validate CSV schema, counts, duplicates and data-quality tests.
4. Keep PRs Draft. Do not merge, write to main or deploy without explicit user approval.
5. Report measured reductions and evidence blockers; do not claim nationwide completeness.
