# Individual register audit — company-identity-aliases.csv

**Audit date:** 23 December 2026 (IST)  
**Audited main baseline:** `51e55d7bae5e51e350ee7764529a891106aaab73`  
**Register:** `data/forgotten-shareholders/company-identity-aliases.csv`  
**Primary cohort reference:** `data/forgotten-shareholders/sebi-vanishing-notice-1999.csv`

## Structural and crosswalk reconciliation

- 84 alias/candidate rows; 70 distinct VARTA IDs; 0 exact duplicate full rows.
- The official SEBI notice register contains 70 rows and 70 distinct VARTA IDs.
- Every one of the 70 VARTA IDs in the alias register is present in the SEBI notice register.
- For all 70 IDs, the alias register's `canonical_issuer_label` exactly matches the SEBI notice's `company_name_as_published`. No canonical-label mismatch was found.
- The alias register contains 14 additional rows beyond the 70-row source cohort. These are candidate names, potential false matches, former-name or security candidates; they are not automatically proven legal aliases.
- VFS-0039 (MAA LEAFIN & CAPITAL LTD.) has two exact-source-name rows with distinct evidence sources (CSE database lead and SEBI section 11B list). They are not exact duplicate full rows and are retained separately because source lineage differs.

## Source and identity limits

The 70 original company-name labels are supported as historical names appearing in SEBI's public notice dated 14-Sep-1999. That notice is a historical public-notice cohort, not a finding of fraud, not proof of BSE listing, not proof of current legal status and not proof of any shareholder's ownership or entitlement.

The 14 additional alias/candidate rows have no row-level primary URL in this file. They remain provisional or conflicting as labelled. A candidate CIN, modern company-name similarity, exchange status or shared wording is not sufficient to merge two legal entities or assert security continuity. No candidate status was upgraded in this audit.

## Audit conclusion

The source-name cohort mapping is reconciled: 70/70 canonical labels and VARTA IDs match the 70-row SEBI notice register. The 14 additional candidate/variant rows remain unverified and require issuer-specific MCA, SEBI, exchange or issuer primary evidence. The register is **individually source-lineage audited with candidate-level identity gaps retained**, not a fully verified legal-entity or successor register. No personal data was added.
