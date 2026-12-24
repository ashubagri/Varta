# Emrock issuer-year coverage reconciliation — batch 09

Date: 2026-12-24  
Base main SHA: `69cff183e8f3f744c57cd1fd329d9d521db09d03`  
Branch: `research/emrock-reviewed-coverage-rows-2026-12-24`

## Purpose
Integrate the page-level review already recorded in the Emrock annual-report review batch 07 into the two existing VFS-0018 issuer-year coverage rows. This avoids leaving the report rows incorrectly at “detailed review pending”.

## Exact row changes
- VFS-0018 / FY2024-25: annual_report_status changed to Reviewed; dividend, IEPF statement, RTA and suspense disclosure fields updated.
- VFS-0018 / FY2025-26: same review-status update; explicitly records the unquantified “Unpaid dividend account” line and the absence of a quantified/holder-wise suspense disclosure in reviewed sections.
- Original IEPF-2 and IEPF-4 filing receipts remain “Not verified” for both years.
- RTA identified as Accurate Securities & Registry Private Limited; current appointment/contact must be refreshed before investor communication.
- Aggregate shareholder distribution figures are expressly not described as unclaimed-holder counts or individual entitlement.

## Evidence sources
- FY2024-25 31st Annual Report: https://emrockgroup.com/wp-content/uploads/2026/04/Annual-Report_2025.pdf
- FY2025-26 32nd Annual Report: https://emrockgroup.com/wp-content/uploads/2026/09/32nd-Annual-Report.pdf

## Scope limitations
- Annual-report statements that no seven-year unpaid/unclaimed funds required transfer do not prove that no historical IEPF filing or transfer exists.
- Blank/unquantified unpaid-dividend-account presentation is not interpreted as zero.
- No original issuer-specific MCA IEPF-2/IEPF-4 filing receipt was authenticated.
- No holder-level data or entitlement was accessed or inferred.
- This covers two financial years for one issuer chain only; it does not clear the wider 329-row annual-report backlog.

## Change control
Only the two VFS-0018 rows in `issuer-year-coverage.csv` and this audit/handoff documentation are changed. Draft PR only; no merge or deployment.
