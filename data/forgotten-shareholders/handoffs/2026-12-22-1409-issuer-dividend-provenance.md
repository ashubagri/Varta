# Individual Wealth Finder — issuer-dividend register provenance batch

Date: 2026-12-22 14:09 IST  
Repository: https://github.com/ashubagri/Varta  
Implementation commit: `93ad47004fb06df0ce4ec474f8ed532c932f17a2`

## Files changed

- `data/forgotten-shareholders/individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv` — added an individual audit row for `issuer-dividend-disclosures.csv`.

## Verified register findings

- 46 disclosure records; 46 have source title and source URL.
- 37 distinct URL values across the 46 rows.
- Register contains mixed evidence classes: aggregate unpaid-dividend disclosures, completed IEPF transfers, future transfer notices and no-dividend statements. These must not be treated as equivalent.
- Publishers/hosts are mixed across NSE, BSE, issuer websites and identified third-party document mirrors.
- Register-level unique issuer count is deliberately `NOT_DERIVED`; 37 URLs are not 37 issuers.
- Row-level publisher and retrieval/check date are not normalized. Source/disclosure dates span 2022-08-26 to 2026-12-10, but the range is not a common vintage.
- No holder-level investor data is present. Aggregate amounts and completed transfers do not prove any individual's entitlement.

## Source verification this run

- MCA IEPF related services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html (checked 2026-12-22).
- MCA IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html (checked 2026-12-22); it identifies IEPF-2, IEPF-4 and IEPF-5 and confirms the V3 process.
- MCA General Circular 07/2024 dated 2024-07-17: https://www.mca.gov.in/bin/dms/getdocument?mds=HUMO%252BJ649ilkfBF%252Bb%252FTxoQ%253D%253D&type=open; it records merger of IEPF-3 into IEPF-4 and IEPF-7 into IEPF-1.
- MCA notifications/circulars index reports its latest update as 2026-12-20: https://www.mca.gov.in/content/mca/global/en/acts-rules/ebooks/notifications-circulars.html.

## Test/deployment status

Before this change, exact-SHA push workflows for parent main `09020e4fd808243b12f791b1ae03b27e14089277` were fetched and completed successfully:
- VARTA site checks — success
- Individual Wealth Finder live acceptance — success
- GitLab mirror — success

No new synthetic browser test or deployment is claimed for commit `93ad47004fb06df0ce4ec474f8ed532c932f17a2`. Re-fetch exact-SHA workflows for the new main SHA after this handoff commit.

## Open gates / next action

- Gate A remains open: only eight registers have detailed audit entries; remaining configured registers require individual row-grain, counts, publisher/title/URL, vintage, retrieval date, uniqueness, missingness, freshness, access and limitation audits.
- Gate B remains open: Suven/Cohance CIN discrepancy, ACC predecessor-name discrepancy, selected ISIN continuity and exchange status/date conflicts need primary-source resolution or explicit quarantine.
- Gates C/D require current exact-main synthetic guided UI, privacy, false-positive, security and accessibility execution.
- Gate E remains a hard external dependency: an independent human must inspect the deployed exact SHA and publish signed findings using `data/forgotten-shareholders/research/independent-reviewer-checklist.md`. No AI/CI self-review substitutes.
- Gate F: re-fetch exact-main site checks, Pages deployment and live desktop/mobile acceptance for the new main SHA.
- Gate G: final evidence-based acceptance report and explicit user acceptance remain open.
- Gate H: preserve product boundary as public issuer-level evidence discovery plus official verification guidance, not exhaustive personal-investor search.

Next implementation action: audit `iepf-public-disclosures.csv` as a distinct register and verify its 23 record-specific disclosure sources, publication dates, publishers and row-level coverage; do not conflate it with the IEPF filing-index register.
