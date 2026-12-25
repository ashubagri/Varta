# Laptop handoff — Emrock annual-report review batch 07

Date: 2026-12-24  
Repository: https://github.com/ashubagri/Varta  
Base: `main` at `69cff183e8f3f744c57cd1fd329d9d521db09d03`  
Branch: `research/emrock-annual-report-review-batch-07-2026-12-24`

## Deliverables
- `data/forgotten-shareholders/research/register-audits/emrock-annual-report-review-batch-07-2026-12-24.md`
- This handoff file.

## Verified work
- Opened and reviewed both issuer-hosted PDFs for VFS-0018: FY2024-25 Vaghani Techno-Build Limited (101 pages) and FY2025-26 Emrock Corporation Limited (88 pages).
- Confirmed issuer-published continuity explanation: Maharashtra-to-Gujarat registered-office shift; fresh certificate and CIN change on 7-Oct-2025; company-name certificate on 1-Dec-2025.
- Reviewed dividend and IEPF statements, RTA identity/contact, investor grievance email, shareholding distribution, unclaimed/suspense references and the unpaid-dividend-account line.
- No original IEPF-2/IEPF-4 receipt authenticated; no holder-wise suspense evidence; the FY2026 unpaid-dividend account line is unquantified in the extracted statement.

## Exact source URLs
- https://emrockgroup.com/wp-content/uploads/2026/04/Annual-Report_2025.pdf
- https://emrockgroup.com/wp-content/uploads/2026/09/32nd-Annual-Report.pdf

## Important integration constraint
The two VFS-0018 annual-report coverage rows are already modified in draft PR #135. This batch intentionally does not edit the same CSV rows a second time while PR #135 is stale/unmerged. Integrate the page-level findings into those rows when the branch/PR conflict is reconciled; do not create competing duplicate edits.

## CI / release
- This branch is documentation-only.
- Do not merge or deploy without explicit user approval.
- PR #139's latest site-check run 51550711735 failed in the unit-test step (9 failures); Python compilation and CLI help completed. Browser/site checks were skipped after the test failure. See the workflow logs and the separate exact-head test-repair work; do not report green CI.
- No secrets, personal investor records, packages, production UI or main-branch changes.
