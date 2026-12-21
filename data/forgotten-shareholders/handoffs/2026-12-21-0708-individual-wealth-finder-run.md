# VARTA Individual Wealth Finder — 07:08 IST run handoff

**Repository:** https://github.com/ashubagri/Varta  
**Branch:** `main`  
**Parent main SHA inspected immediately before this additive handoff:** `2b0a30f572b7ffcf8d81174f96881aa6767cd0c2`  
**Priority:** Individual Wealth Finder only. No unrelated VARTA work advanced.

## Exact-SHA workflow results

For parent SHA `2b0a30f572b7ffcf8d81174f96881aa6767cd0c2`:

- Individual Wealth Finder live acceptance — run 50701670167: **success**.
  - Checked out the exact pushed commit.
  - Waited for the GitHub Pages deployment for that exact SHA and required a successful deploy job.
  - Ran `tools/test_individual_wealth_finder_live.py` against the published Pages URL.
- VARTA site checks — run 50701670252: **success**.
  - Compiled Python maintenance/test tools.
  - Ran full `python -m unittest discover -s tools -p 'test_*.py'`, including the new 14-scenario synthetic catalogue test module.
  - Validated HTML/local links, XML sitemap, mobile/tablet shareholder pages and Finder privacy/failure states.
- GitLab mirror — run 50701670266: **success**.

Workflow links:
- https://github.com/ashubagri/Varta/actions/runs/50701670167
- https://github.com/ashubagri/Varta/actions/runs/50701670252
- https://github.com/ashubagri/Varta/actions/runs/50701670266

## Current synthetic test scope

The 14 synthetic scenario catalogue covers exact and variant company names; father/husband distinction; former address; joint holders; common-name collisions; former issuer/merger; physical folio; IEPF transfer; issuer-held unpaid dividend; demat handoff; restricted/missing data; false-positive candidate; and deceased-holder/legal-heir route.

The test module validates catalogue schema, uniqueness, route declarations, privacy-key exclusions, relationship distinction and missing/restricted-data semantics. The site-check workflow's full unittest discovery passed on the exact parent SHA.

**Limitation:** these tests validate the scenario catalogue and safety expectations; they do not establish that all scenarios are implemented as end-to-end product journeys or that personal investor records are searched by VARTA.

## Official-source boundary refreshed

MCA's IEPF services page lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5 and the Search Unclaimed/Unpaid Amount and Shares facility:
https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html

MCA's IEPF FAQ distinguishes IEPF-2 (unclaimed/unpaid amounts), IEPF-4 (shares transferred and information on shares/dividend not transferred) and IEPF-5 (claim application):
https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html

The MCA dataset framework dated 20 November 2026 marks IEPF-4 investor-wise share transaction details and IEPF-5 claims/e-verification records as restricted access:
https://www.mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf

VARTA must not scrape or mirror restricted investor-wise data. Public issuer disclosures are not personal ownership or entitlement proof. Personal verification stays on official MCA/IEPFA, issuer/RTA and authorised DP/depository channels.

## Acceptance blockers

1. Prove exact coverage and freshness for each lawful public issuer-level dataset integrated into the Finder, including denominators, row counts, retrieval dates, source vintage, last success and error/restriction state. Do not use a national denominator without evidence.
2. Demonstrate the actual Finder UI behavior for each synthetic scenario, not only fixture-schema assertions.
3. Verify historical issuer, merger, successor-security, ISIN and corporate-action links against primary evidence; preserve conflicts.
4. Complete independent privacy, URL/telemetry, accessibility, false-positive, error and no-result review.
5. Repeat the full acceptance suite against the latest resulting main SHA after this handoff commit.

## Files changed in this run

- Added this file only:
  `data/forgotten-shareholders/handoffs/2026-12-21-0708-individual-wealth-finder-run.md`

No existing file was overwritten. No unrelated PR was merged or edited. No email, registrar contact or claim submission was made. No automation was created.

## Next action

Fetch latest `main`, inspect the new commit and all workflows/PRs, then add Finder-only behavioral tests for UI journeys and source coverage/freshness accounting. Re-fetch and reconcile `main` before every edit. Do not resume any unrelated VARTA work until all ten acceptance criteria are evidenced and the Finder is accepted.
