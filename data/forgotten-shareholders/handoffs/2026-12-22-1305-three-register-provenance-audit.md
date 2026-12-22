# Individual Wealth Finder — three-register provenance gap audit

Date: 2026-12-22 13:05 IST  
Repository: https://github.com/ashubagri/Varta  
Main SHA after implementation commit: `4809c7ebf013322d53a1bb73549cb9555291e82e`

## Work completed

Re-fetched main and the affected audit file before editing. Added three individually counted register-level provenance records to `data/forgotten-shareholders/individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv`.

Exact current counts from source CSVs at the parent main snapshot:
- `issuer-year-coverage.csv`: 352 issuer-year workqueue rows; 71 VFS IDs; 16 document URLs; 336 rows without document URL; 11 filing-date values. VFS IDs are not asserted to be unique legal issuers.
- `issuer-rta-contact-directory.csv`: 71 rows / 71 VFS IDs; 3 evidence-source URLs; 68 rows without any evidence-source URL. The three URLs are two issuer contact pages and one NSE archive disclosure; URL presence is not proof of current RTA mandate.
- `iepf-issuer-filing-index.csv`: 164 IEPF-2/IEPF-4 rows across 82 VFS IDs; 28 rows have record-specific disclosure title and URL; 136 lack both. All rows carry the generic MCA IEPF services URL, which is not proof of an issuer-specific filing. Legal unique issuer count remains NOT_DERIVED.

## Primary public source checked this run

- MCA, IEPF related services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html (checked 2026-12-22).
- MCA IEPF FAQ confirms form migration to V3 from 15-Jul-2024 and identifies IEPF-2, IEPF-4 and IEPF-5: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html (checked 2026-12-22).
- MCA General Circular 07/2024 dated 17-Jul-2024: https://www.mca.gov.in/bin/dms/getdocument?mds=HUMO%252BJ649ilkfBF%252Bb%252FTxoQ%253D%253D&type=open (forms IEPF-3 and IEPF-4 were merged in MCA V3; the circular explains the revised filing treatment).

No CAPTCHA/login bypass; no personal investor data copied. Source URLs are not treated as evidence of a specific filing unless the register row has issuer-specific disclosure evidence.

## Workflow verification for parent main

For `b7c16d86ef19e471bda0df0a013c86550628718d`, exact-SHA push workflows were re-fetched and all returned completed/success:
- VARTA site checks
- Individual Wealth Finder live acceptance
- GitLab mirror

Those results do NOT apply to the new main SHA `4809c7ebf013322d53a1bb73549cb9555291e82e`; re-fetch exact-SHA workflows for the new SHA before declaring checks/deployment passed. No new test execution or deployment is claimed in this batch.

## Files changed

- `data/forgotten-shareholders/individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv` — appended three register-level audits.

## Open gates and next action

- Gate A remains open: only seven registers have detailed audit entries; remaining configured registers need the same per-register count, source, vintage, retrieval, grain, freshness, access and limitation audit. In particular, 136 IEPF rows lack record-specific disclosure evidence, 336 issuer-year rows lack document URLs, and 68 RTA directory rows lack evidence URLs.
- Gate B remains open: primary issuer/security lineage conflicts (Suven/Cohance CIN, ACC former name, selected ISIN continuity and exchange status/date conflicts) must be resolved from primary sources or visibly quarantined.
- Gate C/D require exact-main synthetic guided-UI matrix, privacy, false-positive, security and accessibility verification.
- Gate E remains an external hard dependency: a genuinely independent human must inspect the deployed exact SHA and publish signed findings using `data/forgotten-shareholders/research/independent-reviewer-checklist.md`. No model or CI result can substitute.
- Gate F: re-run/verify exact-main site checks, Pages deployment and live desktop/mobile acceptance for `4809c7ebf013322d53a1bb73549cb9555291e82e`.
- Gate G: final evidence-based acceptance report and explicit user acceptance remain open.
- Gate H: keep the product boundary as public issuer-level evidence discovery and official verification guidance, not nationwide personal-investor search.

Next: re-fetch main and exact-SHA workflows, then continue row-level primary evidence remediation for the 136 IEPF disclosures and 336 issuer-year gaps without inventing source links or bypassing restricted access.
