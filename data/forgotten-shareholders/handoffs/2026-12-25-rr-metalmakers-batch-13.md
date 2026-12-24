# VARTA 48-hour evidence sprint — RR MetalMakers batch 13

**Check date:** 25 December 2026 (Asia/Kolkata)  
**Repository:** https://github.com/ashubagri/Varta  
**Base main SHA:** `ecf93a3dcf4dc1733fd12355a6365f7a4d3dd25d`  
**Research branch:** `research/rrmetalmakers-fy26-rta-2026-12-25-run1`

## Fresh baseline from current main

- Issuer-year rows: 352
- Annual-report status Not yet checked: 331
- Blank annual-report document URLs: 336
- Issuer/RTA contact-directory rows: 71
- RTA states: 2 verified, 68 pending, 1 conflict

These are register counts only, not a nationwide completeness claim.

## Work completed

1. **VFS-0053 / FY2025-26:** recorded the issuer-hosted report URL and the 15-Jul-2026 date from the issuer's BSE submission letter. The official issuer index lists the 31st Annual Report. The PDF contents could not be retrieved/reviewed in this run, so annual_report_status remains **Not yet checked**. No dividend, IEPF, suspense or report-content finding was inferred.
2. **VFS-0053 current RTA:** updated the existing issuer/RTA contact-directory row from Pending to Verified using the current issuer Investor Contact page. It names Adroit Corporate Services Pvt. Ltd. and publishes phone/address. No appointment effective date is inferred; email left blank.
3. Extended the existing VFS-0053 audit note with the report-access limitation and current RTA evidence.

## Source links

- Issuer annual-report index: https://www.rrmetalmakers.com/annual-report.asp
- Issuer-hosted FY2025-26 annual report URL (identified in dated BSE submission letter): https://www.rrmetalmakers.com/Reports/RRMetals_Annual_Report_2025-26.pdf
- Filing-copy mirror of issuer submission letter, dated 15-Jul-2026: https://files.tijorifinance.com/insight/india/3911/Annual%20Report/AR-26.pdf#page=1
- Current issuer RTA disclosure: https://www.rrmetalmakers.com/Investor-Contact.asp
- Existing VFS-0053 audit note: data/forgotten-shareholders/research/register-audits/vfs-0053-rr-metalmakers-annual-report-iepf-rta-review-2026-12-25.md

## Expected counts after this branch batch

- Issuer-year rows: 352 (unchanged)
- Annual reports Not yet checked: 331 (unchanged)
- Blank annual-report URLs: 335 (down 1)
- RTA directory rows: 71 (unchanged)
- RTA states: 3 verified, 67 pending, 1 conflict

The one RTA conflict remains unresolved. No RTA status was forced to resolve that separate case.

## Checks and limitations

- Exact row matches were required before editing either CSV.
- No schema or row count changed.
- No IEPF-2/IEPF-4 receipt was verified; no no-filing conclusion was drawn.
- No investor personal data was copied or stored.
- The report PDF itself remains unreviewed; filing date is the date on the submission letter, not an independently verified upload timestamp.
- No main write, merge, deployment, claim, email, registrar contact, login/CAPTCHA bypass or undocumented scraping.

## Exact branch / workflow

- Final branch head at this handoff update: `1135589f930685c5751fcb1977b9bafd3dc3477f` (the handoff update itself will advance this SHA).
- Draft PR: https://github.com/ashubagri/Varta/pull/148.
- Exact-head workflow lookup for `1135589f930685c5751fcb1977b9bafd3dc3477f` returned no runs yet; CI is pending, not passed.
- No local tests were run. Keep the PR Draft; do not merge or deploy.

## Next steps

1. Retrieve and review the FY2025-26 report from the official issuer URL; inspect dividend, Section 125/IEPF, suspense, listing, share-capital and RTA sections.
2. Check official issuer/exchange reports for the remaining VFS-0053 FY2021-22 through FY2024-25 rows without duplicating the existing report reviews.
3. Continue the next non-overlapping annual-report batch.
4. Keep the VFS-0021 RTA conflict unresolved until exact issuer/security identity and conflicting contact evidence are reconciled.


## Exact-SHA workflow evidence (25-Dec-2026)

- Current main: `ecf93a3dcf4dc1733fd12355a6365f7a4d3dd25d`.
- Main VARTA site-check run: https://github.com/ashubagri/Varta/actions/runs/51669897040 — **failed**. Job `159719383333` failed at “Compile Python maintenance tools”; HTML/link, sitemap and browser/Finder steps were skipped. Its test log reports 179 tests and 9 failures, including stale register-count expectations (company-name-successor-events 14 vs 12; issuer-security-history 139 vs 120; aggregate 2,706 vs 2,838), and identity/provenance assertions (VFS-0013 notice-only row, VFS-0038 parliamentary crosswalk, SEC-0130 missing VFS mapping). These are baseline repository issues, not caused by this batch's two row updates.
- Main Individual Wealth Finder live acceptance run: https://github.com/ashubagri/Varta/actions/runs/51669897005 — **success**. This does not replace the separate site-check/browser validation gate.
- PR #146 exact head `e65fbd1bcbdb99083523ab843e21feaafb0f634d`: site-check workflow failed at Python maintenance-tool compilation; downstream HTML/sitemap/browser checks skipped.
- PR #147 exact head `28b06f32cf6f31167d21bbf62c9fd3cdc1af5394`: workflow run `51669159517` failed with the same 9-test baseline failure set recorded in PR #147's exact-head checkpoint.
- PR #148 exact head at this checkpoint: `ac6763fe3973301bd4646dfbd37858275356bd23`; exact-head pull-request workflow lookup returned no runs. This is **pending**, not passed.
- PRs #146 and #147 target older main SHAs and are stale against current main. They remain Draft and unmerged; no rebase, merge or main write was performed.

No test assertion was weakened and no unrelated register was edited to hide the baseline failures.
