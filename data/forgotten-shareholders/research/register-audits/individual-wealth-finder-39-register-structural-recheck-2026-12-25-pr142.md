# Individual Wealth Finder — 39-register structural recheck (PR #142)

**Recheck date:** 25 December 2026  
**Repository:** https://github.com/ashubagri/Varta  
**Branch:** `research/emrock-reviewed-coverage-rows-2026-12-24`  
**Dataset snapshot inspected:** `6719641e3322284391690d802b4d537e1f3a77ce`  
**Audit file:** `data/forgotten-shareholders/individual-wealth-finder-register-structural-audit-2026-12-25.csv`

## Method

Fetched all 39 CSV files configured by the Individual Wealth Finder from the branch snapshot, parsed quoted CSV records, counted data rows excluding headers, and checked exact duplicate full rows within each file. URL population counts rows with at least one populated field whose header contains `url` or `source_link`. The metric is structural only.

## Result

- **39/39** configured CSV files fetched and parsed.
- **2,860** mixed-grain data rows across those files.
- **0** exact duplicate full rows within the individual files.
- **1,953** rows have at least one populated URL-named field under the structural rule.
- Three register counts differ from the older test/audit snapshot: `company-name-successor-events.csv` now has 14 rows, `issuer-security-history.csv` has 139 rows, and `issuer-rta-evidence.csv` has 7 rows. These counts were confirmed by fetching the files, not by changing the data to fit the tests.

## Interpretation limits

- These are mixed issuer, event, candidate, disclosure and workqueue rows—not unique companies, shareholders, securities or entitlements.
- A populated URL does not prove that the URL is live, official, primary, current, or sufficient for the row.
- Zero exact duplicate full rows does not detect semantic duplicates, alias conflicts or mistaken issuer/security mappings.
- This mechanical recheck does **not** complete the row-level source freshness/provenance audit, legal-entity reconciliation, RTA mandate verification, or independent privacy/false-positive/accessibility review.
- The audit is against the PR #142 branch snapshot, not production `main`; no main write, merge or deployment was made.

No investor personal data was accessed or added. No restricted portals, logins or CAPTCHA bypasses were used.
