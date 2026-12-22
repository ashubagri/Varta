# Individual Wealth Finder — exact-SHA verification handoff

**Repository:** https://github.com/ashubagri/Varta  
**Branch:** main  
**Verified main SHA:** `19b6dc4f206782677f99e41bc439283550056a52`  
**Date:** 22 December 2026  
**Scope:** Individual Wealth Finder only.

## Exact-SHA workflow results

Fetched GitHub Actions runs filtered to the exact main SHA above. All six returned workflows completed successfully:

- Pages build and deployment — run 50935716250 — success.
- Individual Wealth Finder live acceptance — run 50935717514 — success.
- VARTA site checks — run 50935717529 — success.
- Push on main / CodeQL workflow — run 50935717603 — success.
- GitLab mirror — run 50935717548 — success.
- Main handoff workflow — run 50935717214 — success.

These results apply to this exact SHA only. They must not be carried forward to a later commit.

## Current public-source observations

Fresh public lookup on 22-Dec-2026 reconfirmed:

- MCA Find CIN exposes distinct existing-name and old-company/LLP-name searches. The result grid includes old/new/current name, CIN/LLPIN, start/end dates and status. The page displays CAPTCHA; no CAPTCHA was bypassed and no issuer-specific search was submitted.
- MCA Company/LLP name search shows a Previous Name field alongside CIN and status.
- SEBI's alphabet-I ISIN page lists IB Infotech Enterprises Ltd (formerly Indian Beverages Limited), equity ISIN `INE162901016`, status ACTIVE, and a separate Demat ISIN `INE678B01013`. The two identifiers are not treated as predecessor/successor continuity evidence.

Official pages:
- https://www.mca.gov.in/content/mca/global/en/mca/fo-llp-services/findCinFinalSingleCom.html
- https://www.mca.gov.in/content/mca/global/en/mca/fo-llp-services/company-llp-name-search.html
- https://www.sebi.gov.in/isin/isin_i.html

## Register audit baseline

The current main test file `tools/test_individual_wealth_finder.py` contains an explicit 39-file row-count matrix and a total baseline of **2,839 mixed rows**. Its successful site-check run on this exact SHA demonstrates that the checked-in counts, duplicate-row assertion and total passed in CI. This is a structural data regression check, not row-level source provenance, not unique issuers, and not investors. The prior 21-Dec report at `data/forgotten-shareholders/research/individual-wealth-finder-register-audit-2026-12-21-2300.md` is a historical snapshot with 2,837 rows and 10 national-source-coverage metadata rows; do not silently relabel it as current. The current national source coverage CSV has 12 metadata rows. A refreshed full register-by-register audit with source vintage, retrieval date, publisher and field completeness remains required.

## Open release gates

1. Gate A remains open: all 39 files have structural CI checks, but row-level provenance/freshness and limitations are not fully evidenced.
2. Gate B remains partial: Suven/Cohance CIN, ACC former-name, selected old/current ISIN lifecycle, and exchange status/date conflicts require primary evidence or explicit quarantine.
3. Gate C/D: the 14-scenario guided UI browser matrix and privacy/security/site checks have prior successful workflow evidence; retain exact-SHA links and require retest for every new SHA. Independent accessibility and false-positive assessment is not complete.
4. Gate E: independent external human review and written sign-off have not been obtained. Internal CI/CodeQL are not independent review.
5. Gate G: explicit product-owner acceptance has not been recorded.

## Product boundary

The Finder is public issuer-evidence discovery plus official personal-verification guidance. It is not exhaustive nationwide personal-investor discovery. Private holder/family/address/certificate clues remain local; only issuer/company names are used for public register matching. A match is a lead, not proof of ownership or entitlement.

## Next action

Refresh the 39-register audit from current main without reusing the stale 2,837-row historical snapshot. Continue primary-source lineage reconciliation and prepare the deployed exact-SHA reviewer evidence pack. Keep the hourly task active while gates remain open.
