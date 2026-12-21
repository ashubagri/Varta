# Individual Wealth Finder — 22 Dec 2026 official source-coverage update

**Repository:** https://github.com/ashubagri/Varta  
**Branch:** main  
**Source-register update SHA:** `dd6d89c0ea790f4e5915f661994ba597c055902a`  
**Scope:** Individual Wealth Finder only.

## Material change

Updated `data/forgotten-shareholders/national-source-coverage-register.csv` with a new regulator-source row:

- **Source:** SEBI Investor FAQ, Chapter VIII, Q105 and adjacent listing-status guidance.
- **Document date:** January 2026.
- **Publisher:** Securities and Exchange Board of India.
- **URL:** https://www.sebi.gov.in/sebi_data/faqfiles/jan-2026/1767611333081.pdf#page=43
- **Retrieved:** 22-Dec-2026.
- **Supports:** Official routes for dividend disclosures, annual reports, company/RTA details and MCA company master details.
- **Does not support:** Personal ownership, folio balances, entitlement, or completeness of VARTA's configured issuer registers.

The source is explicitly classified as a guidance source, not a matching dataset. The 39-register count is unchanged; this is a source-coverage metadata addition, not a 40th Finder register.

## Verification before this edit

At main SHA `94bbf6035aa9352e3c7802f41f74fed6cfb0fe28`:
- Finder live acceptance run 50881440464 — success.
- Site checks run 50881440469 — success.
- GitLab mirror run 50881440450 — success.

These results do not transfer to the new SHA. The new commit requires its own exact-SHA site checks, Pages deployment and live-browser acceptance.

## Existing audit baseline and limitations

The last 39-register structural audit is at `data/forgotten-shareholders/research/individual-wealth-finder-register-audit-2026-12-21-2300.md`, based on SHA `b20665053a2ea81e042b9bcd2f921dc1f9a07932`. It records 2,837 mixed rows, zero exact duplicate full rows within each register and 1,939 rows with a populated URL-named field under its stated method. These counts must not be represented as unique issuers or shareholders. The audit explicitly leaves row-level source provenance/freshness incomplete.

## Open release gates

1. Full row-level source title, publisher, source vintage, retrieval date, page/row and status for all 39 registers.
2. Primary-source lineage conflicts, including Suven/Cohance CIN, ACC former name, selected ISIN lifecycle gaps and exchange status/date conflicts.
3. Independent external human privacy, false-positive and accessibility review of the deployed exact SHA.
4. Exact-SHA current deployment and live browser verification.
5. Explicit user/product-owner acceptance.

## Product boundary

Public issuer-evidence discovery plus official personal-verification guidance only. Private holder/family/address/certificate clues remain local; only company-name clues search public issuer registers. A match is a lead, not proof of ownership or entitlement. The product is not an exhaustive nationwide personal-investor search engine.

## Next action

Re-fetch latest main and all exact-SHA workflow runs. Continue primary-source provenance/lineage work without bypassing access controls or inventing evidence. Keep the independent-review and user-acceptance gates open until genuinely satisfied. No unrelated VARTA work was advanced.
