# Laptop handoff — VFS-0027 FY2023-24 annual-report register update

**Research/check date:** 2026-12-25  
**Repository:** https://github.com/ashubagri/Varta  
**Base main SHA:** `b4d6d971c13e9400bd7996b468e3ef02316baf0d`  
**Branch:** `research/vfs0027-fy2023-24-register-evidence-20261225-run1`  
**Register update commit:** `1ee4713be1ae2dc82d3b42975b587577c7d95564`

## Batch result

Applied the already documented page-level review of the issuer-hosted FY2023-24 annual report for VFS-0027, HI-TECH WINDING SYSTEMS LTD. (current name documented in the existing audit note: Gujarat Winding Systems Limited; CIN L22122GJ1988PLC010503). One existing issuer-year row was updated; no new issuer-year row was added.

Official issuer-hosted report:
https://hitechwindingsystems.com/assets/img/annual-report-hi-tech/Annual%20Report%202023-24.pdf

The existing source audit note is:
`data/forgotten-shareholders/research/register-audits/vfs-0027-gujarat-winding-annual-report-and-rta-review-2026-12-25.md`

Recorded report findings:
- Board Report p.13: no dividend recommended.
- Section 125(2): report states it did not apply because no dividend was declared and paid in the previous year.
- Corporate information p.2: Skyline Financial Services Pvt Ltd named as RTA, with the report-listed contact/address.
- Suspense-account disclosure remains inconclusive from extracted PDF text.
- No original MCA IEPF-2/IEPF-4 filing receipt was verified.
- No current RTA appointment term, historic ISIN continuity, or holder entitlement is inferred.

## Register effect

Only the VFS-0027 / FY2023-24 row in `data/forgotten-shareholders/issuer-year-coverage.csv` was changed:
- Annual-report status: moved from Not yet checked to reviewed using the official issuer-hosted report.
- Document URL: populated with the issuer-hosted report URL.
- Filing date: left blank; no verified filing date was supplied by the existing evidence note.
- Last checked: 2026-12-25.
- IEPF-2 and IEPF-4: remain Not yet checked.
- RTA: annual-report disclosure captured; current appointment status not promoted.
- Suspense: explicitly inconclusive, not nil.

## Exact-main count reconciliation

Recomputed from main SHA `b4d6d971c13e9400bd7996b468e3ef02316baf0d` immediately before the update:
- Issuer-year rows: 352.
- Annual-report status Not yet checked: 331.
- Blank document_url: 336.
- Issuer/RTA directory rows: 71.
- RTA directory: 2 verified, 68 pending, 1 conflict.

Expected branch counts after this single row update:
- Issuer-year rows: 352 (unchanged).
- Annual-report status Not yet checked: 330 (down 1).
- Blank document_url: 335 (down 1).
- Issuer/RTA directory: unchanged at 71; 2 verified, 68 pending, 1 conflict.

These are row/register counts, not evidence of nationwide completeness.

## Scope and safeguards

No personal/investor data, folios, DP/client IDs, PAN/Aadhaar, bank details or signatures were accessed or stored. No claims, registrar contact, emails, CAPTCHA/login bypass, undocumented scraping, merge, main write or deployment was performed. The branch is isolated and its PR must remain Draft.

## Validation and next work

- Verify the changed row against the exact branch commit.
- Run the repository's relevant data-quality and evidence tests against the exact branch head; report the actual workflow SHA and outcome only after the run completes.
- Continue with a non-overlapping issuer-year batch, preferring primary issuer/exchange-hosted reports.
- Preserve the VFS-0027 unresolved ROC certificate and historic security/ISIN continuity gaps.
- Do not mark IEPF-2/IEPF-4 as not filed based on the annual report's no-dividend statement.
