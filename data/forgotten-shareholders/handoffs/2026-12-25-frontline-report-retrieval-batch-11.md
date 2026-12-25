# Laptop handoff — Frontline FY2025-26 report retrieval triage

Date: 2026-12-25  
Repository: https://github.com/ashubagri/Varta  
Base main SHA: `69cff183e8f3f744c57cd1fd329d9d521db09d03`  
Branch: `research/frontline-fy2025-26-report-retrieval-2026-12-25`

## Batch result

Reviewed the primary issuer Investor's Corner index for VFS-0021 FY2025-26 and located a secondary-hosted copy lead. The issuer page does not expose an FY2025-26 report link in its visible annual-report list. The secondary PDF's transmittal letter states 05-Sep-2026, BSE scrip 531685 and ISIN INE776R01011, but its host is not the issuer or exchange. It was not accepted as primary evidence.

The issuer page also labels the listing scrip 531682, whereas the issuer FY2023-24 annual report identifies 531685. This discrepancy is preserved, not resolved by inference.

## Files changed

- `data/forgotten-shareholders/issuer-year-coverage.csv`: only VFS-0021 / FY2025-26 row's last_checked, research_note and provenance_status were updated. Annual-report status remains Not yet checked; document_url and filing_date remain blank; IEPF-2/IEPF-4 remain Not yet checked.
- `data/forgotten-shareholders/research/register-audits/frontline-fy2025-26-report-retrieval-triage-2026-12-25.md`: detailed source and status rationale.
- This handoff.

## Sources

- Official issuer Investor's Corner: https://frontlinefsl.com/investors-corner/
- Secondary discovery lead, not accepted as primary: https://files.tijorifinance.com/insight/india/3927/Annual%20Report/AR-26.pdf
- Issuer FY2023-24 annual report identity corroboration: https://frontlinefsl.com/wp-content/uploads/2025/02/Annual_Report_2023-24.pdf

## Counts

Main baseline before this batch: 352 issuer-year rows; 331 annual-report statuses Not yet checked; 336 blank document_url values. This batch does not change those three counts because no primary FY2025-26 report URL was verified and the report was not reviewed.

Main issuer/RTA directory baseline: 71 rows; 2 Verified, 68 Pending, 1 Conflict. No RTA status was changed.

## Checks and limitations

- CSV row targeted by exact VFS ID and FY; only one row updated.
- No annual-report review or filing receipt verification claimed.
- No personal data, investor-level data, credentials, contact, claims, scraping, CAPTCHA bypass, merge or deployment.
- Exact-head CI is pending after the documentation/data update; record its result only after the exact branch commit workflow completes.
- Do not merge this PR without review; keep Draft.

## Next steps

1. Retrieve the original report from the official BSE filing or an issuer-published direct link.
2. Verify report identity and hash, then review page-specific dividend/IEPF/suspense/RTA disclosures.
3. Recalculate counts after every batch from current main and branch snapshots.
4. Continue with the next non-overlapping issuer-year cohort; do not duplicate PRs #135, #140 or #142.
