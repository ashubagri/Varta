# VARTA 39-register field-alignment correction — 30 December 2026

**Repository:** `ashubagri/Varta`  
**Baseline:** `bd012745047c529006a6ddcc92ec378c5cb03a49` (`main`)  
**Correction branch:** `closure/39-register-field-alignment-2026-12-30`  
**Scope:** Structural field alignment only. This is not a source-freshness certification or Finder acceptance report.

## Changes made

### `historical-listing-evidence.csv`

Corrected the source-title / source-URL / source-locator alignment for eight existing evidence IDs:

- HLE-0007 — moved the existing CSE, SEBI, NSDL and MCA URL list into `source_url`; retained the descriptive source labels in the locator/notes field.
- HLE-0022 — restored the CSE Company Database URL, page locator, date, evidence class, identity assessment, verification status and next-action fields to their intended columns.
- HLE-0031 — restored the CSE/MCA URL list, page locators, event dates, evidence class, identity assessment, verification status and follow-up fields.
- HLE-0032 — restored the CSE/MCA URL list and corresponding locator/date/evidence fields.
- HLE-0041 — restored the CSE database/profile/notice URL list and corresponding evidence fields.
- HLE-0042 — restored the CSE profile/database/notice URL list and preserved the conflicting listing-date/status observations in the notes field.
- HLE-0049 and HLE-0050 — restored the CSE database/notice URL lists and the associated locator/date/evidence fields.

Also restored the missing trailing `last_reviewed` column cell for HLE-0061. No review date was invented.

### `issuer-verification-register.csv`

Normalized four malformed `primary_source_urls` cells:

- VFS-0004 — separated the NFRA primary source from the third-party-hosted issuer-filing copy.
- VFS-0007 — separated the MCA-hosted source from the third-party-hosted issuer-filing copy and secondary directory.
- VFS-0012 — restored the linked-history count to its own field and moved the four cited primary URLs into `primary_source_urls`.
- VFS-0024 — removed a stray non-URL token and duplicate URL from the primary URL field, separated the official SEBI/MCA/CSE sources from the secondary directory lead, and recorded the correction in the conflict note.

## Structural validation performed on the correction branch

- Historical listing register: 63 data rows; 27 columns per row; all 63 `source_url` cells now begin with HTTP(S); no duplicate evidence IDs.
- Issuer verification register: 136 data rows; 18 columns per row; no malformed URL tokens in `primary_source_urls`; no duplicate VARTA IDs.
- No new issuer, CIN, ISIN, successor-security, ownership or entitlement relationship was inferred.
- No source document was upgraded to verified merely because its URL field was corrected.
- No investor-level or restricted IEPF data was accessed or added.

## What this correction does not close

1. Row-by-row authority, content, freshness and provenance checks across all 39 registers.
2. The 12 existing issuer/security identity conflicts and their primary-document requirements.
3. The BSL Limited / Birla Corporation source-attribution correction still absent from `main`; preserve the correction on the dedicated verification branch and reconcile it separately before integration.
4. Live interactive desktop/mobile testing against the published Finder.
5. Independent privacy, false-positive and accessibility reviews.
6. Google indexing requests for eligible pages.
7. Repository main-branch protection: the repository currently returns no rulesets. The connected GitHub integration cannot read the branch-protection endpoint (403) and exposes no branch-protection/ruleset write action. Protection therefore remains an administrator-side GitHub Settings task; this report does not claim it was enabled.

## Release decision

**Individual Wealth Finder remains NOT ACCEPTED.** This PR is a bounded data-structure correction. Merge only after reviewing the diff and confirming the required CI checks. Do not merge it as a substitute for source verification, independent review, or the remaining acceptance gates.
