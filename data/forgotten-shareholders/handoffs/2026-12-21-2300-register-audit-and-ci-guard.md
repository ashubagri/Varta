# VARTA Individual Wealth Finder — 23:00 structural audit and CI guard

**Repository:** https://github.com/ashubagri/Varta  
**Branch:** main  
**Main SHA before this handoff:** `503cc2baf7c6032c1003676f58bd814f42c7eecb`  
**Scope:** Individual Wealth Finder only.

## Material changes this run

1. Added `data/forgotten-shareholders/research/individual-wealth-finder-register-audit-2026-12-21-2300.md` (commit `5969c104a9413782d7ca44c8ace061d6fe266d41`). All 39 current-main configured CSV registers were fetched and parsed individually. The audit records exact per-file row counts, exact duplicate full-row checks, URL-named-field population, method and limitations. Result: 2,837 mixed rows; no exact duplicate full rows within each file; 1,939 rows with at least one populated URL-named field under the documented structural rule. These are not unique issuer/investor counts or proof of provenance.
2. Updated `tools/test_individual_wealth_finder.py` (commit `503cc2baf7c6032c1003676f58bd814f42c7eecb`) with a CI test that asserts all 39 expected register row counts, zero exact duplicate full rows, and the 2,837 total. This turns the structural audit into a regression guard.

## Fresh public source checks

- MCA OGD Company Master Data catalogue says updated 13-Oct-2026; its ROC-wise resource says underlying data only up to 03-Nov-2023. Do not confuse catalogue update with underlying data freshness: https://data.gov.in/catalog/company-master-data and https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data.
- SEBI's public ISIN directory was reachable; issuer/security rows can be cross-checked, but the directory alone does not prove predecessor-successor continuity: https://www.sebi.gov.in/isin/isin.html.
- Web search also reconfirmed the need to separate public company master data from private investor-wise records. Restricted personal records are not to be scraped or mirrored.

## Exact-SHA verification status

The prior main SHA `b20665053a2ea81e042b9bcd2f921dc1f9a07932` had successful Pages deployment (50858047103), Finder live acceptance (50858049965), site checks (50858050126), GitLab mirror (50858049976), and push workflow (50858049760). Those results do not certify the new audit/test commits.

The new test commit requires fresh site checks, Pages deployment and live Finder browser acceptance against the exact latest main SHA. At handoff preparation, the workflow runs for the latest test SHA had not yet appeared in the Actions API response; check again before reporting pass/fail.

## Remaining gates

- Row-level provenance/freshness remains incomplete even though structural row-count/duplicate audit is complete.
- Historical lineage remains partial, including Suven/Cohance CIN, ACC former-name, selected old/current ISIN and exchange status/date conflicts.
- Independent human review remains open. The external reviewer must inspect the deployed exact SHA and publish written privacy, false-positive and accessibility findings/sign-off. Internal CI/CodeQL/self-review are not independent.
- User/product-owner acceptance remains unrecorded.

## Product boundary

The Finder is a privacy-first public issuer-evidence discovery and official personal-verification guide, not an exhaustive nationwide personal-investor search engine. Private holder/family/address/certificate clues stay local; only company names search public issuer registers. A match is a lead, not proof of ownership or entitlement; no result is not proof of no holding.

## Next action

Re-fetch main and exact-SHA workflow results. Diagnose any failures in the new 39-register regression test, fix only after re-fetching the affected file and main SHA, then rerun exact-main CI/Pages/live browser acceptance. Continue primary-source provenance and historical-lineage closure. Keep the hourly task enabled until every gate is genuinely met.

No personal investor data was used or added. No restricted login/CAPTCHA was accessed, no claim/email submitted, and no unrelated VARTA work advanced.
