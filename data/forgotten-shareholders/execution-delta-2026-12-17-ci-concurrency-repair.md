# Execution delta — 17 December 2026: CI concurrency repair

## Repository state inspected

- Repository: https://github.com/ashubagri/Varta
- Branch: `main`
- Main head before this repair: `c762a1db62b13690ddb5d48e126c20d1e93cbb9c`
- The site-check workflow was configured with a branch/ref-wide concurrency group and `cancel-in-progress: true`.

## Finding

The site-check run for commit `9801dfa6daa9998a0ce77d7200be30456c56fb9d` (run 49754038676) ended with conclusion `cancelled`, not `failure`. The same commit's Pages build/deployment and GitLab mirror runs were also cancelled. On 17 December, a rapid series of evidence commits repeatedly cancelled earlier site-check and Pages runs. This does not demonstrate a test failure and must not be reported as one.

## Repair committed

Updated `.github/workflows/site-checks.yml`:
- Give each workflow run its own concurrency group using `github.run_id`.
- Set `cancel-in-progress: false`.
- Preserve the existing Python compilation, unit-test, static-site and Playwright mobile/tablet checks.

This prevents a later push from cancelling a running validation for an earlier commit. The newest commit still requires its own full CI and Pages result before release can be declared verified.

## Evidence coverage snapshot carried forward

At the audited main head before this repair:
- Annual-report workqueue: 350 rows; 14 reviewed, 5 access-restricted, 331 not yet checked.
- IEPF-2/IEPF-4 workqueue: 140 rows; no issuer-specific original filing history verified in the audited register.
- Public issuer-level IEPF disclosures: 8; these are not original MCA filing confirmations.
- MCA OGD candidate checkpoint: 60 of 70 starter names; not a complete cohort or national issuer import.
- Normalized exchange lifecycle feed: 22 events across 6 issuers; not complete national coverage.

## Validation status

The workflow change itself is committed, but its post-change GitHub Actions run and Pages deployment must be inspected before they can be marked passed. No annual-report, IEPF, issuer identity or successor-security status is promoted by this CI repair.

## Next work

1. Confirm the post-repair site-check run completes successfully on the resulting main commit.
2. Confirm Pages deployment and independently check the live platform/data URLs.
3. Continue the highest-priority evidence work: issuer identity/CIN reconciliation, actual annual-report review, issuer-specific public IEPF-2 checks and source-backed exchange lifecycle/security continuity.

## Additional identity evidence batch — VFS-0028 Hitesh Textile Mills

- The official MCA-hosted 1994 company-registration list records HITESH TEXTILE MILLS LIMITED, CIN `L17100MH1994PLC076502`, registration date 09-Feb-1994 (PDF page 62, row 3212): https://www.mca.gov.in/Ministry/pdf/llpreg_1994.pdf#page=62
- Updated `issuer-identity-evidence.csv` and `issuer-verification-register.csv` with the official record and explicit interpretation limits.
- Exact-name correspondence supports a same-name legal-entity candidate only. It does not prove the SEBI notice-to-CIN link, historical BSE admission, reported BSE code 531284, current exchange status, ISIN, RTA, or shareholder entitlement.
- A search result that appeared to be a Hitesh Textile annual report was actually the FY2023-24 report of Shahlon Silk Industries Limited and was rejected as a false-positive match. No annual-report period was marked reviewed from that result.
- VFS-0028's five annual-report workqueue rows remain not yet checked; IEPF filing status remains unverified.
