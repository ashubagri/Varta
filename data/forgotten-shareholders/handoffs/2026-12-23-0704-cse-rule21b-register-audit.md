# Individual Wealth Finder — CSE Rule 21(b) register audit

Date: 2026-12-23 07:04 IST
Repository: https://github.com/ashubagri/Varta
Main SHA before handoff: `a23e79d9c7374fbafd6f11d9d7b06842012dd2f9`

## Material work
- Re-fetched the current main branch and the affected source-provenance, structural-audit and source-register files before editing.
- Individually audited `cse-2023-rule21b-delist.csv`: 217 data rows. Each record cites CSE Notice CSE/LD/15801/2023, dated 2023-03-23.
- Primary source: The Calcutta Stock Exchange Limited, Notice CSE/LD/15801/2023, official PDF: https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf
- The notice table is a 217-row historical CSE delisting cohort under SCRR Rule 21(2)(b). It does not prove current legal identity, successor issuer, ISIN continuity, other-exchange status, exit payment or shareholder entitlement.
- Unique current legal-issuer count remains NOT_DERIVED. Do not conflate 217 notice rows with 217 current issuers or investors.

## Files changed
1. `data/forgotten-shareholders/individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv` — added an individual provenance record.
2. `data/forgotten-shareholders/individual-wealth-finder-register-structural-audit-2026-12-22.csv` — changed the register's status from structural-only to individual audit recorded, with limitations.
3. This handoff.

## Validation
- Recounted 217 data rows in the source CSV before updating the audit.
- Primary CSE notice was located in current web search and rechecked 2026-12-23; citation is the official exchange PDF. No login/CAPTCHA bypass and no investor data accessed.
- No automated source-file test or live browser test was run in this batch; exact-main push workflows must be checked for the final handoff SHA.

## Release blockers
- This audit does not resolve issuer identity/security lineage for the 217 entries.
- ACC and Suven/Cohance conflicts, remaining register audits, full synthetic/privacy/accessibility evidence and independent external review remain open.
- Independent reviewer issue #128 remains without a reviewer report; internal checks cannot satisfy this gate.

## Next action
Re-fetch main and exact-SHA push workflows. Continue the next configured register audit only after recounting the source file and its primary source; retain all unresolved conflicts explicitly.

## Product boundary
Public issuer-level evidence discovery plus official personal-verification guidance. A company match is a lead, not proof of ownership or entitlement. Private personal clues remain local. This is not an exhaustive nationwide personal-investor search engine.
