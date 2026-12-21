# Individual Wealth Finder — run handoff

**Run date:** 21 December 2026, 21:02 IST  
**Repository:** https://github.com/ashubagri/Varta  
**Source of truth:** `main`  
**Pre-edit main SHA:** `bb1e541c61bf55f2a045d865105d61de1f909a1b`

## Repository audit

- Confirmed repository is public and default branch is `main`; verified latest branch ref before writing.
- Inspected recent commits, all open pull requests, and every workflow run associated with the current main SHA.
- Open PRs observed: #120, #118, #98, #90, #89, #83, #81, #80, #79, #78, #77, #76, #41 and #40. Left all untouched; no unrelated PR was merged or modified.
- Current main already contains the Finder page, Forgotten Shareholders entry point, 39-register public issuer dataset, privacy/data model, gap audit, acceptance reports, source-access controls, and a 14-case synthetic scenario fixture.

## Current main workflow results

Exact SHA: `bb1e541c61bf55f2a045d865105d61de1f909a1b`

All six workflow runs associated with this SHA completed successfully:

| Workflow | Run | Result |
|---|---:|---|
| Individual Wealth Finder live acceptance | [50823586606](https://github.com/ashubagri/Varta/actions/runs/50823586606) | success |
| GitHub Pages deployment | [50823584237](https://github.com/ashubagri/Varta/actions/runs/50823584237) | success |
| VARTA site checks | [50823586539](https://github.com/ashubagri/Varta/actions/runs/50823586539) | success |
| GitLab mirror | [50823586495](https://github.com/ashubagri/Varta/actions/runs/50823586495) | success |
| Push on main | [50823585802](https://github.com/ashubagri/Varta/actions/runs/50823585802) | success |
| Handoff workflow | [50823585204](https://github.com/ashubagri/Varta/actions/runs/50823585204) | success |

These are exact-SHA CI/deployment results. They do not replace an independent human review.

## Synthetic scenario audit

Inspected:
- `tools/fixtures/individual-wealth-finder-synthetic-scenarios.json`
- `tools/test_individual_wealth_finder_synthetic_scenarios.py`
- `tools/test_individual_wealth_finder.py`
- `individual-wealth-finder.html`
- `data/forgotten-shareholders/research/individual-wealth-finder-final-acceptance-report-2026-12-21.md`

The fixture explicitly contains all 14 requested scenario categories: exact company name, company-name variant, father/husband distinction, old address, joint holders, common-name duplicates, former company name/merger, physical folio, IEPF transfer, issuer-held unpaid dividend, demat handoff, restricted/missing source, false-positive candidate, and deceased-holder/legal-heir route.

**Important test limitation:** `test_individual_wealth_finder_synthetic_scenarios.py` validates the catalogue's schema, uniqueness, privacy-safe field names, relationship distinction, and official hand-off labels. Its own docstring explicitly says it does not prove browser UI end-to-end matching or live official-service integration for each scenario. Do not describe the 14 scenarios as 14 fully exercised end-to-end workflows. The broader browser tests cover privacy, local-only clues, issuer-name matching, route links, no-result/failure states and responsive behaviour, but the current test evidence still needs an explicit scenario-to-executable-test mapping and independent review.

## Fresh official-source lookup — 21 December 2026

1. MCA's [IEPF related services](https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html) publicly lists “Search Unclaimed/Unpaid Amount and Shares” alongside IEPF-1, IEPF-1A, IEPF-2, IEPF-4 and IEPF-5.
2. MCA's [IEPF FAQ](https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html) explains that IEPF-2 and IEPF-4 filings require mandatory investor-wise Excel attachments, validated as part of company filing.
3. MCA's [nodal-officer search](https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html) states that its output is based on the latest IEPF-2 submitted, is not for legal purposes, and should be verified with the concerned company.
4. MCA's [IEPF instruction-kit index](https://www.mca.gov.in/content/mca/global/en/help-faq/e-filing-help-kits/company-efilings/iepf-services.html) lists IEPF-4, IEPF-5 and related kits with upload date 7 October 2025.
5. MCA's [MCA21 online help](https://www.mca.gov.in/MCA21/dca/WebHelp/Help_MCA21_English.pdf#page=45) describes historical investor search fields: investor name, father/husband name, folio number and DP/client/account number. Treat this as historical procedural guidance and verify current UI before instructing users to rely on exact fields.
6. [MCA Circular 07/2024](https://www.mca.gov.in/bin/dms/getdocument?mds=HUMO%252BJ649ilkfBF%252Bb%252FTxoQ%253D%253D&type=open) dated 17 July 2024 merged IEPF-3 into IEPF-4 and IEPF-7 into IEPF-1 in MCA V3.

**Architecture correction:** a public investor search facility exists, while the underlying investor-wise filing attachments are personal-data-bearing and not automatically public data for VARTA ingestion. Preserve this distinction. Link users to the official search service; do not scrape, bypass login/CAPTCHA, or republish investor-wise attachments.

## Acceptance decision and blockers

The repository's 21-Dec final acceptance report already makes a scope-limited technical acceptance and explicitly withholds full requested acceptance. Its audited data baseline is older than current main. It records 2,837 mixed non-empty rows in 39 configured registers, including 2,746 issuer/evidence/workqueue rows and 91 metadata rows; this is not unique issuer or investor coverage. It also records incomplete row-level direct-source provenance and unresolved historical security continuity.

Outstanding before full acceptance:
- Reconcile the 21-Dec final report and every source denominator against current main.
- Produce an executable scenario matrix proving which of the 14 scenarios are genuinely exercised in browser/integration tests, not merely described in fixtures.
- Validate predecessor/successor/security relationships with primary evidence and retain conflicts.
- Complete independent human privacy, false-positive and accessibility review.
- Verify the final published mobile and desktop experience against the final release SHA and document source freshness.
- Do not claim nationwide exhaustive personal investor discovery.

## Files changed in this run

- Added only this handoff: `data/forgotten-shareholders/handoffs/2026-12-21-2102-individual-wealth-finder-run.md`.
- No application code, public datasets, acceptance report, or unrelated workstream was changed.
- No emails, registrar contacts, claims, or form submissions were made.

## Next action

Fetch latest `main` and reconcile any concurrent changes. Then build a Finder-only executable scenario-to-test matrix, upgrade missing cases from fixture-only checks to actual UI behaviour tests using synthetic data, run the complete suite and exact-SHA Pages/live-browser acceptance, and obtain independent review. Keep the overall acceptance gate open until all ten user criteria have current evidence.
