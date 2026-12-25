# Laptop handoff — Emrock coverage rows reconciled

Date: 2026-12-24  
Repository: https://github.com/ashubagri/Varta  
Base main SHA: `69cff183e8f3f744c57cd1fd329d9d521db09d03`  
Branch: `research/emrock-reviewed-coverage-rows-2026-12-24`

## Files
- `data/forgotten-shareholders/issuer-year-coverage.csv`: exactly two rows updated (VFS-0018 FY2024-25 and FY2025-26).
- `data/forgotten-shareholders/research/register-audits/emrock-issuer-year-coverage-reconciliation-batch-09-2026-12-24.md`: review rationale and evidence limits.
- This handoff.

## What changed
Both annual-report rows now say Reviewed, with the report's dividend, IEPF, RTA and suspense disclosures summarized. IEPF-2 and IEPF-4 original receipts remain explicitly unverified. FY2025-26 unpaid-dividend-account line remains unquantified; no nil inference.

## Source reports
- FY2024-25: https://emrockgroup.com/wp-content/uploads/2026/04/Annual-Report_2025.pdf
- FY2025-26: https://emrockgroup.com/wp-content/uploads/2026/09/32nd-Annual-Report.pdf

## Verification required
- Confirm CSV parses and exact two target rows reflect review notes.
- Check exact PR head CI. Do not call CI passed unless exact head run is green.
- Do not merge/deploy without user approval.
- Wider annual-report backlog and 39-register Finder acceptance remain open.
