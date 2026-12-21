# VARTA Individual Wealth Finder — 23:00 register audit handoff

**Repository:** https://github.com/ashubagri/Varta  
**Branch:** main  
**Audit implementation commit:** `5969c104a9413782d7ca44c8ace061d6fe266d41`  
**Main SHA immediately before this handoff:** `5969c104a9413782d7ca44c8ace061d6fe266d41`  
**Scope:** Individual Wealth Finder only.

## Material work completed

Added `data/forgotten-shareholders/research/individual-wealth-finder-register-audit-2026-12-21-2300.md`.

All 39 configured CSV registers were fetched individually from current main and parsed. The audit records per-file data-row counts, exact duplicate full-row counts, and URL-named-field-populated row counts. Result: 39/39 files present and parseable; 2,837 mixed data rows; zero exact duplicate full rows within each file; 1,939 rows with at least one populated URL-named field under the documented structural rule. These are not unique issuers/investors, and URL presence does not prove source validity. The audit preserves explicit gaps rather than treating these checks as full provenance sign-off.

The OGD catalogue was freshly checked: MCA Company Master Data catalogue says updated 13-Oct-2026, while its ROC-wise resource says underlying data is only up to 03-Nov-2023. SEBI's public ISIN directory was also freshly reachable. These are freshness and lineage constraints, not evidence of nationwide completeness.

## Existing exact-SHA workflow results

For preceding main SHA `b20665053a2ea81e042b9bcd2f921dc1f9a07932`:
- Pages deployment run 50858047103: completed/success.
- Finder live acceptance run 50858049965: completed/success.
- VARTA site checks run 50858050126: completed/success.
- GitLab mirror run 50858049976: completed/success.
- Push on main run 50858049760: completed/success.
- Dynamic handoff workflow run 50858049330 was still in progress when checked; it is not counted as passed.

The new audit commit and this handoff commit require their own exact-SHA CI/deployment/live-browser verification. Do not reuse previous SHA results as proof for the new SHA.

## Remaining gates

1. Row-level provenance is still incomplete: source title, publisher, publication/vintage date, retrieval date, page/row, evidence class, hash and access status must be reconciled for incomplete records. The new structural audit does not close this.
2. Historical issuer/security lineage remains partial, including the Suven/Cohance CIN discrepancy, ACC former-name discrepancy, selected old/current ISIN continuity gaps and exchange status/date conflicts. Preserve unresolved conflicts; do not infer succession or certificate continuity.
3. Independent human review is still open. A genuinely independent reviewer must inspect the deployed exact SHA and publish written privacy, false-positive and accessibility findings/sign-off. Internal tests and CodeQL do not substitute.
4. Explicit product-owner/user acceptance is still open.

## Product boundary

The Finder is a privacy-first public issuer-evidence discovery and official personal-verification guide. Personal holder/family/address/certificate clues remain local; only company-name clues search configured public issuer registers. A company match is a lead, not ownership or entitlement. No match is not proof of no holding. The tool is not an exhaustive nationwide personal-investor search engine.

## Next action

Verify the exact latest main SHA's site checks, Pages deployment and published mobile/desktop Finder acceptance. Then continue closing provenance gaps from lawful primary sources and the primary-evidence lineage conflicts, while preparing the external reviewer package. Do not disable the hourly task or declare final acceptance while gates remain open.

No personal investor data was used or added. No restricted portal, CAPTCHA or login was accessed. No claims or emails were submitted. No unrelated VARTA work was advanced.
