# Finder candidate integration checkpoint — 30 December 2026

**Purpose:** integrate the two bounded Finder acceptance candidates so the source-evidence updates and the 39-register structural validator can be tested together on one exact commit.

## Git ancestry and release boundary

- First parent (evidence candidate / PR #169): `eacd164f058b72288bf5a3c3c9de23c8c582bcd2`.
- Second parent (field-alignment and validator candidate / PR #170): `c5e7846720c25372420ee7c0b9c4a164597c5cef`.
- Integrated merge commit: `f83395042b275cde08dbd66fbb19c19bbde8ccd7`.
- Main remains unchanged at `b986a004fa5dd1e59a35fc9f57e0b2b369aaa74f`.
- This is a candidate-branch integration only. It is not merged to main, not deployed, and does not constitute Finder acceptance.

## Integrated files

- `.github/workflows/site-checks.yml`: adds the dedicated structural-validation job from PR #170.
- `data/forgotten-shareholders/historical-listing-evidence.csv`: incorporates the eight field-alignment corrections and HLE-0061 trailing-field repair from PR #170.
- `tools/validate_finder_registers.py`: adds the strict validator for the 39 configured Finder CSVs.
- `data/forgotten-shareholders/research/register-audits/field-alignment-correction-2026-12-30.md`: retains the scope and limitations of the structural correction.
- `data/forgotten-shareholders/issuer-verification-register.csv`: retains PR #169's new VFS-0002, VFS-0003 and VFS-0004 research, imports PR #170's VFS-0007, VFS-0012 and VFS-0024 field repairs, and reconciles VFS-0004's source columns.

## VFS-0004 source-column reconciliation

The VFS-0004 row preserves the newer suspension/delisting chronology from PR #169 while classifying sources by provenance:
- Primary: BSE's official 2015 suspension press release and NFRA's official 2021 listed-company reconciliation.
- Other/secondary-hosted: IDBI Capital's reproduction of the 2024 BSE trading-member notice and Business Standard's hosted copy of the issuer-originated 2020 filing.
- The original BSE delisting notice, exit/valuation evidence, current MCA status, ISIN lifecycle and RTA mandate remain open. No secondary ISIN is promoted to verified.

## Validation required on the integrated head

- Run exact-head HTML/local-link, sitemap, mobile/tablet and Finder privacy/failure-state browser checks.
- Run the 39-register structural validator on the same integrated head.
- Confirm the merge tree has no dropped source rows or invented provenance.
- Preserve the known Python regression-suite baseline caveat; workflow success is not a clean unit-suite certification.

At the time this note was written, the integrated head had not yet received a completed exact-head CI run. Do not infer success from the separate earlier PR #169 and PR #170 runs.

## Outstanding Finder acceptance gates

- All 39 register source assessments, row counts, freshness and provenance still require substantive review; structural validity alone is not source verification.
- 331 annual-report rows remain unchecked on the main baseline; five are access-restricted.
- Issuer/security/successor conflicts remain quarantined until primary evidence resolves them.
- Independent privacy, false-positive/identity and accessibility reviews remain unsigned.
- Main branch protection remains disabled; no merge or deployment is authorised under the project's release discipline.
- The final acceptance report must cite the exact tested main SHA after all gates are met.
